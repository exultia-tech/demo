#!/usr/bin/env python3
"""
Independent zero-trust provenance & abstention verifier for Exultia live feeds.

Uses ONLY Python stdlib + OS-packaged `cryptography` (no Exultia code imported).
Verifies:
  1. Live Vantage feed (/api/patches/feed?cve=CVE-2024-6387 and ?os=ubuntu&limit=10) canonical SHA-256 + Ed25519 signatures.
  2. Retired Argent endpoints (/api/argent/{feed,stats,sources}) return HTTP 410 Gone with code ARGENT_RETIRED.
  3. Negative tamper test (1-byte digest mutation MUST fail Ed25519 verification).
  4. Semantic abstention test (CVE-2026-136158 Valkey JSON MUST return ABSTAIN-* + operatorGuidance and never redis-server).
"""

import argparse
from datetime import datetime, timezone
import hashlib
import json
import os
import re
import socket
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey


PINNED_ROOT_PUBKEY_HEX = "697387a02d023e171b2fc82d4d8b2cc2264816278caec71b191edad5fa570853"
BASE_URL = os.environ.get("EXULTIA_BASE_URL", "https://exultia.tech").rstrip("/")
USER_AGENT = "Independent-Exultia-Auditor/1.0"
OPERATOR_KEY = os.environ.get("EXULTIA_OPERATOR_KEY", "").strip()
PATCH_FEED_PATH = (
    os.environ.get("EXULTIA_FEED_PATH", "").strip()
    or ("/api/patches/feed" if OPERATOR_KEY else "/api/demo/patches/feed")
)


def get_json(url: str, timeout: int = 90, retries: int = 3) -> Dict[str, Any]:
    last_err: Optional[Exception] = None
    headers = {"User-Agent": USER_AGENT}
    if OPERATOR_KEY:
        if OPERATOR_KEY.startswith("exultia_pat_"):
            headers["Authorization"] = f"Bearer {OPERATOR_KEY}"
        else:
            headers["X-Operator-Key"] = OPERATOR_KEY
    for attempt in range(1, retries + 1):
        req = urllib.request.Request(url, headers=headers)
        try:
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as he:
            if he.code in (502, 503, 504) and attempt < retries:
                last_err = he
                print(
                    f"[WARN] HTTP {he.code} on {url} (attempt {attempt}/{retries}); retrying...",
                    file=sys.stderr,
                )
                time.sleep(2 * attempt)
                continue
            raise
        except (TimeoutError, socket.timeout, urllib.error.URLError) as err:
            last_err = err
            if attempt < retries:
                print(
                    f"[WARN] Transient network error on {url}: {err!r} (attempt {attempt}/{retries}); retrying...",
                    file=sys.stderr,
                )
                time.sleep(2 * attempt)
                continue
            raise
    assert last_err is not None
    raise last_err


def resolve_trusted_patch_keys(
    root_pub_hex: str,
    *kd_candidates: Optional[Dict[str, Any]],
) -> List[Ed25519PublicKey]:
    root_pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(root_pub_hex))
    trusted: List[Ed25519PublicKey] = [root_pub]
    seen_hex = {root_pub_hex.lower()}
    now_utc = datetime.now(timezone.utc)

    for kd in kd_candidates:
        if not isinstance(kd, dict):
            continue
        exp_raw = str(kd.get("expiresAt") or "").strip()
        if not exp_raw:
            continue
        exp_dt = datetime.fromisoformat(exp_raw.replace("Z", "+00:00"))
        if exp_dt.tzinfo is None:
            exp_dt = exp_dt.replace(tzinfo=timezone.utc)
        if now_utc > exp_dt:
            raise AssertionError(f"keyDelegation expired at {exp_raw}")

        body = {k: v for k, v in kd.items() if k not in ("delegationDigest", "rootSignature")}
        canon = json.dumps(body, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        computed = "sha256:" + hashlib.sha256(canon).hexdigest()
        claimed = str(kd.get("delegationDigest") or "").strip().lower()
        if computed != claimed:
            raise AssertionError(f"keyDelegation digest mismatch: {computed} != {claimed}")

        rsig = str(kd.get("rootSignature") or "").strip()
        if not rsig.lower().startswith("ed25519:"):
            raise AssertionError("keyDelegation missing ed25519 rootSignature")
        rsig_bytes = bytes.fromhex(rsig.split(":", 1)[1].strip())
        root_pub.verify(rsig_bytes, f"exultia-key-delegation-v1:{computed}".encode("utf-8"))

        revoked = {str(x).strip() for x in (kd.get("revokedKeyIds") or []) if x}
        for dk in kd.get("delegatedKeys") or []:
            if not isinstance(dk, dict):
                continue
            kid = str(dk.get("keyId") or "").strip()
            if kid and kid in revoked:
                continue
            dk_exp_raw = str(dk.get("expiresAt") or "").strip()
            if not dk_exp_raw:
                continue
            dk_exp = datetime.fromisoformat(dk_exp_raw.replace("Z", "+00:00"))
            if dk_exp.tzinfo is None:
                dk_exp = dk_exp.replace(tzinfo=timezone.utc)
            if now_utc > dk_exp:
                continue
            roles = {str(r).strip().lower() for r in (dk.get("roles") or [])}
            if "patch" not in roles and "*" not in roles:
                continue
            pk_hex = str(dk.get("pubkeyHex") or "").strip().lower()
            if len(pk_hex) == 64 and pk_hex not in seen_hex:
                seen_hex.add(pk_hex)
                trusted.append(Ed25519PublicKey.from_public_bytes(bytes.fromhex(pk_hex)))
    return trusted


def compute_canonical_patch_digest(patch: Dict[str, Any], version: int = 2) -> str:
    id_val = str(patch.get("id") or patch.get("uviId") or patch.get("bundleId") or patch.get("cveId") or "")
    uvi_id = str(patch.get("uviId") or (id_val if id_val.upper().startswith("UVI-") else ""))
    cve_list = patch.get("cveList") if isinstance(patch.get("cveList"), list) else []
    first_cve = str(cve_list[0]) if cve_list else ""
    cve_id = str(patch.get("cveId") or patch.get("cve_id") or first_cve or uvi_id or patch.get("bundleId") or id_val)

    rem_tier = patch.get("remediationTier") or {}
    t1 = rem_tier.get("tier1_hotMitigation") or {}
    t2 = rem_tier.get("tier2_packageUpgrade") or {}
    vfix = patch.get("validatedFix") if isinstance(patch.get("validatedFix"), dict) else {}

    cmd_obj = patch.get("commands") if isinstance(patch.get("commands"), dict) else {}
    top_cmd = str(
        patch.get("upgradeCommand")
        or patch.get("upgrade_command")
        or patch.get("command")
        or cmd_obj.get("nativeUpgrade")
        or ""
    )
    if isinstance(t1.get("commands"), list):
        commands = [str(c) for c in t1["commands"]]
    elif isinstance(patch.get("commands"), list):
        commands = [str(c) for c in patch["commands"]]
    elif isinstance(vfix.get("commands"), list):
        commands = [str(c) for c in vfix["commands"]]
    elif top_cmd:
        commands = [top_cmd]
    else:
        commands = []

    raw_distro_cmds = t2.get("distroCommands") or vfix.get("distroCommands") or {}
    distro_commands = {
        str(k): str(v)
        for k, v in sorted(raw_distro_cmds.items())
        if isinstance(v, str)
    }
    fallback_distro_cmd = (
        raw_distro_cmds.get("ubuntu")
        or raw_distro_cmds.get("debian")
        or next((v for v in raw_distro_cmds.values() if isinstance(v, str)), "")
    )
    upgrade_command = str(t2.get("upgradeCommand") or patch.get("upgradeCommand") or fallback_distro_cmd or "")
    verification_command = str(
        t1.get("verificationCommand")
        or patch.get("verificationCommand")
        or patch.get("verification_command")
        or vfix.get("verificationCommand")
        or "true"
    )
    rollback_command = str(
        t1.get("rollbackCommand")
        or patch.get("rollbackCommand")
        or patch.get("rollback_command")
        or vfix.get("rollbackCommand")
        or "true"
    )
    primitives = (
        list(patch["primitives"])
        if isinstance(patch.get("primitives"), list)
        else (list(vfix["primitives"]) if isinstance(vfix.get("primitives"), list) else [])
    )

    if int(version) == 1:
        canonical_v1 = {
            "id": id_val,
            "cve_id": cve_id,
            "commands": commands,
            "primitives": primitives,
            "upgrade_command": upgrade_command,
            "verification_command": verification_command,
            "rollback_command": rollback_command,
        }
        s1 = json.dumps(canonical_v1, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
        return "sha256:" + hashlib.sha256(s1).hexdigest()

    pkgs_arr = patch.get("packages") if isinstance(patch.get("packages"), list) else []
    first_pkg_obj = str(pkgs_arr[0].get("name") or "") if (pkgs_arr and isinstance(pkgs_arr[0], dict)) else ""
    vfix_pkgs = [str(p) for p in (vfix.get("targetPackages") or []) if p]
    top_pkg = str(
        patch.get("packageName")
        or patch.get("package_name")
        or patch.get("package")
        or first_pkg_obj
        or (vfix_pkgs[0] if vfix_pkgs else "")
        or ""
    )
    target_products = [
        str(t.get("product"))
        for t in (patch.get("affectedTargets") or [])
        if isinstance(t, dict) and t.get("product")
    ]
    affected_packages = (
        [str(x) for x in patch["affectedPackages"]] if isinstance(patch.get("affectedPackages"), list) and patch["affectedPackages"]
        else [str(x) for x in patch["affected_packages"]] if isinstance(patch.get("affected_packages"), list) and patch["affected_packages"]
        else vfix_pkgs if vfix_pkgs
        else target_products if target_products
        else ([top_pkg] if top_pkg else ["system-core"])
    )
    os_field = patch.get("os")
    affected_distros = (
        [str(x) for x in patch["affectedDistros"]] if isinstance(patch.get("affectedDistros"), list) and patch["affectedDistros"]
        else [str(x) for x in patch["affected_distros"]] if isinstance(patch.get("affected_distros"), list) and patch["affected_distros"]
        else ([os_field] if isinstance(os_field, str) and os_field else ([str(x) for x in os_field] if isinstance(os_field, list) and os_field else ["ubuntu", "debian", "rhel", "rocky", "alpine", "windows"]))
    )

    raw_pkg_first = str(affected_packages[0] if affected_packages else "system-core").split("<")[0].split("=")[0].split(">")[0].split("(")[0].strip().lower()
    clean_pkg_name = re.sub(r"[^a-z0-9._-]+", "-", raw_pkg_first).strip("-")[:48] or "system-core"
    package_name = str(t2.get("packageName") or top_pkg or (clean_pkg_name if distro_commands else ""))
    version_before = str(t2.get("versionBefore") or patch.get("versionBefore") or patch.get("version_before") or "")
    version_target = str(t2.get("versionTarget") or t2.get("targetVersion") or patch.get("versionTarget") or patch.get("version_target") or "")
    package_manager = str(t2.get("packageManager") or patch.get("packageManager") or "apt")
    req_rb_raw = (
        t2["requiresReboot"] if "requiresReboot" in t2 and t2["requiresReboot"] is not None
        else patch["requiresReboot"] if "requiresReboot" in patch and patch["requiresReboot"] is not None
        else patch["requires_reboot"] if "requires_reboot" in patch and patch["requires_reboot"] is not None
        else vfix.get("downtimeRequired", False)
    )
    requires_reboot = bool(req_rb_raw)
    expression_rule_id = str(vfix.get("expressionRuleId") or patch.get("expressionRuleId") or patch.get("expression_rule_id") or "")
    expected_outcome_state = str(patch.get("expectedOutcomeState") or patch.get("expected_outcome_state") or vfix.get("expectedOutcomeState") or "")

    prov = patch.get("provenance") or {}
    tv_env = (prov.get("testValidation") or {}).get("targetEnv") if isinstance(prov.get("testValidation"), dict) else None
    vp = vfix.get("validationProof") if isinstance(vfix.get("validationProof"), dict) else {}
    vp_envs = [str(e) for e in (vp.get("targetEnvs") or []) if e]
    target_env = str(tv_env or (" / ".join(vp_envs) if vp_envs else "") or "Linux Production")

    canonical_v2 = {
        "digestVersion": 2,
        "id": id_val,
        "cve_id": cve_id,
        "expression_rule_id": expression_rule_id,
        "expected_outcome_state": expected_outcome_state,
        "affected_packages": affected_packages,
        "affected_distros": affected_distros,
        "commands": commands,
        "primitives": primitives,
        "package_name": package_name,
        "version_before": version_before,
        "version_target": version_target,
        "package_manager": package_manager,
        "requires_reboot": requires_reboot,
        "upgrade_command": upgrade_command,
        "distro_commands": distro_commands,
        "verification_command": verification_command,
        "rollback_command": rollback_command,
        "target_env": target_env,
    }
    serialized = json.dumps(canonical_v2, sort_keys=True, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    return "sha256:" + hashlib.sha256(serialized).hexdigest()


def compute_and_verify_patch(
    trusted_pubs: List[Ed25519PublicKey],
    root_pub_hex: str,
    patch: Dict[str, Any],
) -> Tuple[str, bytes, int]:
    prov = patch.get("provenance") or {}
    digest_ver = int(prov.get("digestVersion") or 2)
    digest = compute_canonical_patch_digest(patch, version=digest_ver)
    expected_digest = str(prov.get("cosignDigest") or "")
    if digest != expected_digest:
        raise AssertionError(f"Canonical digest v{digest_ver} mismatch for {patch.get('id')}: {digest} != {expected_digest}")

    sig_str = str(prov.get("signature") or "")
    if not sig_str.startswith("ed25519:"):
        raise AssertionError(f"Missing ed25519 signature for {patch.get('id')}: {sig_str!r}")

    candidate_keys = list(trusted_pubs)
    if isinstance(prov.get("keyDelegation"), dict):
        candidate_keys = resolve_trusted_patch_keys(root_pub_hex, prov["keyDelegation"]) + candidate_keys

    sig_bytes = bytes.fromhex(sig_str.split(":", 1)[1])
    domain_prefix = "exultia-provenance-v1" if digest_ver == 1 else "exultia-provenance-v2"
    msg = f"{domain_prefix}:{digest}".encode("utf-8")
    verified = False
    for pub_cand in candidate_keys:
        try:
            pub_cand.verify(sig_bytes, msg)
            verified = True
            break
        except Exception:
            continue
    if not verified:
        raise AssertionError(f"Ed25519 signature verification failed for {patch.get('id')} ({domain_prefix})")
    return digest, sig_bytes, digest_ver


def main() -> int:
    parser = argparse.ArgumentParser(description="Independent Ed25519 provenance & semantic abstention verifier.")
    parser.add_argument("--out", default="", help="Optional path to write JSON verification report.")
    args = parser.parse_args()

    key_doc = get_json(f"{BASE_URL}/api/provenance/key")
    root_hex = str(key_doc.get("rootPublicKeyHex") or key_doc.get("publicKeyHex") or PINNED_ROOT_PUBKEY_HEX).strip().lower()
    if root_hex != PINNED_ROOT_PUBKEY_HEX:
        raise AssertionError(f"Root Ed25519 key mismatch from /api/provenance/key: {root_hex!r} != {PINNED_ROOT_PUBKEY_HEX!r}")

    # 1. Vantage feed Ed25519 checks (uses unlimited /api/demo/patches/feed when unauthenticated,
    #    or live /api/patches/feed when EXULTIA_OPERATOR_KEY is provided)
    vantage_doc = get_json(f"{BASE_URL}{PATCH_FEED_PATH}?cve=CVE-2024-6387")
    vantage_patches = list(vantage_doc.get("patches") or [])
    vantage_ubuntu_doc = get_json(f"{BASE_URL}{PATCH_FEED_PATH}?os=ubuntu&limit=10")
    vantage_patches.extend(vantage_ubuntu_doc.get("patches") or [])
    if not vantage_patches:
        raise AssertionError("Vantage feed returned 0 patches")

    trusted_pubs = resolve_trusted_patch_keys(
        PINNED_ROOT_PUBKEY_HEX,
        key_doc.get("keyDelegation"),
        vantage_doc.get("keyDelegation"),
        (vantage_doc.get("feedMetadata") or {}).get("keyDelegation"),
        vantage_ubuntu_doc.get("keyDelegation"),
        (vantage_ubuntu_doc.get("feedMetadata") or {}).get("keyDelegation"),
    )

    sample_digest = ""
    sample_sig = b""
    sample_ver = 2
    for p in vantage_patches:
        sample_digest, sample_sig, sample_ver = compute_and_verify_patch(trusted_pubs, PINNED_ROOT_PUBKEY_HEX, p)
    print(f"[PASS] Vantage independent Ed25519 (Digest v2 + Root keyDelegation) verified: {len(vantage_patches)}/{len(vantage_patches)}")

    # 2. Retired Argent API tombstone checks (must return HTTP 410 Gone)
    retired_paths = ("/api/argent/feed", "/api/argent/stats", "/api/argent/sources")
    for rpath in retired_paths:
        url = f"{BASE_URL}{rpath}"
        last_err: Optional[Exception] = None
        for attempt in range(1, 4):
            req = urllib.request.Request(url, headers={"User-Agent": USER_AGENT})
            try:
                with urllib.request.urlopen(req, timeout=30) as resp:
                    raise AssertionError(f"Expected HTTP 410 on retired {rpath}, got HTTP {resp.status}")
            except urllib.error.HTTPError as he:
                if he.code == 410:
                    body = json.loads(he.read().decode("utf-8"))
                    if body.get("code") != "ARGENT_RETIRED" or body.get("retired") is not True or body.get("replacement") != "/api/patches/feed":
                        raise AssertionError(f"Unexpected 410 payload on {rpath}: {body!r}")
                    last_err = None
                    break
                if he.code in (502, 503, 504) and attempt < 3:
                    last_err = he
                    print(f"[WARN] HTTP {he.code} on {url} (attempt {attempt}/3); retrying...", file=sys.stderr)
                    time.sleep(2 * attempt)
                    continue
                raise AssertionError(f"Expected HTTP 410 on retired {rpath}, got HTTP {he.code}")
            except (TimeoutError, socket.timeout, urllib.error.URLError) as err:
                last_err = err
                if attempt < 3:
                    print(f"[WARN] Transient network error on {url}: {err!r} (attempt {attempt}/3); retrying...", file=sys.stderr)
                    time.sleep(2 * attempt)
                    continue
                raise
        if last_err is not None:
            raise last_err
    print(f"[PASS] Retired Argent endpoints verified HTTP 410 ARGENT_RETIRED: {len(retired_paths)}/{len(retired_paths)}")

    # 3. Negative tamper test (mutated digest MUST be rejected across all trusted keys)
    tampered_digest = sample_digest[:-1] + ("0" if sample_digest[-1] != "0" else "1")
    tamper_prefix = "exultia-provenance-v1" if sample_ver == 1 else "exultia-provenance-v2"
    tamper_rejected = True
    for pub_cand in trusted_pubs:
        try:
            pub_cand.verify(sample_sig, f"{tamper_prefix}:{tampered_digest}".encode("utf-8"))
            tamper_rejected = False
            break
        except Exception:
            continue
    if not tamper_rejected:
        raise AssertionError("Tampered digest unexpectedly passed Ed25519 verification!")
    print("[PASS] Negative tamper check rejected 1-byte mutated digest")

    # 4. Semantic abstention check (CVE-2026-136158 Valkey JSON)
    abstain_doc = get_json(f"{BASE_URL}{PATCH_FEED_PATH}?cve=CVE-2026-136158")
    abstain_item = next((p for p in (abstain_doc.get("patches") or []) if p.get("cveId") == "CVE-2026-136158"), None)
    if not abstain_item:
        raise AssertionError(f"CVE-2026-136158 missing from {PATCH_FEED_PATH}")

    vf = abstain_item.get("validatedFix") or {}
    rule_id = str(vf.get("expressionRuleId") or "")
    compiler_ver = str(vf.get("compilerVersion") or "")
    guidance = vf.get("operatorGuidance") or abstain_item.get("operatorGuidance")
    rem_blob = json.dumps(abstain_item.get("remediationTier") or {})

    if not rule_id.startswith("ABSTAIN-"):
        raise AssertionError(f"Expected ABSTAIN-* rule for CVE-2026-136158, got {rule_id!r}")
    if not guidance:
        raise AssertionError("Missing operatorGuidance on abstained CVE-2026-136158 record")
    if not compiler_ver:
        raise AssertionError("Missing validatedFix.compilerVersion on live CVE-2026-136158 record")
    if "redis-server" in rem_blob:
        raise AssertionError("False-positive redis-server command present on Valkey advisory CVE-2026-136158")

    print(f"[PASS] CVE-2026-136158 abstained cleanly: rule={rule_id} compiler={compiler_ver}")

    report = {
        "public_key_hex": PINNED_ROOT_PUBKEY_HEX,
        "vantage_verified": len(vantage_patches),
        "argent_retired_410_verified": len(retired_paths),
        "tamper_rejected": tamper_rejected,
        "abstain_check": {
            "cve": "CVE-2026-136158",
            "rule": rule_id,
            "compilerVersion": compiler_ver,
            "hasOperatorGuidance": bool(guidance),
        },
        "status": "PASS",
    }
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")

    return 0


if __name__ == "__main__":
    sys.exit(main())
