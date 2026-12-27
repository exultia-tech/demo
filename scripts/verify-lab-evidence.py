#!/usr/bin/env python3
"""
Independent, zero-Exultia-code offline verifier for committed Exultia lab
proof artifacts under `lab-reports/evidence/`.

Verifies:
  1. SHA256SUMS.txt integrity for every committed .fbom.json, .proof.txt, and manifest.
  2. Root-delegated Ed25519 signature chain against Exultia's pinned Root Ed25519 public key:
       Root Key -> keyDelegation (exultia-key-delegation-v1) -> FBOM signature (exultia-fbom-v1)
  3. Canonical FBOM-1.0 payload SHA-256 equality on every unredacted proof record.
  4. Tangible fix substance (anti-fake-proof gate):
       - package-upgrade proofs MUST contain real BEFORE != AFTER package version upgrades
       - runtime-guard / windows-guard proofs MUST contain real 5-step reversible transitions
         (pre != 0 -> apply == 0 -> post == 0 -> rollback == 0 -> post_rollback == pre)
       - fail-closed-abstention proofs MUST NOT be promoted to LAB_AND_VENDOR_VERIFIED
  5. Strict zero-leak check (no private IPs, PATs, PEM private keys, or internal host paths).

Requires only Python 3 + `cryptography` (or runs SHA-256 + substance checks if --no-crypto).
"""

from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import sys
from collections import OrderedDict
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

try:
    from cryptography.hazmat.primitives.asymmetric.ed25519 import Ed25519PublicKey
except ImportError:  # pragma: no cover
    Ed25519PublicKey = None  # type: ignore[assignment]

PINNED_ROOT_ED25519_HEX = "697387a02d023e171b2fc82d4d8b2cc2264816278caec71b191edad5fa570853"

ORDERED_FBOM_KEYS = [
    "schemaVersion",
    "fbomId",
    "targetId",
    "feedStream",
    "cveOrBundleId",
    "title",
    "shortTech",
    "verificationOrigin",
    "verificationScope",
    "publishedMethodologyRef",
    "pipelineStages",
    "remediationManifest",
    "remediationSynopsis",
    "labFleetResults",
    "redactionPolicy",
]

LEAK_PATTERNS: List[Tuple[str, re.Pattern[str]]] = [
    (
        "private_ipv4",
        re.compile(
            r"\b(?:10\.\d{1,3}\.\d{1,3}\.\d{1,3}|192\.168\.\d{1,3}\.\d{1,3}|"
            r"172\.(?:1[6-9]|2\d|3[0-1])\.\d{1,3}\.\d{1,3})\b"
        ),
    ),
    ("exultia_pat", re.compile(r"exultia_pat_[A-Za-z0-9._-]{8,}")),
    ("private_key_pem", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("windows_drive_path", re.compile(r"\b[C-Z]:\\(?:Users|ProgramData|exultia|argent)", re.IGNORECASE)),
    ("internal_ssh_target", re.compile(r"\b(?:root|exultia)@(?:\d{1,3}\.){3}\d{1,3}\b")),
]

UPGRADE_ENTRY_RE = re.compile(
    r"([A-Za-z0-9][A-Za-z0-9.+_-]{0,63})\s+([A-Za-z0-9.:~+_-]+)\s*->\s*([A-Za-z0-9.:~+_-]+)"
)


def _safe_child(base_dir: Path, rel_name: str) -> Path:
    base_real = os.path.realpath(str(base_dir))
    cand_real = os.path.realpath(os.path.join(base_real, rel_name))
    if not (cand_real == base_real or cand_real.startswith(base_real + os.sep)):
        raise ValueError(f"Path traversal rejected: {rel_name}")
    return Path(cand_real)


def _sha256_file(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def _extract_upgrades(log_text: str) -> List[Dict[str, str]]:
    m = re.search(r"UPGRADED:\s*([^|]+)", log_text or "")
    if not m:
        return []
    out: List[Dict[str, str]] = []
    for part in m.group(1).split(","):
        pm = UPGRADE_ENTRY_RE.search(part.strip())
        if pm:
            pkg, before, after = pm.group(1), pm.group(2), pm.group(3)
            if before != after:
                out.append({"package": pkg, "before": before, "after": after})
    return out


def _compute_fbom_digests(fbom: Dict[str, Any]) -> Tuple[str, str]:
    ordered = OrderedDict((k, fbom[k]) for k in ORDERED_FBOM_KEYS if k in fbom and fbom[k] is not None)
    d_ordered = "sha256:" + hashlib.sha256(
        json.dumps(ordered, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    native = {k: v for k, v in fbom.items() if k != "provenance" and v is not None}
    d_native = "sha256:" + hashlib.sha256(
        json.dumps(native, separators=(",", ":"), ensure_ascii=False).encode("utf-8")
    ).hexdigest()
    return d_ordered, d_native


def verify_ed25519_chain(prov: Dict[str, Any]) -> Tuple[bool, List[str]]:
    errors: List[str] = []
    if Ed25519PublicKey is None:
        return False, ["python cryptography package not installed"]

    root_pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(PINNED_ROOT_ED25519_HEX))

    sig_raw = str(prov.get("signature") or "")
    signing_msg = str(prov.get("signingMessage") or "")
    sha_digest = str(prov.get("sha256Digest") or "").strip().lower()
    signer_pub_hex = str(prov.get("publicKeyHex") or "").strip().lower()
    signer_kid = str(prov.get("keyId") or "").strip()

    if not sig_raw.startswith("ed25519:"):
        errors.append("missing ed25519 signature in provenance")
        return False, errors
    expected_msg = f"exultia-fbom-v1:{sha_digest}"
    if signing_msg != expected_msg:
        errors.append(f"signingMessage mismatch ({signing_msg} != {expected_msg})")
        return False, errors

    # Verify either direct Root signature or Root-delegated operational key
    if signer_pub_hex == PINNED_ROOT_ED25519_HEX:
        verify_pub = root_pub
    else:
        kd = prov.get("keyDelegation")
        if not isinstance(kd, dict):
            errors.append("operational signature missing keyDelegation document")
            return False, errors
        if kd.get("schemaVersion") != "exultia-key-delegation-v1":
            errors.append(f"unexpected keyDelegation schemaVersion: {kd.get('schemaVersion')}")
            return False, errors
        revoked = set(str(x) for x in (kd.get("revokedKeyIds") or []))
        if signer_kid in revoked:
            errors.append(f"signer keyId {signer_kid} is revoked")
            return False, errors
        exp_raw = str(kd.get("expiresAt") or "")
        if exp_raw:
            exp_dt = datetime.fromisoformat(exp_raw.replace("Z", "+00:00"))
            if exp_dt.tzinfo is None:
                exp_dt = exp_dt.replace(tzinfo=timezone.utc)
            if datetime.now(timezone.utc) > exp_dt:
                errors.append(f"keyDelegation expired at {exp_raw}")
                return False, errors
        matched_entry = None
        for entry in kd.get("delegatedKeys") or []:
            if not isinstance(entry, dict):
                continue
            epk = str(entry.get("pubkeyHex") or "").strip().lower()
            ekid = str(entry.get("keyId") or "").strip()
            if epk == signer_pub_hex and (not signer_kid or ekid == signer_kid):
                matched_entry = entry
                break
        if matched_entry is None:
            errors.append(f"signer {signer_kid} not authorized in delegatedKeys")
            return False, errors

        kd_core = {k: v for k, v in kd.items() if k not in ("delegationDigest", "rootSignature")}
        kd_canon = json.dumps(kd_core, sort_keys=True, separators=(",", ":")).encode("utf-8")
        calc_kd_digest = "sha256:" + hashlib.sha256(kd_canon).hexdigest()
        stored_kd_digest = str(kd.get("delegationDigest") or "").strip().lower()
        if calc_kd_digest != stored_kd_digest:
            errors.append("keyDelegation canonical digest mismatch")
            return False, errors

        root_sig_raw = str(kd.get("rootSignature") or "")
        if not root_sig_raw.startswith("ed25519:"):
            errors.append("keyDelegation missing rootSignature")
            return False, errors
        try:
            root_pub.verify(
                bytes.fromhex(root_sig_raw.split(":", 1)[1]),
                f"exultia-key-delegation-v1:{stored_kd_digest}".encode("utf-8"),
            )
        except Exception as exc:
            errors.append(f"root delegation signature invalid: {exc}")
            return False, errors

        verify_pub = Ed25519PublicKey.from_public_bytes(bytes.fromhex(signer_pub_hex))

    try:
        verify_pub.verify(bytes.fromhex(sig_raw.split(":", 1)[1]), signing_msg.encode("utf-8"))
    except Exception as exc:
        errors.append(f"FBOM Ed25519 signature invalid: {exc}")
        return False, errors

    return True, errors


def check_leaks(text: str) -> List[str]:
    hits: List[str] = []
    for name, pat in LEAK_PATTERNS:
        m = pat.search(text)
        if m:
            hits.append(f"{name}:{m.group(0)[:32]}")
    return hits


def verify_bundle(evidence_dir: Path, strict: bool = True) -> Dict[str, Any]:
    errors: List[str] = []
    artifact_reports: List[Dict[str, Any]] = []

    manifest_path = _safe_child(evidence_dir, "EVIDENCE_MANIFEST.json")
    sums_path = _safe_child(evidence_dir, "SHA256SUMS.txt")

    if not manifest_path.is_file():
        return {"ok": False, "errors": [f"Missing {manifest_path}"], "artifacts": []}
    if not sums_path.is_file():
        return {"ok": False, "errors": [f"Missing {sums_path}"], "artifacts": []}

    # 1. Verify SHA256SUMS.txt
    sums_entries: Dict[str, str] = {}
    for line in sums_path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split(None, 1)
        if len(parts) != 2:
            errors.append(f"Malformed SHA256SUMS line: {line}")
            continue
        expected_hash, rel = parts[0].lower(), parts[1].strip()
        fpath = _safe_child(evidence_dir, rel)
        if not fpath.is_file():
            errors.append(f"Missing file listed in SHA256SUMS.txt: {rel}")
            continue
        actual_hash = _sha256_file(fpath)
        if actual_hash != expected_hash:
            errors.append(f"SHA-256 mismatch for {rel}: expected {expected_hash[:16]} got {actual_hash[:16]}")
        sums_entries[rel] = actual_hash

    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    entries = manifest.get("artifacts") or []
    if not entries:
        errors.append("EVIDENCE_MANIFEST.json contains zero artifacts")

    # Ensure every committed .fbom.json / .proof.txt file is covered by SHA256SUMS.txt
    for disk_file in sorted(evidence_dir.iterdir()):
        if disk_file.is_file() and disk_file.name not in ("SHA256SUMS.txt", "README.md"):
            if disk_file.name not in sums_entries:
                errors.append(f"Unindexed artifact file missing from SHA256SUMS.txt: {disk_file.name}")

    # 2. Leak check across all text/JSON files in evidence_dir
    for disk_file in sorted(evidence_dir.iterdir()):
        if disk_file.is_file():
            leaks = check_leaks(disk_file.read_text(encoding="utf-8", errors="replace"))
            if leaks:
                errors.append(f"Sanitization leak detected in {disk_file.name}: {leaks}")

    # 3. Verify each finding's FBOM cryptographic proof + tangible fix substance
    ed25519_verified_count = 0
    canonical_hash_verified_count = 0
    total_pkg_upgrades = 0
    total_runtime_transitions = 0
    total_host_evidence = 0
    abstention_proofs = 0

    for item in entries:
        cve_id = str(item.get("cveId") or "")
        category = str(item.get("category") or "")
        fbom_rel = str(item.get("fbomFile") or "")
        proof_rel = str(item.get("proofFile") or "")

        item_errors: List[str] = []
        fbom_path = _safe_child(evidence_dir, fbom_rel)
        proof_path = _safe_child(evidence_dir, proof_rel)
        if not fbom_path.is_file():
            item_errors.append(f"Missing {fbom_rel}")
        if not proof_path.is_file():
            item_errors.append(f"Missing {proof_rel}")
        if item_errors:
            errors.extend(item_errors)
            artifact_reports.append({"cveId": cve_id, "ok": False, "errors": item_errors})
            continue

        wrapper = json.loads(fbom_path.read_text(encoding="utf-8"))
        fbom = wrapper.get("fbom") if isinstance(wrapper, dict) and "fbom" in wrapper else wrapper
        redacted_cmds = bool(wrapper.get("redactedRecentCommands")) if isinstance(wrapper, dict) else False
        prov = fbom.get("provenance") or {}

        # Cryptographic Ed25519 Root-delegation chain verification
        sig_ok, sig_errs = verify_ed25519_chain(prov)
        if sig_ok:
            ed25519_verified_count += 1
        else:
            item_errors.extend([f"{cve_id}: {e}" for e in sig_errs])

        # Canonical payload SHA-256 verification on unredacted records
        payload_hash_ok: Optional[bool] = None
        if not redacted_cmds:
            stored_sha = str(prov.get("sha256Digest") or "").strip().lower()
            d_ord, d_nat = _compute_fbom_digests(fbom)
            payload_hash_ok = stored_sha in (d_ord, d_nat)
            if payload_hash_ok:
                canonical_hash_verified_count += 1
            else:
                item_errors.append(f"{cve_id}: unredacted canonical SHA-256 mismatch (stored={stored_sha[:24]})")

        # Concrete fix substance assertions
        fleet = fbom.get("labFleetResults") or []
        upgrades_found: List[Dict[str, str]] = []
        transitions_found: List[Dict[str, Any]] = []
        host_ev_found = 0
        for vm in fleet:
            status = str(vm.get("status") or "").upper()
            log = str(vm.get("redactedOutputLog") or "")
            he = vm.get("hostEvidence")
            if isinstance(he, dict):
                b_out = str(he.get("beforeOutput") or "").strip()
                a_out = str(he.get("afterOutput") or "").strip()
                icmd = str(he.get("inspectCommand") or "").strip()
                if not icmd or not b_out or not a_out:
                    item_errors.append(f"{cve_id} ({vm.get('vmName')}): incomplete hostEvidence snapshot")
                elif b_out == a_out:
                    item_errors.append(f"{cve_id} ({vm.get('vmName')}): hostEvidence beforeOutput == afterOutput (no host change observed)")
                else:
                    host_ev_found += 1
            if status == "PASSED":
                ups = _extract_upgrades(log)
                for u in ups:
                    upgrades_found.append({"vm": str(vm.get("vmName") or ""), **u})
                pre = vm.get("preExitCode")
                app = vm.get("applyExitCode")
                post = vm.get("postExitCode")
                rb = vm.get("rollbackExitCode")
                post_rb = vm.get("postRollbackExitCode")
                if (
                    isinstance(pre, int)
                    and pre != 0
                    and app == 0
                    and post == 0
                    and rb == 0
                    and post_rb == pre
                ):
                    transitions_found.append(
                        {
                            "vm": str(vm.get("vmName") or ""),
                            "gate": str(vm.get("gateString") or ""),
                            "durationMs": int(vm.get("durationMs") or 0),
                        }
                    )

        total_pkg_upgrades += len(upgrades_found)
        total_runtime_transitions += len(transitions_found)
        total_host_evidence += host_ev_found

        origin = str(fbom.get("verificationOrigin") or "")
        rule_id = str((fbom.get("pipelineStages") or {}).get("stage2_synthesizeFix", {}).get("ruleFamilyId") or "")

        if category == "package-upgrade":
            if len(upgrades_found) == 0:
                item_errors.append(f"{cve_id}: package-upgrade artifact contains zero BEFORE->AFTER package version diffs")
        elif category in ("runtime-guard", "windows-guard"):
            if len(transitions_found) == 0:
                item_errors.append(f"{cve_id}: {category} artifact contains zero verified 5-step reversible transitions")
        elif category == "fail-closed-abstention":
            abstention_proofs += 1
            if origin in ("LAB_AND_VENDOR_VERIFIED", "LAB_VM_VERIFIED"):
                item_errors.append(f"{cve_id}: fail-closed abstention was improperly promoted to {origin}")
            if not rule_id.upper().startswith("ABSTAIN-"):
                item_errors.append(f"{cve_id}: fail-closed abstention missing ABSTAIN-* ruleFamilyId ({rule_id})")

        # Verify .proof.txt cites matching FBOM ID & SHA-256
        proof_txt = proof_path.read_text(encoding="utf-8")
        fbom_id = str(fbom.get("fbomId") or "")
        if fbom_id and fbom_id not in proof_txt:
            item_errors.append(f"{cve_id}: {proof_rel} does not reference {fbom_id}")
        if str(prov.get("sha256Digest") or "") not in proof_txt:
            item_errors.append(f"{cve_id}: {proof_rel} does not reference provenance sha256Digest")
        if host_ev_found > 0 and "HOST STATE BEFORE" not in proof_txt:
            item_errors.append(f"{cve_id}: {proof_rel} missing rendered HOST STATE BEFORE/AFTER snippets")

        errors.extend(item_errors)
        artifact_reports.append(
            {
                "cveId": cve_id,
                "fbomId": fbom_id,
                "category": category,
                "ok": len(item_errors) == 0,
                "ed25519ChainVerified": sig_ok,
                "canonicalPayloadSha256Verified": payload_hash_ok,
                "unredactedFullRecord": not redacted_cmds,
                "packageUpgradesObserved": len(upgrades_found),
                "reversibleTransitionsObserved": len(transitions_found),
                "hostEvidenceSnapshotsObserved": host_ev_found,
                "errors": item_errors,
            }
        )

    if strict:
        if total_pkg_upgrades == 0:
            errors.append("Strict gate failed: zero BEFORE->AFTER package upgrades observed across bundle")
        if total_runtime_transitions == 0:
            errors.append("Strict gate failed: zero 5-step reversible runtime guard transitions observed across bundle")
        if canonical_hash_verified_count == 0:
            errors.append("Strict gate failed: zero unredacted byte-for-byte SHA-256 verified FBOMs in bundle")
        if total_host_evidence < 10:
            errors.append(f"Strict gate failed: expected >= 10 live Before/After host evidence snapshots, found {total_host_evidence}")

    return {
        "schemaVersion": "EXULTIA-EVIDENCE-VERIFICATION-1.0",
        "verifiedAt": datetime.now(timezone.utc).isoformat().replace("+00:00", "Z"),
        "rootPublicKeyFingerprint": f"ed25519:{PINNED_ROOT_ED25519_HEX[:16]}",
        "ok": len(errors) == 0,
        "summary": {
            "totalArtifacts": len(entries),
            "sha256FilesChecked": len(sums_entries),
            "ed25519ChainVerified": ed25519_verified_count,
            "canonicalPayloadSha256Verified": canonical_hash_verified_count,
            "totalPackageUpgradesObserved": total_pkg_upgrades,
            "totalReversibleTransitionsObserved": total_runtime_transitions,
            "totalHostEvidenceSnapshots": total_host_evidence,
            "failClosedAbstentionProofs": abstention_proofs,
        },
        "artifacts": artifact_reports,
        "errors": errors,
    }


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Independently verify committed Exultia multi-OS lab proof artifacts."
    )
    parser.add_argument(
        "--evidence-dir",
        default="lab-reports/evidence",
        help="Path to the committed evidence directory.",
    )
    parser.add_argument(
        "--out",
        default="",
        help="Optional output path for JSON verification report.",
    )
    parser.add_argument(
        "--strict",
        action="store_true",
        help="Require non-zero package upgrades, reversible guard transitions, and full-payload SHA-256 proofs.",
    )
    args = parser.parse_args()

    result = verify_bundle(Path(args.evidence_dir), strict=args.strict)
    rendered = json.dumps(result, indent=2)
    if args.out:
        out_path = Path(args.out)
        out_path.parent.mkdir(parents=True, exist_ok=True)
        out_path.write_text(rendered + "\n", encoding="utf-8")
    print(rendered)
    return 0 if result["ok"] else 1


if __name__ == "__main__":
    sys.exit(main())
