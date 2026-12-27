#!/usr/bin/env python3
"""
Generate an auditor-friendly, plain-English Markdown report of Exultia's
continuous multi-OS validation lab and independent 9-Gate CI verification runs.

Fetches strictly public, sanitized proof data from:
  - https://exultia.tech/api/validation/lab-report
  - https://api.github.com/repos/exultia-tech/demo/actions/runs (optional, best-effort)

Uses ONLY Python 3 stdlib so it runs identically on GitHub-hosted runners and
local workstations with zero pip dependencies.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import math
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

DEFAULT_API_URL = "https://exultia.tech/api/validation/lab-report"
DEFAULT_GH_REPO = "exultia-tech/demo"
DEFAULT_CI_WORKFLOW = "verify-exultia.yml"

# Strict defense-in-depth leak checks: refuse to commit if any private IP,
# credential, or internal host path ever slips into generated Markdown.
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

FINGERPRINT_RE = re.compile(r"<!--\s*exultia-lab-fingerprint:\s*([0-9a-f]{64})\s*-->")


def _http_get_json(url: str, headers: Optional[Dict[str, str]] = None, timeout: int = 30) -> Any:
    req_headers = {
        "User-Agent": "exultia-demo-lab-report/1.0 (+https://github.com/exultia-tech/demo)",
        "Accept": "application/json",
    }
    if headers:
        req_headers.update(headers)
    req = urllib.request.Request(url, headers=req_headers, method="GET")
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        raw = resp.read().decode("utf-8", errors="replace")
        return json.loads(raw)


def fetch_latest_ci_runs(repo: str, workflow_file: str) -> List[Dict[str, Any]]:
    """Best-effort fetch of recent verify-exultia.yml runs from GitHub API."""
    url = f"https://api.github.com/repos/{repo}/actions/workflows/{workflow_file}/runs?per_page=6"
    headers: Dict[str, str] = {"Accept": "application/vnd.github+json"}
    gh_token = os.environ.get("GITHUB_TOKEN") or os.environ.get("GH_TOKEN") or ""
    if gh_token.strip():
        headers["Authorization"] = f"Bearer {gh_token.strip()}"
    try:
        data = _http_get_json(url, headers=headers, timeout=15)
        runs = data.get("workflow_runs") or []
        out: List[Dict[str, Any]] = []
        for r in runs:
            if not isinstance(r, dict):
                continue
            out.append(
                {
                    "id": r.get("id"),
                    "runNumber": r.get("run_number"),
                    "status": r.get("status") or "",
                    "conclusion": r.get("conclusion") or "",
                    "event": r.get("event") or "",
                    "createdAt": r.get("created_at") or "",
                    "updatedAt": r.get("updated_at") or "",
                    "htmlUrl": r.get("html_url") or "",
                    "headSha": str(r.get("head_sha") or "")[:7],
                }
            )
        return out
    except Exception:
        return []


def _fmt_int(val: Any) -> str:
    try:
        return f"{int(val):,}"
    except Exception:
        return "0"


def _fmt_utc_short(ts: Optional[str]) -> str:
    if not ts:
        return "—"
    s = str(ts).strip()
    if len(s) >= 16 and "T" in s:
        return s[:10] + " " + s[11:16] + "Z"
    return s[:19]


def _md_escape(text: Any, max_len: int = 120) -> str:
    s = str(text or "").replace("\r", " ").replace("\n", " ")
    s = re.sub(r"\s+", " ", s).strip()
    s = s.replace("|", "\\|").replace("`", "'")
    if len(s) > max_len:
        s = s[: max_len - 1].rstrip() + "…"
    return s


def _sev_badge(severity: str, cvss: Any, kev: bool) -> str:
    sev = (severity or "UNSPECIFIED").upper()
    cvss_txt = ""
    if cvss is not None:
        try:
            cvss_txt = f" ({float(cvss):.1f})"
        except Exception:
            pass
    kev_txt = " **KEV**" if kev else ""
    if sev == "CRITICAL":
        return f"🔴 `CRITICAL`{cvss_txt}{kev_txt}"
    if sev == "HIGH":
        return f"🟠 `HIGH`{cvss_txt}{kev_txt}"
    if sev == "MEDIUM":
        return f"🟡 `MEDIUM`{cvss_txt}{kev_txt}"
    if sev == "LOW":
        return f"🟢 `LOW`{cvss_txt}{kev_txt}"
    return f"⚪ `{sev}`{cvss_txt}{kev_txt}"


def _status_strip(
    mapping: Dict[str, Any], labels: List[Tuple[str, str]]
) -> Tuple[str, bool, int, int]:
    """Return (formatted_strip, has_active_pass_or_fail, na_count, present_count)."""
    parts: List[str] = []
    has_active = False
    na_count = 0
    present_count = 0
    for key, short in labels:
        entry = mapping.get(key)
        if not isinstance(entry, dict):
            parts.append(f"{short}:·")
            continue
        present_count += 1
        st = str(entry.get("status") or "").upper()
        if st == "PASSED":
            parts.append(f"{short}:✅")
            has_active = True
        elif st == "FAILED":
            parts.append(f"{short}:❌")
            has_active = True
        else:
            parts.append(f"{short}:N/A")
            na_count += 1
    return " ".join(parts), has_active, na_count, present_count


def _vetted_distro_strip(vetted: Dict[str, Any]) -> str:
    labels = [("ubuntu", "Ubu"), ("debian", "Deb"), ("rocky", "Rky"), ("alpine", "Alp")]
    strip, _, _, _ = _status_strip(vetted, labels)
    return strip


def _windows_lab_strip(windows_vms: Dict[str, Any]) -> str:
    labels = [
        ("ws2025", "WS25"),
        ("ws2022", "WS22"),
        ("ws2019", "WS19"),
        ("ws2016", "WS16"),
    ]
    strip, _, _, _ = _status_strip(windows_vms, labels)
    return strip


def _os_matrix_cell(item: Dict[str, Any]) -> str:
    linux_labels = [("ubuntu", "Ubu"), ("debian", "Deb"), ("rocky", "Rky"), ("alpine", "Alp")]
    win_labels = [
        ("ws2025", "WS25"),
        ("ws2022", "WS22"),
        ("ws2019", "WS19"),
        ("ws2016", "WS16"),
    ]
    vetted = item.get("vettedDistros") or {}
    win_vms = item.get("windowsLabVms") or {}

    linux_strip, linux_active, linux_na, linux_present = _status_strip(vetted, linux_labels)
    win_strip, win_active, win_na, win_present = _status_strip(win_vms, win_labels)

    if linux_active and win_active:
        return f"`{linux_strip}`<br>`{win_strip}`"

    if win_active:
        if linux_present > 0 and linux_na == linux_present:
            return f"`{win_strip}`<br>`Linux: {linux_na} N/A`"
        return f"`{win_strip}`<br>`{linux_strip}`"

    if win_present > 0:
        if win_na == win_present:
            return f"`{linux_strip}`<br>`Win: {win_na} N/A`"
        return f"`{linux_strip}`<br>`{win_strip}`"

    rule = str(item.get("ruleFamilyId") or "").upper()
    p = int(item.get("passedSandboxes") or 0)
    f = int(item.get("failedSandboxes") or 0)
    if rule.startswith("EXPR-WINDOWS-") and (p + f) > 0:
        return f"`Win: {p}/{p + f} PASS`<br>`Linux: {linux_na or 4} N/A`"

    return f"`{linux_strip}`"


def _ascii_bar(value: int, max_val: int, width: int = 16) -> str:
    if value <= 0 or max_val <= 0:
        return "·"
    # Log-scale so normal daily batches (30-200) stay legible alongside large backlog sweeps (5,000+)
    ratio = math.log10(value + 1) / max(math.log10(max_val + 1), 1e-6)
    filled = max(1, min(width, round(ratio * width)))
    return "█" * filled


def _display_tech_for_rule(rule_id: str, raw_tech: str) -> str:
    ru = (rule_id or "").upper()
    if ru.startswith("EXPR-KERNEL-"):
        return "linux-kernel"
    if ru.startswith("EXPR-OPENSSL-"):
        return "openssl"
    if ru.startswith("EXPR-OPENSSH-"):
        return "openssh"
    if ru.startswith("EXPR-MYSQL-"):
        return "mysql / mariadb"
    if ru.startswith("EXPR-POSTGRES"):
        return "postgresql"
    if ru.startswith("EXPR-PHP-"):
        return "php"
    if ru.startswith("EXPR-PYTHON-"):
        return "python"
    if ru.startswith("EXPR-APACHE-"):
        return "apache-httpd"
    if ru.startswith("EXPR-NGINX-"):
        return "nginx"
    if ru.startswith("EXPR-CUPS-"):
        return "cups"
    if ru.startswith("EXPR-PERIMETER-"):
        return "network-perimeter"
    if ru.startswith("EXPR-APP-DEPENDENCY"):
        return "app-dependencies"
    if ru.startswith("EXPR-WINDOWS-"):
        return "windows"
    if ru.startswith("NEURAL-"):
        return "runtime-policy"
    m = re.match(r"^EXPR-([A-Z0-9-]+)-PACKAGE-UPGRADE$", ru)
    if m:
        return m.group(1).lower()
    return (raw_tech or "system").lower()


def compute_content_fingerprint(report: Dict[str, Any], ci_runs: List[Dict[str, Any]]) -> str:
    """Hash all substantive fields (excluding volatile generatedAt) to prevent empty no-op commits."""
    summary = dict(report.get("summary") or {})
    canonical = {
        "reportFormatVersion": 4,
        "summary": summary,
        "dailyVelocity": report.get("dailyVelocity") or [],
        "topRuleFamiliesLast30d": report.get("topRuleFamiliesLast30d") or [],
        "recentVerifiedIds": [
            (
                x.get("fbomId"),
                x.get("verifiedAt"),
                x.get("sha256Digest"),
                sorted(
                    (k, (v or {}).get("status"))
                    for k, v in (x.get("windowsLabVms") or {}).items()
                    if isinstance(v, dict)
                ),
            )
            for x in (report.get("recentVerifiedHighlights") or [])
        ],
        "latestChronoIds": [
            (x.get("fbomId"), x.get("verifiedAt"), x.get("sha256Digest"))
            for x in (report.get("latestChronologicalVerified") or [])[:10]
        ],
        "abstainIds": [
            (x.get("fbomId"), x.get("verifiedAt"))
            for x in (report.get("recentHonestAbstentions") or [])
        ],
        "latestCiRun": ci_runs[0] if ci_runs else None,
    }
    blob = json.dumps(canonical, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(blob).hexdigest()


UPGRADE_ENTRY_RE = re.compile(
    r"([A-Za-z0-9][A-Za-z0-9.+_-]{0,63})\s+([A-Za-z0-9.:~+_-]+)\s*->\s*([A-Za-z0-9.:~+_-]+)"
)

# Full-unredacted (>30d / pinned) proofs always included so auditors can verify
# byte-for-byte canonical payload SHA-256 + Root-delegated Ed25519 + full commands offline.
PINNED_UNREDACTED_EVIDENCE: List[Tuple[str, str, str, str]] = [
    ("CVE-2024-6409", "FBOM-UVI-2024-07-00000022", "package-upgrade", "Linux OpenSSH Package Upgrade (Pinned Baselines)"),
    ("CVE-2024-38063", "FBOM-UVI-2024-08-00000001", "windows-guard", "Windows Server 2016–2025 IPv6 Runtime Guard"),
    ("CVE-2017-0144", "FBOM-UVI-2017-03-00000001", "windows-guard", "Windows Server 2016–2025 EternalBlue SMBv1 Guard"),
    ("CVE-2024-6387", "FBOM-UVI-2024-07-00000015", "runtime-guard", "Linux OpenSSH regreSSHion Reversible Guard"),
]

SUPPLEMENTAL_LIVE_EVIDENCE: List[Tuple[str, str, str, str]] = [
    ("CVE-2026-120665", "FBOM-UVI-2026-01-94120665", "package-upgrade", "Linux OpenSSL Package Upgrade (4 Pinned Baselines)"),
    ("CVE-2026-142748", "CVE-2026-142748", "windows-guard", "Windows Server 2016–2025 NemesIIS Request Filtering Guard"),
]


def _safe_filename_stem(cve_id: str) -> str:
    cleaned = re.sub(r"[^A-Za-z0-9._-]+", "_", str(cve_id or "").strip().upper())
    return cleaned.strip("._") or "UNKNOWN"


def _extract_upgrades_from_log(log_text: str) -> List[Dict[str, str]]:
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


def _sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def _sanitize_os_label(text: str) -> str:
    return re.sub(r"Hyper-V Full Kernel", "Proxmox VE KVM Full Kernel", str(text or ""), flags=re.IGNORECASE)


def _fetch_fbom_wrapper(api_base: str, lookup_id: str) -> Optional[Dict[str, Any]]:
    base = api_base.rstrip("/")
    url = f"{base}/api/fbom?id={urllib.parse.quote(lookup_id, safe='')}"
    for attempt in range(2):
        try:
            data = _http_get_json(url, timeout=25)
            if isinstance(data, dict) and isinstance(data.get("fbom"), dict):
                return data
        except Exception:
            if attempt == 1:
                return None
    return None


def _render_proof_transcript(
    *,
    cve_id: str,
    category: str,
    label: str,
    wrapper: Dict[str, Any],
    package_diffs: List[Dict[str, Any]],
    runtime_transitions: List[Dict[str, Any]],
) -> str:
    fbom = wrapper.get("fbom") or {}
    prov = fbom.get("provenance") or {}
    scope = fbom.get("verificationScope") or {}
    manifest = fbom.get("remediationManifest") or {}
    stages = fbom.get("pipelineStages") or {}
    rule_id = str((stages.get("stage2_synthesizeFix") or {}).get("ruleFamilyId") or "")
    redacted_cmds = bool(wrapper.get("redactedRecentCommands"))
    fleet = fbom.get("labFleetResults") or []

    passed = [r for r in fleet if str(r.get("status") or "").upper() == "PASSED"]
    failed = [r for r in fleet if str(r.get("status") or "").upper() == "FAILED"]
    na = [r for r in fleet if str(r.get("status") or "").upper() == "N/A"]

    sig_str = str(prov.get("signature") or "")
    has_kd = isinstance(prov.get("keyDelegation"), dict) and bool(prov["keyDelegation"].get("rootSignature"))

    out: List[str] = [
        "================================================================================",
        f"EXULTIA MULTI-OS LAB PROOF ARTIFACT — {cve_id}",
        "================================================================================",
        f"Proof Category        : {category} ({label})",
        f"FBOM ID               : {fbom.get('fbomId', '')}",
        f"Target Advisory       : {cve_id} — {str(fbom.get('title') or '').strip()}",
        f"Rule Family           : {rule_id}",
        f"Verification Origin   : {fbom.get('verificationOrigin', '')}",
        f"Verification Scope    : {scope.get('mode', 'LIVE_SANDBOX_INDIVIDUAL')} (groupSize={scope.get('signatureGroupSize', 1)})",
        f"Verified At (UTC)     : {prov.get('verifiedAt', '')}",
        f"Sandbox Verdict       : {len(passed)} PASSED | {len(failed)} FAILED | {len(na)} N/A (of {len(fleet)} sandboxes)",
        f"Payload SHA-256       : {prov.get('sha256Digest', '')}",
        f"Signing Key ID        : {prov.get('keyId', '')}",
        f"Ed25519 Signature     : {(sig_str[:48] + '...') if sig_str else 'UNSIGNED'}",
        f"Root Key Delegation   : {'PRESENT (exultia-root-v1 -> operational key)' if has_kd else 'DIRECT / NONE'}",
        f"Command Payload Scope : {'FULL UNREDACTED (offline canonical SHA-256 verifiable)' if not redacted_cmds else 'RECENT (<30d) COMMANDS REDACTED (Ed25519 signature over canonical record)'}",
        f"Live API Reference    : https://exultia.tech/api/fbom?id={fbom.get('fbomId', cve_id)}",
        "",
    ]

    if package_diffs:
        out.append("--------------------------------------------------------------------------------")
        out.append("A. OBSERVED PACKAGE VERSION DIFFS (REAL LAB SANDBOX BEFORE -> AFTER)")
        out.append("--------------------------------------------------------------------------------")
        by_vm: Dict[str, List[Dict[str, Any]]] = {}
        for diff in package_diffs:
            by_vm.setdefault(diff["vmName"], []).append(diff)
        for vm_name, vm_diffs in by_vm.items():
            os_fam = _sanitize_os_label(vm_diffs[0].get("osFamily", vm_name))
            pm = vm_diffs[0].get("packageManager", "")
            ms = vm_diffs[0].get("durationMs", 0)
            out.append(f"--- {vm_name} ({os_fam}, {pm}) [BEFORE]")
            out.append(f"+++ {vm_name} ({os_fam}, {pm}) [AFTER — {ms}ms]")
            for d in vm_diffs:
                out.append(f"- {d['package']:<30} {d['before']}")
                out.append(f"+ {d['package']:<30} {d['after']}")
            out.append("")

    if runtime_transitions:
        out.append("--------------------------------------------------------------------------------")
        out.append("B. OBSERVED 5-STEP REVERSIBLE RUNTIME STATE TRANSITIONS")
        out.append("--------------------------------------------------------------------------------")
        for tr in runtime_transitions:
            os_fam = _sanitize_os_label(tr.get("osFamily", tr["vmName"]))
            out.append(
                f"[PASS] {tr['vmName']:<25} | {tr['gateString']:<14} | {tr['durationMs']:>6}ms | {os_fam}"
            )
            out.append(
                f"       Pre-Probe(rc={tr['preExitCode']} EXPOSED) -> Apply(rc={tr['applyExitCode']} APPLIED) -> "
                f"Post-Probe(rc={tr['postExitCode']} MITIGATED) -> Rollback(rc={tr['rollbackExitCode']} RESTORED) -> "
                f"Post-Rollback(rc={tr['postRollbackExitCode']} EXPOSED)"
            )
        out.append("")

    host_ev_rows = [
        (str(r.get("vmName") or ""), _sanitize_os_label(str(r.get("osFamily") or "")), r.get("hostEvidence"))
        for r in fleet
        if isinstance(r.get("hostEvidence"), dict)
        and str((r.get("hostEvidence") or {}).get("beforeOutput") or "").strip()
        and str((r.get("hostEvidence") or {}).get("afterOutput") or "").strip()
    ]
    if host_ev_rows:
        out.append("--------------------------------------------------------------------------------")
        out.append("B2. LIVE HOST COMMAND & CONFIG SNIPPETS (BEFORE -> AFTER -> ROLLBACK)")
        out.append("--------------------------------------------------------------------------------")
        for vm_name, os_fam, he in host_ev_rows:
            out.append(f"=== [{vm_name}] {os_fam} (captured {he.get('capturedAt', '')}) ===")
            if he.get("configPath"):
                out.append(f"Config / Target : {he.get('configPath')}")
            out.append(f"$ {he.get('inspectCommand', '')}")
            out.append("")
            out.append("--- HOST STATE BEFORE ---")
            out.append(str(he.get("beforeOutput") or "").rstrip())
            out.append("")
            if he.get("applyCommand") and str(he.get("applyCommand")) != "[REDACTED]":
                out.append(">>> COMMAND EXECUTED ON HOST <<<")
                out.append(f"$ {str(he.get('applyCommand')).strip()}")
            if he.get("applyOutput"):
                out.append(">>> HOST APPLY OUTPUT <<<")
                out.append(str(he.get("applyOutput")).rstrip())
            out.append("")
            out.append("+++ HOST STATE AFTER APPLY +++")
            out.append(str(he.get("afterOutput") or "").rstrip())
            cfg_after = str(he.get("configSnippetAfter") or "").strip()
            after_txt = str(he.get("afterOutput") or "").strip()
            if cfg_after and cfg_after != after_txt and cfg_after not in after_txt:
                out.append("")
                out.append(f"+++ CONFIG SNIPPET AFTER ({he.get('configPath') or 'host config'}) +++")
                out.append(cfg_after)
            if he.get("afterRollbackOutput"):
                out.append("")
                out.append("--- HOST STATE AFTER ROLLBACK (RESTORED) ---")
                out.append(str(he.get("afterRollbackOutput")).rstrip())
            out.append("")

    if category == "fail-closed-abstention":
        out.append("--------------------------------------------------------------------------------")
        out.append("A. FAIL-CLOSED ABSTENTION PROOF (REFUSED TO MUTATE SANDBOXES)")
        out.append("--------------------------------------------------------------------------------")
        out.append(f"Rule Evaluated        : {rule_id}")
        out.append(f"Pipeline Decision     : {(stages.get('stage5_publishDecision') or {}).get('status', 'BLOCKED')}")
        out.append("Result                : Exited fail-closed without mutating hosts; advisory NOT promoted to LAB_AND_VENDOR_VERIFIED.")
        out.append("")

    out.append("--------------------------------------------------------------------------------")
    out.append("C. REMEDIATION MANIFEST SUMMARY")
    out.append("--------------------------------------------------------------------------------")
    out.append(f"Fix Summary           : {str(manifest.get('fixSummary') or '').strip()}")
    pkgs = manifest.get("targetPackages") or []
    if pkgs:
        out.append(f"Target Packages       : {', '.join(str(p) for p in pkgs)}")
    if not redacted_cmds:
        cmds = manifest.get("commands") or []
        if cmds:
            out.append("Applied Command(s)    :")
            for c in cmds:
                out.append(f"  $ {str(c).strip()}")
        ver_cmd = str(manifest.get("verificationCommand") or "").strip()
        if ver_cmd:
            out.append(f"Verification Probe    : {ver_cmd}")
        rb_cmd = str(manifest.get("rollbackCommand") or "").strip()
        if rb_cmd:
            out.append(f"Rollback Command      : {rb_cmd}")
    out.append("")

    out.append("--------------------------------------------------------------------------------")
    out.append("D. VERBATIM SANITIZED LAB EXECUTION TRANSCRIPTS (ACTIVE SANDBOXES)")
    out.append("--------------------------------------------------------------------------------")
    active = passed + failed
    if active:
        for r in active:
            st = str(r.get("status") or "UNKNOWN").upper()
            vm = str(r.get("vmName") or "")
            gate = str(r.get("gateString") or "")
            ms = int(r.get("durationMs") or 0)
            log = _sanitize_os_label(str(r.get("redactedOutputLog") or "").replace("\r", " ").replace("\n", " "))
            out.append(f"[{st:<6}] {vm:<25} | {gate:<16} | {ms:>6}ms | {log}")
    else:
        out.append("(No active non-N/A sandboxes executed.)")
    if na:
        out.append(f"\n({len(na)} additional sandbox(es) accurately evaluated as N/A — target OS/package absent.)")
    out.append("")
    return "\n".join(out)


def generate_tangible_evidence_bundles(
    report: Dict[str, Any],
    *,
    api_url: str,
    evidence_dir: Path,
    fail_on_leak: bool = True,
) -> List[Dict[str, Any]]:
    """Fetch full signed FBOM-1.0 records and write concrete proof bundles under evidence_dir."""
    parsed_url = urllib.parse.urlparse(api_url)
    api_base = f"{parsed_url.scheme}://{parsed_url.netloc}"

    # Build ordered, deduplicated selection covering all 5 proof categories
    selected: List[Tuple[str, str, str, str]] = []
    seen_cves: set[str] = set()

    def _add(cve: str, lookup: str, cat: str, lbl: str) -> None:
        key = str(cve or "").strip().upper()
        if not key or key in seen_cves:
            return
        seen_cves.add(key)
        selected.append((key, str(lookup or key).strip(), cat, lbl))

    # 1. Dynamic fresh featured transcripts from live /api/validation/lab-report
    for tr in report.get("featuredTranscripts") or []:
        _add(
            str(tr.get("cveId") or ""),
            str(tr.get("fbomId") or tr.get("cveId") or ""),
            str(tr.get("category") or "verified"),
            str(tr.get("label") or "Live Lab Verification"),
        )

    # 2. Always-included full-unredacted pinned proofs (offline canonical SHA-256 + Ed25519)
    for cve, lookup, cat, lbl in PINNED_UNREDACTED_EVIDENCE:
        _add(cve, lookup, cat, lbl)

    # 3. Supplemental multi-OS pinned-baseline & Windows proofs
    for cve, lookup, cat, lbl in SUPPLEMENTAL_LIVE_EVIDENCE:
        if len(selected) >= 10:
            break
        _add(cve, lookup, cat, lbl)

    evidence_dir.mkdir(parents=True, exist_ok=True)
    artifacts_meta: List[Dict[str, Any]] = []
    written_files: Dict[str, bytes] = {}

    for cve_id, lookup_id, category, label in selected[:10]:
        wrapper = _fetch_fbom_wrapper(api_base, lookup_id)
        if not wrapper:
            continue
        fbom = wrapper.get("fbom") or {}
        prov = fbom.get("provenance") or {}
        fleet = fbom.get("labFleetResults") or []
        stages = fbom.get("pipelineStages") or {}
        rule_id = str((stages.get("stage2_synthesizeFix") or {}).get("ruleFamilyId") or "")

        package_diffs: List[Dict[str, Any]] = []
        runtime_transitions: List[Dict[str, Any]] = []
        passed_cnt = 0
        failed_cnt = 0
        na_cnt = 0

        for vm in fleet:
            st = str(vm.get("status") or "").upper()
            if st == "PASSED":
                passed_cnt += 1
            elif st == "FAILED":
                failed_cnt += 1
            else:
                na_cnt += 1
            if st != "PASSED":
                continue
            vm_name = str(vm.get("vmName") or "")
            os_fam = str(vm.get("osFamily") or vm_name)
            pm = str(vm.get("packageManager") or "")
            dur = int(vm.get("durationMs") or 0)
            for u in _extract_upgrades_from_log(str(vm.get("redactedOutputLog") or "")):
                package_diffs.append(
                    {
                        "vmName": vm_name,
                        "osFamily": os_fam,
                        "packageManager": pm,
                        "durationMs": dur,
                        **u,
                    }
                )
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
                runtime_transitions.append(
                    {
                        "vmName": vm_name,
                        "osFamily": os_fam,
                        "gateString": str(vm.get("gateString") or ""),
                        "preExitCode": pre,
                        "applyExitCode": app,
                        "postExitCode": post,
                        "rollbackExitCode": rb,
                        "postRollbackExitCode": post_rb,
                        "durationMs": dur,
                    }
                )

        # If a package-upgrade entry had zero BEFORE->AFTER diffs (e.g. already-patched sandbox), skip cluttering evidence
        if category == "package-upgrade" and not package_diffs:
            continue

        stem = _safe_filename_stem(cve_id)
        fbom_filename = f"{stem}.fbom.json"
        proof_filename = f"{stem}.proof.txt"

        fbom_text = json.dumps(wrapper, indent=2, ensure_ascii=False) + "\n"
        proof_text = _render_proof_transcript(
            cve_id=cve_id,
            category=category,
            label=label,
            wrapper=wrapper,
            package_diffs=package_diffs,
            runtime_transitions=runtime_transitions,
        )

        if fail_on_leak:
            leaks_j = check_for_leaks(fbom_text)
            leaks_p = check_for_leaks(proof_text)
            if leaks_j or leaks_p:
                raise RuntimeError(f"Leak check failed for {cve_id}: {leaks_j + leaks_p}")

        fbom_bytes = fbom_text.encode("utf-8")
        proof_bytes = proof_text.encode("utf-8")
        written_files[fbom_filename] = fbom_bytes
        written_files[proof_filename] = proof_bytes

        # Summarize tangible evidence in one concise line for Markdown tables
        if package_diffs:
            uniq_vms = list(dict.fromkeys(d["vmName"] for d in package_diffs))
            first = package_diffs[0]
            evidence_summary = (
                f"`{first['package']} {first['before']} → {first['after']}` "
                f"(**{len(package_diffs)}** package upgrades across **{len(uniq_vms)}** sandboxes)"
            )
        elif runtime_transitions:
            gates = list(dict.fromkeys(t["gateString"] for t in runtime_transitions))
            evidence_summary = (
                f"**{len(runtime_transitions)}** sandboxes verified `{gates[0]}` "
                f"(`Exposed → Mitigated → Rolled Back → Restored`)"
            )
        elif category == "fail-closed-abstention":
            evidence_summary = f"Fail-closed `{rule_id}` (`exit 2`, 0 host mutations, not promoted)"
        else:
            evidence_summary = f"**{passed_cnt}/{passed_cnt + failed_cnt}** sandboxes PASSED (`{rule_id}`)"

        host_ev_samples: List[Dict[str, Any]] = []
        for vm in fleet:
            he = vm.get("hostEvidence")
            if (
                isinstance(he, dict)
                and str(he.get("beforeOutput") or "").strip()
                and str(he.get("afterOutput") or "").strip()
            ):
                host_ev_samples.append(
                    {
                        "vmName": str(vm.get("vmName") or ""),
                        "osFamily": _sanitize_os_label(str(vm.get("osFamily") or "")),
                        "inspectCommand": str(he.get("inspectCommand") or ""),
                        "configPath": str(he.get("configPath") or ""),
                        "beforeOutput": str(he.get("beforeOutput") or ""),
                        "afterOutput": str(he.get("afterOutput") or ""),
                        "afterRollbackOutput": str(he.get("afterRollbackOutput") or ""),
                    }
                )

        artifacts_meta.append(
            {
                "cveId": cve_id,
                "fbomId": str(fbom.get("fbomId") or ""),
                "category": category,
                "label": label,
                "ruleFamilyId": rule_id,
                "verificationOrigin": str(fbom.get("verificationOrigin") or ""),
                "verifiedAt": str(prov.get("verifiedAt") or ""),
                "sha256Digest": str(prov.get("sha256Digest") or ""),
                "keyId": str(prov.get("keyId") or ""),
                "ed25519Signed": bool(str(prov.get("signature") or "").startswith("ed25519:")),
                "hasRootKeyDelegation": isinstance(prov.get("keyDelegation"), dict),
                "unredactedFullRecord": not bool(wrapper.get("redactedRecentCommands")),
                "passedSandboxes": passed_cnt,
                "failedSandboxes": failed_cnt,
                "notApplicableSandboxes": na_cnt,
                "packageDiffsCount": len(package_diffs),
                "samplePackageDiffs": package_diffs[:4],
                "runtimeTransitionsCount": len(runtime_transitions),
                "hostEvidenceCount": len(host_ev_samples),
                "sampleHostEvidence": host_ev_samples[:2],
                "evidenceSummary": evidence_summary,
                "fbomFile": fbom_filename,
                "fbomFileSha256": _sha256_bytes(fbom_bytes),
                "proofFile": proof_filename,
                "proofFileSha256": _sha256_bytes(proof_bytes),
            }
        )

    # Remove stale artifact files from previous refreshes so SHA256SUMS.txt stays exact
    keep_names = set(written_files.keys()) | {"EVIDENCE_MANIFEST.json", "SHA256SUMS.txt", "README.md"}
    for existing in evidence_dir.iterdir():
        if existing.is_file() and existing.name not in keep_names:
            try:
                existing.unlink()
            except OSError:
                pass

    for fname, content in written_files.items():
        (evidence_dir / fname).write_bytes(content)

    manifest_doc = {
        "schemaVersion": "EXULTIA-LAB-EVIDENCE-MANIFEST-1.0",
        "generatedAt": str(report.get("generatedAt") or datetime.now(timezone.utc).isoformat()),
        "rootEd25519PublicKeyHex": "697387a02d023e171b2fc82d4d8b2cc2264816278caec71b191edad5fa570853",
        "verifierScript": "scripts/verify-lab-evidence.py",
        "artifactCount": len(artifacts_meta),
        "artifacts": artifacts_meta,
    }
    manifest_bytes = (json.dumps(manifest_doc, indent=2, ensure_ascii=False) + "\n").encode("utf-8")
    (evidence_dir / "EVIDENCE_MANIFEST.json").write_bytes(manifest_bytes)
    written_files["EVIDENCE_MANIFEST.json"] = manifest_bytes

    # Write deterministic SHA256SUMS.txt
    sums_lines = [f"{_sha256_bytes(written_files[name])}  {name}" for name in sorted(written_files.keys())]
    (evidence_dir / "SHA256SUMS.txt").write_text("\n".join(sums_lines) + "\n", encoding="utf-8")

    # Write browsable README.md inside lab-reports/evidence/
    readme_lines = [
        "# Exultia Tangible Lab Proof Artifacts",
        "",
        "Cryptographically signed, independently verifiable proof bundles generated directly from Exultia's "
        "28-sandbox Linux & Windows Server validation lab. Each finding includes:",
        "",
        "- **`<CVE>.proof.txt`**: Unified-diff style `BEFORE -> AFTER` package upgrades, 5-step runtime state transitions (`Exposed -> Applied -> Mitigated -> Rolled Back -> Restored`), and verbatim sanitized lab execution logs.",
        "- **`<CVE>.fbom.json`**: Full `FBOM-1.0` JSON record with Root-delegated Ed25519 signature (`keyDelegation` + `provenance.signature`) verifiable offline against Exultia's pinned Root Ed25519 key (`697387a02d023e171b2fc82d4d8b2cc2264816278caec71b191edad5fa570853`).",
        "- **`EVIDENCE_MANIFEST.json` & `SHA256SUMS.txt`**: Machine-readable manifest and SHA-256 checksums.",
        "",
        "## Offline Verification (Zero Exultia Code Required)",
        "",
        "```bash",
        "sha256sum -c lab-reports/evidence/SHA256SUMS.txt   # run inside lab-reports/evidence/",
        "python3 scripts/verify-lab-evidence.py --strict",
        "```",
        "",
        "## Committed Proof Bundles",
        "",
        "| CVE / Advisory | Category | Observed Tangible Lab Proof | Artifacts | Crypto Proof |",
        "| :--- | :--- | :--- | :--- | :--- |",
    ]
    for a in artifacts_meta:
        crypto_badge = (
            "✅ Ed25519 + Full SHA-256"
            if (a["ed25519Signed"] and a["unredactedFullRecord"])
            else ("✅ Ed25519 Signed" if a["ed25519Signed"] else "SHA-256")
        )
        readme_lines.append(
            f"| `{a['cveId']}` | `{a['category']}` | {a['evidenceSummary']} | "
            f"[Diff Proof]({a['proofFile']}) · [Signed FBOM]({a['fbomFile']}) | {crypto_badge} |"
        )
    readme_lines.append("")
    (evidence_dir / "README.md").write_text("\n".join(readme_lines), encoding="utf-8")

    return artifacts_meta


def check_for_leaks(markdown_text: str) -> List[str]:
    findings: List[str] = []
    for name, pat in LEAK_PATTERNS:
        m = pat.search(markdown_text)
        if m:
            findings.append(f"{name}: {m.group(0)[:40]}")
    return findings


def render_report_markdown(
    report: Dict[str, Any],
    ci_runs: List[Dict[str, Any]],
    *,
    repo: str = DEFAULT_GH_REPO,
    fingerprint: str = "",
    is_daily_snapshot: bool = False,
    evidence_artifacts: Optional[List[Dict[str, Any]]] = None,
) -> str:
    summary = report.get("summary") or {}
    corpus = summary.get("semanticCorpus") or {}
    fleet = report.get("sandboxFleet") or []
    daily = report.get("dailyVelocity") or []
    top_rules = report.get("topRuleFamiliesLast30d") or []
    highlights = report.get("recentVerifiedHighlights") or []
    chrono = report.get("latestChronologicalVerified") or []
    abstentions = report.get("recentHonestAbstentions") or []
    transcripts = report.get("featuredTranscripts") or []
    endpoints = report.get("verificationEndpoints") or {}

    generated_at = str(report.get("generatedAt") or datetime.now(timezone.utc).isoformat())
    snapshot_day = generated_at[:10]
    latest_ver_at = summary.get("latestVerificationAt")

    latest_ci = next((r for r in ci_runs if r.get("status") == "completed"), ci_runs[0] if ci_runs else None)
    latest_ci_pass = next(
        (r for r in ci_runs if r.get("status") == "completed" and r.get("conclusion") == "success"),
        None,
    )

    lines: List[str] = []
    if fingerprint:
        lines.append(f"<!-- exultia-lab-fingerprint: {fingerprint} -->")

    if is_daily_snapshot:
        lines.append(f"# Exultia Multi-OS Validation Lab Digest — {snapshot_day}")
        lines.append("")
        lines.append(
            f"> Daily archived snapshot from Exultia's live continuous validation lab. "
            f"For the always-current live report, see [`LAB_VALIDATION_REPORT.md`](../LAB_VALIDATION_REPORT.md) "
            f"or browse [`lab-reports/`](README.md)."
        )
    else:
        lines.append("# Exultia Continuous Multi-OS Validation Lab Report")
        lines.append("")
        lines.append(
            f"[![Update Validation Lab Report](https://github.com/{repo}/actions/workflows/update-lab-report.yml/badge.svg)]"
            f"(https://github.com/{repo}/actions/workflows/update-lab-report.yml) "
            f"[![Independent Exultia Verification Suite](https://github.com/{repo}/actions/workflows/verify-exultia.yml/badge.svg)]"
            f"(https://github.com/{repo}/actions/workflows/verify-exultia.yml)"
        )
        lines.append("")
        lines.append(
            "**Proof of continuous function — no local lab required.** This document is automatically regenerated "
            "and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and "
            "independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable "
            "**FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature."
        )

    lines.append("")
    lines.append(
        f"- **Report Generated (UTC):** `{_fmt_utc_short(generated_at)}`  "
    )
    lines.append(
        f"- **Latest Lab Verification (UTC):** `{_fmt_utc_short(latest_ver_at)}`  "
    )
    if not is_daily_snapshot:
        lines.append("- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  ")
        if evidence_artifacts:
            lines.append(
                f"- **Tangible Signed Proof Bundles:** [`lab-reports/evidence/`](lab-reports/evidence/README.md) "
                f"(`{len(evidence_artifacts)}` signed FBOM-1.0 JSON + Before/After diff transcripts · [`SHA256SUMS.txt`](lab-reports/evidence/SHA256SUMS.txt))  "
            )
    elif evidence_artifacts:
        lines.append(
            f"- **Tangible Signed Proof Bundles:** [`evidence/`](evidence/README.md) "
            f"(`{len(evidence_artifacts)}` signed FBOM-1.0 JSON + Before/After diff transcripts)  "
        )
    lines.append("- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  ")
    lines.append("- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 1: Executive Scorecard
    lines.append("## 1. At-a-Glance Proof Summary")
    lines.append("")
    lines.append("| Validation Metric | Live Observed Value | What This Proves |")
    lines.append("| :--- | :--- | :--- |")
    total_tracked = int(summary.get("totalAdvisoriesTracked") or 0)
    total_fboms = int(summary.get("totalFboms") or 0)
    non_os_cnt = max(0, total_tracked - total_fboms)
    non_os_note = f" ({_fmt_int(total_fboms)} OS-scoped FBOMs; {_fmt_int(non_os_cnt)} non-OS / informational advisories excluded)" if non_os_cnt > 0 else ""
    lines.append(
        f"| **Disclosed Advisories Tracked (UVI Catalog)** | **{_fmt_int(total_tracked)}** total "
        f"(`+{_fmt_int(summary.get('advisoriesPublishedLast7d'))}` last 7d / `+{_fmt_int(summary.get('advisoriesPublishedLast30d'))}` last 30d) | "
        f"Newly disclosed CVEs & security advisories continuously ingested daily{non_os_note}. |"
    )
    distinct_sigs = int(summary.get("distinctVerifiedSignaturesCount") or 0)
    distinct_rules = int(summary.get("distinctVerifiedRuleFamiliesCount") or 0)
    sig_note = (
        f" across **{_fmt_int(distinct_sigs)}** distinct live-tested executable command signatures ({_fmt_int(distinct_rules)} rule families)"
        if distinct_sigs > 0
        else (f" across **{_fmt_int(distinct_rules)}** distinct live-tested rule families" if distinct_rules > 0 else "")
    )
    lines.append(
        f"| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **{_fmt_int(summary.get('labVerifiedTotal'))}** verified{sig_note} "
        f"(`+{_fmt_int(summary.get('labVerifiedLast24h'))}` 24h / `+{_fmt_int(summary.get('labVerifiedLast7d'))}` 7d / `+{_fmt_int(summary.get('labVerifiedLast30d'))}` 30d) | "
        f"Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |"
    )
    indiv_cnt = summary.get("individualVerifiedCount")
    cloned_cnt = summary.get("signatureClonedCount")
    wua_cnt = summary.get("windowsWuaSyntaxCheckedCount")
    if indiv_cnt is not None or cloned_cnt is not None or wua_cnt is not None:
        lines.append(
            f"| **Verification Scope Breakdown (`individual` / `signature-cloned` / `WUA syntax+COM`)** | "
            f"**{_fmt_int(indiv_cnt)}** individually executed · **{_fmt_int(cloned_cnt)}** rule-family signature-attributed · **{_fmt_int(wua_cnt)}** Windows WUA syntax/COM checked | "
            f"Explicitly separates direct single-CVE sandbox runs from `LIVE_SANDBOX_RULE_FAMILY_SIGNATURE` cloned proofs and `WUA_SYNTAX_AND_COM_VERIFIED` Windows KB syntax/COM searches (no forced reboot). |"
        )
    lines.append(
        f"| **Fail-Closed Queue / Honest Abstentions** | **{_fmt_int(summary.get('awaitingOrAbstainedCount'))}** held back at `PUBLISHED_VENDOR_METHODOLOGY` | "
        f"Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |"
    )
    active_cnt = int(summary.get("activeSandboxTargetsCount") or 0)
    total_fleet_cnt = int(summary.get("registeredFleetDescriptorsCount") or len(fleet))
    vuln_cnt = sum(1 for vm in fleet if str(vm.get("category") or "") in ("vulnerable-baseline", "windows-hyperv"))
    baseline_note = (
        f" (including **{vuln_cnt}** pinned/full-kernel Linux & Windows Server vulnerable baselines)"
        if vuln_cnt
        else ""
    )
    win_cnt = sum(1 for vm in fleet if str(vm.get("category") or "") == "windows-hyperv")
    linux_cnt = max(0, total_fleet_cnt - win_cnt)
    lines.append(
        f"| **Continuous Multi-OS Lab Fleet** | **{total_fleet_cnt} registered sandboxes** ({linux_cnt} always-on Linux + {win_cnt} supported Windows Server Proxmox VE KVM baselines){baseline_note} | "
        f"Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and {win_cnt} supported Windows Server generations (2016, 2019, 2022 & 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |"
    )
    lines.append(
        f"| **Adversarial Semantic Validation Corpus** | **{corpus.get('passedScenarios', 0)}/{corpus.get('totalScenarios', 0)} PASS** "
        f"(`{corpus.get('precisionPercent', 100)}%` precision, `{corpus.get('falseRemediationRatePercent', 0)}%` false remediations, "
        f"`{corpus.get('abstentionAccuracyPercent', 100)}%` abstention accuracy) | "
        f"Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |"
    )
    if latest_ci:
        ci_conc = (latest_ci.get("conclusion") or latest_ci.get("status") or "unknown").upper()
        ci_icon = "✅" if ci_conc == "SUCCESS" else ("⏳" if latest_ci.get("status") != "completed" else "⚠️")
        ci_cell = f"{ci_icon} **{ci_conc}** — [Run #{latest_ci.get('runNumber', latest_ci.get('id'))}]({latest_ci.get('htmlUrl')}) (`{_fmt_utc_short(latest_ci.get('createdAt'))}`)"
        if latest_ci_pass and latest_ci_pass.get("id") != latest_ci.get("id"):
            ci_cell += f" (last pass: [#{latest_ci_pass.get('runNumber')}]({latest_ci_pass.get('htmlUrl')}))"
    else:
        ci_cell = f"[View GitHub Actions runs](https://github.com/{repo}/actions/workflows/{DEFAULT_CI_WORKFLOW})"
    lines.append(
        f"| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | {ci_cell} | "
        f"Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |"
    )
    lines.append("")

    # Section 2: Tangible Lab Fix Artifacts (Before -> After Proof Bundles)
    if evidence_artifacts:
        ev_prefix = "evidence/" if is_daily_snapshot else "lab-reports/evidence/"
        total_pkg_diffs = sum(int(a.get("packageDiffsCount") or 0) for a in evidence_artifacts)
        total_rt_trans = sum(int(a.get("runtimeTransitionsCount") or 0) for a in evidence_artifacts)
        total_host_ev = sum(int(a.get("hostEvidenceCount") or 0) for a in evidence_artifacts)
        full_unredacted = sum(1 for a in evidence_artifacts if a.get("unredactedFullRecord"))
        lines.append("## 2. Tangible Lab Fix Artifacts (Before → After Proof Bundles)")
        lines.append("")
        lines.append(
            f"Rather than publishing summary counts alone, every report refresh commits **{len(evidence_artifacts)} self-contained, "
            f"Root-delegated Ed25519-signed lab proof bundles** directly under [`{ev_prefix}`]({ev_prefix}README.md) "
            f"(and uploads them as an immutable GitHub Actions artifact `exultia-lab-evidence`). "
            f"This snapshot captures **{total_host_ev} live host Before → After command & config snapshots**, "
            f"**{total_pkg_diffs} observed `BEFORE → AFTER` OS package upgrades**, "
            f"**{total_rt_trans} verified 5-step reversible runtime guard transitions**, and **{full_unredacted} full unredacted canonical SHA-256 + Ed25519 proofs** — "
            f"independently verifiable offline via `python3 scripts/verify-lab-evidence.py --strict`:"
        )
        lines.append("")
        lines.append("| CVE / Advisory | Proof Type | Concrete Observed Lab Result (`BEFORE → AFTER`) | Committed Artifacts | Cryptographic Proof |")
        lines.append("| :--- | :--- | :--- | :--- | :--- |")
        for a in evidence_artifacts:
            cve = str(a.get("cveId") or "")
            cve_cell = f"[`{cve}`](https://exultia.tech/cve/{cve.lower()})" if cve.upper().startswith("CVE-") else f"`{cve}`"
            art_cell = f"[Diff Proof]({ev_prefix}{a['proofFile']}) · [Signed FBOM]({ev_prefix}{a['fbomFile']})"
            crypto_cell = (
                "✅ Ed25519 + Full SHA-256"
                if (a.get("ed25519Signed") and a.get("unredactedFullRecord"))
                else ("✅ Ed25519 Signed" if a.get("ed25519Signed") else "SHA-256")
            )
            lines.append(
                f"| {cve_cell} | `{a.get('category', '')}` | {a.get('evidenceSummary', '')} | {art_cell} | {crypto_cell} |"
            )
        lines.append("")

        # Inline live host command & config snippet showcase (Before -> After -> Rollback)
        snippet_items = [a for a in evidence_artifacts if a.get("sampleHostEvidence")]
        if snippet_items:
            lines.append("### Live Host Command & Config Snippets (Before → After → Rollback)")
            lines.append("")
            lines.append(
                "Actual command output and configuration snippets captured directly on Exultia's Linux and Windows Server lab hosts "
                "(cryptographically bound inside each signed `.fbom.json` above):"
            )
            lines.append("")
            for idx, a in enumerate(snippet_items[:6]):
                he = a["sampleHostEvidence"][0]
                cve = str(a.get("cveId") or "")
                open_attr = " open" if idx < 2 else ""
                lines.append(f"<details{open_attr}>")
                lines.append(
                    f"<summary><strong><code>{cve}</code> — {a.get('label', '')}</strong> "
                    f"(<code>{he.get('vmName', '')}</code> · <a href=\"{ev_prefix}{a['proofFile']}\">full multi-OS proof</a>)</summary>"
                )
                lines.append("")
                if he.get("configPath"):
                    lines.append(f"- **Host Config / Target:** `{he['configPath']}`")
                lines.append(f"- **Host Inspection Command:** `{he.get('inspectCommand', '')}`")
                lines.append("")
                lines.append("```diff")
                lines.append(f"# --- BEFORE ({he.get('vmName', '')}) ---")
                for ln in str(he.get("beforeOutput") or "").splitlines()[:10]:
                    safe_ln = ln.replace("```", "'''")
                    lines.append(f"- {safe_ln}")
                lines.append(f"# +++ AFTER APPLY ({he.get('vmName', '')}) +++")
                for ln in str(he.get("afterOutput") or "").splitlines()[:14]:
                    safe_ln = ln.replace("```", "'''")
                    lines.append(f"+ {safe_ln}")
                if he.get("afterRollbackOutput"):
                    lines.append("# --- AFTER ROLLBACK (RESTORED) ---")
                    for ln in str(he.get("afterRollbackOutput") or "").splitlines()[:8]:
                        safe_ln = ln.replace("```", "'''")
                        lines.append(f"  {safe_ln}")
                lines.append("```")
                lines.append("")
                lines.append("</details>")
                lines.append("")

        lines.append(
            f"> **Verify All Artifacts Offline (Zero Exultia Code):** Run `python3 scripts/verify-lab-evidence.py --strict` "
            f"to independently check [`SHA256SUMS.txt`]({ev_prefix}SHA256SUMS.txt), Root Ed25519 key delegation, operational Ed25519 signatures, "
            f"unredacted canonical payload digests, live host Before/After snippets, and real `BEFORE != AFTER` fix diffs across all committed bundles."
        )
        lines.append("")

    # Section 2B: Plain-English Legend
    lines.append("## 2B. How to Read the 5-Step Lab Proof Gates" if evidence_artifacts else "## 2. How to Read the 5-Step Lab Proof Gates")
    lines.append("")
    lines.append(
        "Every remediation tested by Exultia's continuous lab records a 5-stage exit-code gate string "
        "`GATE:<pre>:<apply>:<post>:<rollback>:<post_rollback>` per target OS:"
    )
    lines.append("")
    lines.append("| Gate Signature | Meaning in Plain English |")
    lines.append("| :--- | :--- |")
    lines.append("| `GATE:1:0:0:0:1` | **Reversible Runtime Guard Verified:** Target verified exposed before (`1`) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original state restored (`1`). |")
    lines.append("| `GATE:2:0:0:0:2` | **Reversible Guard Verified (Non-Zero Pre-Probe Exit `2`):** Pre-fix probe returned exit code `2` (config/file absent before apply) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original absent state restored (`2`). |")
    lines.append("| `GATE:0:0:0:0:0` (`UPGRADED: old -> new`) | **Native Package / Policy Verified:** Shell syntax validated (`sh -n`) and native distro package manager upgrade completed cleanly (`0`) with exact `BEFORE -> AFTER` package version diffs recorded on pinned vulnerable baselines. |")
    lines.append("| `WUA_SYNTAX_AND_COM_VERIFIED` | **Windows Server MSRC KB Validation:** PowerShell AST syntax parsed cleanly, `Get-HotFix` queried, and `Microsoft.Update.Session` WUA COM search executed on Windows Server (stages KB for maintenance-window install without forcing an unscheduled reboot). |")
    lines.append("| `N/A:PKG_ABSENT` | **Safe Non-Destructive Skip (`N/A`):** Target package/service is absent in that minimal OS image; remediation verified syntax-clean (`sh -n`) and recorded `N/A` (never `PASSED`) without installing unrelated software. |")
    lines.append("| `GATE:1:2:1:0:1` | **Honest Fail-Closed Abstention:** Remediation exited `2` (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) with zero host mutation; advisory is **not** promoted to `LAB_AND_VENDOR_VERIFIED`. |")
    lines.append("")
    lines.append(
        "> **Signature-Group Attribution (`LIVE_SANDBOX_RULE_FAMILY_SIGNATURE`):** To avoid redundantly burning thousands of sandbox hours running byte-identical commands (e.g., multiple kernel CVEs fixed by the same distro `linux-image-generic` upgrade command), the validation orchestrator deduplicates pending FBOMs by normalized executable command signature, executes each unique signature live across the multi-OS fleet, and attributes the resulting sandbox proof (including `signatureGroupSize` and `representativeTargetId` inside each FBOM's `verificationScope`) to all advisories sharing that exact command payload."
    )
    lines.append("")
    lines.append(
        "> **Baseline History Note (2026-12-09 / 2026-12-14):** All remediation proofs were wiped and rebuilt from scratch on `2026-12-09` under the strict multi-OS gate (eliminating legacy `NOT_APPLICABLE` passes, retired CentOS 7 / FreeBSD slots, and historical synthetic rows); EOL Windows Server 2008 R2 / 2012 R2 baselines were retired on `2026-12-14`, focusing the continuous fleet on 28 active sandboxes (24 Linux + 4 supported Windows Server generations: 2016, 2019, 2022, and 2025). Any counts prior to `2026-12-09` in `lab-reports/` reflect the pre-reset corpus."
    )
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 3: Recently Disclosed Issues Tested & Implemented
    lines.append("## 3. Recently Disclosed Issues Tested & Implemented")
    lines.append("")
    lines.append(
        "Below is a diverse live sample of the most recently validated advisories across runtime guards, "
        "crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID "
        "to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.  \n"
        "_Vetted Linux: `Ubu` (Ubuntu 24.04), `Deb` (Debian 12), `Rky` (Rocky 9), `Alp` (Alpine) · "
        "Windows Server Lab VMs: `WS25` (2025), `WS22` (2022), `WS19` (2019), `WS16` (2016)._"
    )
    lines.append("")
    if highlights:
        lines.append("| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | Vetted Linux & Windows VMs | Full Fleet | Gate Proof |")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :--- | :--- |")
        for item in highlights[:20]:
            cve = str(item.get("cveId") or item.get("targetId") or "")
            api_url = str(item.get("fbomApiUrl") or "")
            if cve.upper().startswith("CVE-"):
                cve_page = f"https://exultia.tech/cve/{cve.lower()}"
                cve_link = f"[`{cve}`]({cve_page})" + (f" ([FBOM]({api_url}))" if api_url else "")
            else:
                cve_link = f"[`{cve}`]({api_url})" if api_url else f"`{cve}`"
            sev = _sev_badge(str(item.get("severity") or ""), item.get("cvssScore"), bool(item.get("isKnownExploited")))
            title = _md_escape(item.get("title") or "", max_len=78)
            rule = str(item.get("ruleFamilyId") or "")
            desc = f"{title}<br>`{rule}`"
            os_matrix_cell = _os_matrix_cell(item)
            p = int(item.get("passedSandboxes") or 0)
            f = int(item.get("failedSandboxes") or 0)
            na = int(item.get("notApplicableSandboxes") or 0)
            applicable = p + f
            fleet_cell = f"**{p}/{applicable}** PASS" + (f" ({na} N/A)" if na else "")
            gate = str(item.get("sampleGateString") or "—")
            ms = int(item.get("sampleDurationMs") or 0)
            gate_cell = f"`{gate}`" + (f" ({ms}ms)" if ms > 0 else "")
            lines.append(
                f"| `{_fmt_utc_short(item.get('verifiedAt'))}` | {cve_link} | {sev} | {desc} | {os_matrix_cell} | {fleet_cell} | {gate_cell} |"
            )
    else:
        lines.append("_No recent lab-verified entries returned by API._")
    lines.append("")

    if chrono:
        lines.append("<details>")
        lines.append(f"<summary><strong>Expand Raw Chronological Latest {len(chrono)} Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>")
        lines.append("")
        lines.append("| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
        for item in chrono:
            cve = str(item.get("cveId") or item.get("targetId") or "")
            api_url = str(item.get("fbomApiUrl") or "")
            cve_link = f"[`{cve}`]({api_url})" if api_url else f"`{cve}`"
            p = int(item.get("passedSandboxes") or 0)
            f = int(item.get("failedSandboxes") or 0)
            sha = str(item.get("sha256Digest") or "")
            sha_short = sha[:23] + "…" if len(sha) > 24 else sha
            lines.append(
                f"| `{_fmt_utc_short(item.get('verifiedAt'))}` | {cve_link} | `{item.get('ruleFamilyId', '')}` | "
                f"`{item.get('shortTech', '')}` | `{p}/{p + f}` | `{sha_short}` |"
            )
        lines.append("")
        lines.append("</details>")
        lines.append("")

    lines.append("---")
    lines.append("")

    # Section 4: Honest Fail-Closed Abstentions
    lines.append("## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)")
    lines.append("")
    lines.append(
        "A core difference between deterministic remediation and hype is knowing when **not** to touch a server. "
        "When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's "
        "lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, "
        "and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:"
    )
    lines.append("")
    if abstentions:
        lines.append("| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |")
        lines.append("| :--- | :--- | :--- | :--- | :--- | :--- |")
        for ab in abstentions[:10]:
            cve = str(ab.get("cveId") or ab.get("targetId") or "")
            api_url = str(ab.get("fbomApiUrl") or "")
            cve_link = f"[`{cve}`]({api_url})" if api_url else f"`{cve}`"
            sev = _sev_badge(str(ab.get("severity") or ""), ab.get("cvssScore"), False)
            reason = _md_escape(ab.get("abstentionReason") or "", max_len=115)
            lines.append(
                f"| `{_fmt_utc_short(ab.get('verifiedAt'))}` | {cve_link} | {sev} | "
                f"`{ab.get('ruleFamilyId', '')}` | `{ab.get('gateString', '')}` | {reason} |"
            )
    else:
        lines.append("_All currently queued items have passed lab verification; zero unresolved fail-closed abstentions in the latest batch._")
    lines.append("")
    lines.append("---")
    lines.append("")

    # Section 5: 14-Day Velocity & Rule Coverage
    lines.append("## 5. 14-Day Continuous Validation Velocity & Rule Coverage")
    lines.append("")
    if daily:
        max_ver = max((int(d.get("labVerified") or 0) for d in daily), default=1)
        lines.append("### Daily Activity (Last 14 UTC Days)")
        lines.append("")
        lines.append("| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |")
        lines.append("| :--- | ---: | ---: | ---: | :--- |")
        for d in daily:
            ver_cnt = int(d.get("labVerified") or 0)
            bar = _ascii_bar(ver_cnt, max_ver, width=16)
            lines.append(
                f"| `{d.get('date', '')}` | {_fmt_int(d.get('advisoriesPublished'))} | "
                f"**{_fmt_int(ver_cnt)}** | {_fmt_int(d.get('heldBackOrQueued'))} | `{bar}` |"
            )
        lines.append("")

    if top_rules:
        lines.append("### Top Implemented Remediation Rule Families (Last 30 Days)")
        lines.append("")
        lines.append("| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |")
        lines.append("| :--- | :--- | ---: | :--- |")
        for rf in top_rules[:15]:
            rf_id = str(rf.get("ruleFamilyId") or "")
            tech_lbl = _display_tech_for_rule(rf_id, str(rf.get("shortTech") or ""))
            lines.append(
                f"| `{rf_id}` | `{tech_lbl}` | "
                f"**{_fmt_int(rf.get('verifiedCount'))}** | `{_fmt_utc_short(rf.get('latestVerifiedAt'))}` |"
            )
        lines.append("")

    lines.append("---")
    lines.append("")

    # Section 6: Multi-OS Lab Sandbox Matrix
    lines.append("## 6. Multi-OS Validation Lab Matrix")
    lines.append("")
    lines.append(
        "Pending Vantage FBOMs are tested across isolated Linux distribution sandboxes, pinned unpatched point-release baselines "
        "(ephemeral `--rm` containers for package upgrades), a full-kernel Ubuntu 22.04.0 GA VM, and 4 supported Microsoft Windows Server Proxmox VE KVM VMs (2016, 2019, 2022, and 2025 — IIS + ASP.NET + WUA COM) with deterministic snapshot reversion "
        "(plus the 4 vetted Linux distributions verified independently via GitHub Actions 9-Gate CI):"
    )
    lines.append("")
    if fleet:
        cat_labels = {
            "vetted-linux": "Vetted Linux (Continuous Lab + 9-Gate CI)",
            "vulnerable-baseline": "Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM)",
            "extended-linux": "Extended Linux Matrix (Continuous Lab)",
            "bsd-qemu": "BSD QEMU VM (Optional Lab Target)",
            "windows-hyperv": "Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM)",
        }
        lines.append("| Target ID | Operating System / Distribution | Package Manager | Lab Tier |")
        lines.append("| :--- | :--- | :--- | :--- |")
        for vm in fleet:
            cat = cat_labels.get(str(vm.get("category") or ""), str(vm.get("category") or ""))
            lines.append(
                f"| `{vm.get('vmName', '')}` | {_md_escape(vm.get('osFamily', ''), 120)} | "
                f"`{vm.get('packageManager', '')}` | {cat} |"
            )
        lines.append("")

    lines.append("---")
    lines.append("")

    # Section 7: Live Sanitized Lab Execution Log Excerpts
    lines.append("## 7. Live Sanitized Lab Execution Log Excerpts")
    lines.append("")
    lines.append(
        "Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. "
        "Internal network addresses and host paths are stripped automatically before publication."
    )
    lines.append("")
    if transcripts:
        for idx, tr in enumerate(transcripts):
            open_attr = " open" if idx == 0 else ""
            tr_cve = str(tr.get("cveId") or "")
            tr_label = str(tr.get("label") or "Lab Execution Transcript")
            lines.append(f"<details{open_attr}>")
            lines.append(
                f"<summary><strong>{tr_label}</strong> — <code>{tr_cve}</code> "
                f"(<code>{tr.get('ruleFamilyId', '')}</code>, verified <code>{_fmt_utc_short(tr.get('verifiedAt'))}</code>)</summary>"
            )
            lines.append("")
            lines.append(
                f"- **Advisory:** `{tr_cve}` — {_md_escape(tr.get('title', ''), 140)} (`{tr.get('severity', '')}`)"
            )
            cve_page_note = (
                f" | **Interactive Proof Matrix:** [`exultia.tech/cve/{tr_cve.lower()}`](https://exultia.tech/cve/{tr_cve.lower()})"
                if tr_cve.upper().startswith("CVE-")
                else ""
            )
            lines.append(
                f"- **Live Proof JSON:** [{tr.get('fbomId', '')}]({tr.get('fbomApiUrl', '')}) "
                f"| **SHA-256:** `{str(tr.get('sha256Digest') or '')[:32]}…`{cve_page_note}"
            )
            lines.append(
                f"- **Sandbox Verdict:** `{tr.get('passedCount', 0)} PASSED` · "
                f"`{tr.get('failedCount', 0)} FAILED` · `{tr.get('notApplicableCount', 0)} N/A`"
            )
            lines.append("")
            lines.append("```text")
            for ex in tr.get("executions") or []:
                st = str(ex.get("status") or "UNKNOWN").ljust(6)
                vm = str(ex.get("vmName") or "").ljust(25)
                gate = str(ex.get("gateString") or "").ljust(18)
                ms = f"{int(ex.get('durationMs') or 0):>6}ms"
                log_txt = str(ex.get("log") or "").replace("```", "'''")
                lines.append(f"[{st}] {vm} | {gate} | {ms} | {log_txt}")
            lines.append("```")
            lines.append("")
            lines.append("</details>")
            lines.append("")
    else:
        lines.append("_No transcripts available in current snapshot._")
        lines.append("")

    lines.append("---")
    lines.append("")

    # Section 8: Independent Spot-Check
    lines.append("## 8. Independently Spot-Check Any Entry (Zero Trust Required)")
    lines.append("")
    lines.append(
        "Don't take a committed Markdown file at face value — every number above can be checked directly "
        "against live `https://exultia.tech` APIs or reproduced on your own Linux machine in under 60 seconds:"
    )
    lines.append("")
    sample_fbom = (highlights[0].get("fbomId") if highlights else None) or "FBOM-UVI-2026-12-00000242"
    lines.append("```bash")
    lines.append("# 1. Fetch this exact live lab validation dataset directly from exultia.tech")
    lines.append("curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'")
    lines.append("")
    lines.append("# 2. Inspect any individual Fix Bill of Materials (FBOM-1.0) proof record")
    lines.append(f"curl -fsSL 'https://exultia.tech/api/fbom?id={sample_fbom}' | jq '.fbom | {{fbomId, cveOrBundleId, verificationOrigin, provenance}}'")
    lines.append("")
    lines.append("# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)")
    lines.append(f"curl -fsSLO https://raw.githubusercontent.com/{repo}/main/scripts/verify-provenance.py")
    lines.append("python3 verify-provenance.py")
    lines.append("")
    lines.append("# 4. Independently verify all committed signed lab proof artifacts offline (Ed25519 + SHA-256 + Before/After diffs)")
    lines.append("python3 scripts/verify-lab-evidence.py --strict")
    lines.append("")
    lines.append("# 5. Check the 115-scenario adversarial semantic validation corpus")
    lines.append(f"curl -fsSL {endpoints.get('semanticCorpus', 'https://exultia.tech/api/validation/corpus')} | jq '{{totalScenarios, passedScenarios, failedScenarios, metrics}}'")
    lines.append("```")
    lines.append("")
    if not is_daily_snapshot:
        lines.append(
            "Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? "
            "See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), "
            "or [`MICROVM_LAB.md`](MICROVM_LAB.md)."
        )
        lines.append("")

    return "\n".join(lines).rstrip() + "\n"


def update_archive_index(archive_dir: Path, keep_days: int = 30) -> None:
    archive_dir.mkdir(parents=True, exist_ok=True)
    snapshots = sorted(
        [p for p in archive_dir.glob("????-??-??.md") if p.is_file()],
        key=lambda p: p.name,
        reverse=True,
    )

    # Trim snapshots older than keep_days so repo stays compact
    for old_file in snapshots[keep_days:]:
        try:
            old_file.unlink()
        except OSError:
            pass
    snapshots = snapshots[:keep_days]

    lines: List[str] = [
        "# Exultia Daily Multi-OS Validation Lab Archive",
        "",
        "Rolling daily snapshots (most recent 30 days) committed automatically by "
        "[`.github/workflows/update-lab-report.yml`](../.github/workflows/update-lab-report.yml). "
        "For the live report, see [`LAB_VALIDATION_REPORT.md`](../LAB_VALIDATION_REPORT.md).",
        "",
        "| Date (UTC) | Daily Lab Digest | Snapshot Summary |",
        "| :--- | :--- | :--- |",
    ]

    for snap in snapshots:
        day = snap.stem
        txt = snap.read_text(encoding="utf-8", errors="replace")
        ver_m = re.search(r"\*\*Multi-OS Lab-Verified Remediations \(FBOM-1\.0\)\*\*\s*\|\s*\*\*([0-9,]+)\*\*\s*verified\s*\(`\+([0-9,]+)`\s*24h", txt)
        adv_m = re.search(r"\*\*Disclosed Advisories Tracked \(UVI Catalog\)\*\*\s*\|\s*\*\*([0-9,]+)\*\*\s*total", txt)
        if ver_m and adv_m:
            summary_str = f"`{ver_m.group(1)}` lab-verified FBOMs (`+{ver_m.group(2)}` 24h) · `{adv_m.group(1)}` advisories tracked"
        else:
            summary_str = "Daily multi-OS validation lab snapshot"
        lines.append(f"| `{day}` | [`{snap.name}`]({snap.name}) | {summary_str} |")

    lines.append("")
    (archive_dir / "README.md").write_text("\n".join(lines), encoding="utf-8")


def read_existing_fingerprint(path: Path) -> str:
    if not path.is_file():
        return ""
    head = path.read_text(encoding="utf-8", errors="replace")[:512]
    m = FINGERPRINT_RE.search(head)
    return m.group(1) if m else ""


def main() -> int:
    parser = argparse.ArgumentParser(
        description="Generate Exultia's live Multi-OS Validation Lab Report Markdown."
    )
    parser.add_argument("--api-url", default=DEFAULT_API_URL, help="Public lab-report JSON URL.")
    parser.add_argument("--input-json", default="", help="Optional local JSON file instead of HTTP fetch.")
    parser.add_argument("--repo", default=DEFAULT_GH_REPO, help="GitHub owner/repo for CI badges and run links.")
    parser.add_argument("--out", default="LAB_VALIDATION_REPORT.md", help="Output Markdown path.")
    parser.add_argument("--archive-dir", default="lab-reports", help="Daily archive directory.")
    parser.add_argument("--evidence-dir", default="lab-reports/evidence", help="Tangible signed evidence bundle directory.")
    parser.add_argument("--write-daily", action="store_true", help="Also write lab-reports/YYYY-MM-DD.md & index.")
    parser.add_argument("--write-evidence", action="store_true", help="Also generate signed FBOM-1.0 JSON + Before/After diff artifacts.")
    parser.add_argument(
        "--only-if-changed",
        action="store_true",
        help="Skip rewriting files if the substantive content fingerprint matches the existing report.",
    )
    parser.add_argument(
        "--skip-github-api",
        action="store_true",
        help="Do not query GitHub REST API for recent verify-exultia.yml runs.",
    )
    parser.add_argument(
        "--fail-on-leak",
        action="store_true",
        help="Exit non-zero if any private IP, token, or internal host path appears in generated Markdown.",
    )
    parser.add_argument(
        "--write-commit-meta",
        default="",
        help="Optional path to write one-line JSON summary for CI commit message generation.",
    )
    args = parser.parse_args()

    if args.input_json:
        report = json.loads(Path(args.input_json).read_text(encoding="utf-8"))
    else:
        try:
            report = _http_get_json(args.api_url, timeout=30)
        except urllib.error.URLError as exc:
            print(f"ERROR: Failed to fetch {args.api_url}: {exc}", file=sys.stderr)
            return 2

    if not isinstance(report, dict) or report.get("schemaVersion") != "EXULTIA-LAB-REPORT-1.0":
        print("ERROR: Unexpected response schema from lab-report endpoint.", file=sys.stderr)
        return 3

    ci_runs = [] if args.skip_github_api else fetch_latest_ci_runs(args.repo, DEFAULT_CI_WORKFLOW)
    fingerprint = compute_content_fingerprint(report, ci_runs)

    out_path = Path(args.out)
    existing_fp = read_existing_fingerprint(out_path)
    changed = fingerprint != existing_fp

    summary = report.get("summary") or {}
    generated_day = str(report.get("generatedAt") or datetime.now(timezone.utc).isoformat())[:10]

    evidence_dir = Path(args.evidence_dir)
    evidence_missing = bool(args.write_evidence and not (evidence_dir / "EVIDENCE_MANIFEST.json").is_file())

    if args.only_if_changed and not changed and not evidence_missing and out_path.is_file():
        print(f"No substantive lab changes since last snapshot (fingerprint={fingerprint[:12]}). Skipping rewrite.")
        if args.write_commit_meta:
            existing_ev_cnt = 0
            if (evidence_dir / "EVIDENCE_MANIFEST.json").is_file():
                try:
                    existing_ev_cnt = int(json.loads((evidence_dir / "EVIDENCE_MANIFEST.json").read_text(encoding="utf-8")).get("artifactCount") or 0)
                except Exception:
                    existing_ev_cnt = 0
            Path(args.write_commit_meta).write_text(
                json.dumps(
                    {
                        "changed": False,
                        "date": generated_day,
                        "labVerifiedTotal": summary.get("labVerifiedTotal", 0),
                        "labVerifiedLast24h": summary.get("labVerifiedLast24h", 0),
                        "totalAdvisoriesTracked": summary.get("totalAdvisoriesTracked", 0),
                        "evidenceArtifactCount": existing_ev_cnt,
                    }
                ),
                encoding="utf-8",
            )
        return 0

    evidence_artifacts: List[Dict[str, Any]] = []
    if args.write_evidence:
        evidence_artifacts = generate_tangible_evidence_bundles(
            report,
            api_url=args.api_url,
            evidence_dir=evidence_dir,
            fail_on_leak=args.fail_on_leak,
        )
        print(f"Wrote {len(evidence_artifacts)} tangible signed proof bundles to {evidence_dir}.")

    live_md = render_report_markdown(
        report,
        ci_runs,
        repo=args.repo,
        fingerprint=fingerprint,
        is_daily_snapshot=False,
        evidence_artifacts=evidence_artifacts,
    )
    if args.fail_on_leak:
        leaks = check_for_leaks(live_md)
        if leaks:
            print(f"ERROR: Sanitization check failed! Potential leak(s): {leaks}", file=sys.stderr)
            return 4

    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(live_md, encoding="utf-8")
    print(f"Wrote {out_path} ({len(live_md):,} bytes, fingerprint={fingerprint[:12]}).")

    if args.write_daily:
        archive_dir = Path(args.archive_dir)
        archive_dir.mkdir(parents=True, exist_ok=True)
        daily_md = render_report_markdown(
            report,
            ci_runs,
            repo=args.repo,
            fingerprint=fingerprint,
            is_daily_snapshot=True,
            evidence_artifacts=evidence_artifacts,
        )
        if args.fail_on_leak:
            leaks = check_for_leaks(daily_md)
            if leaks:
                print(f"ERROR: Daily snapshot sanitization check failed! {leaks}", file=sys.stderr)
                return 4
        daily_path = archive_dir / f"{generated_day}.md"
        daily_path.write_text(daily_md, encoding="utf-8")
        update_archive_index(archive_dir)
        print(f"Wrote daily archive {daily_path} and refreshed {archive_dir / 'README.md'}.")

    if args.write_commit_meta:
        Path(args.write_commit_meta).write_text(
            json.dumps(
                {
                    "changed": True,
                    "date": generated_day,
                    "labVerifiedTotal": summary.get("labVerifiedTotal", 0),
                    "labVerifiedLast24h": summary.get("labVerifiedLast24h", 0),
                    "totalAdvisoriesTracked": summary.get("totalAdvisoriesTracked", 0),
                    "evidenceArtifactCount": len(evidence_artifacts),
                }
            ),
            encoding="utf-8",
        )

    return 0


if __name__ == "__main__":
    sys.exit(main())
