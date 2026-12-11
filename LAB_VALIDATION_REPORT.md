<!-- exultia-lab-fingerprint: 53aab305e4a4092648bba2b8d6e6d93524dfdc4baf7188c902390f0dd7b02cc2 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-11 14:21Z`  
- **Latest Lab Verification (UTC):** `2026-12-11 14:16Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **35,036** total (`+8,149` last 7d / `+18,529` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **19,233** verified (`+13,941` 24h / `+19,233` 7d / `+19,233` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **4,424** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **30 active sandboxes** (30 registered) (including **11** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 6 genuine Windows Server generations (2008 R2 SP1 through 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #43](https://github.com/exultia-tech/demo/actions/runs/48798878274) (`2026-12-11 14:06Z`) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

## 2. How to Read the 5-Step Lab Proof Gates

Every remediation tested by Exultia's continuous lab records a 5-stage exit-code gate string `GATE:<pre>:<apply>:<post>:<rollback>:<post_rollback>` per target OS:

| Gate Signature | Meaning in Plain English |
| :--- | :--- |
| `GATE:1:0:0:0:1` | **Reversible Runtime Guard Verified:** Target verified exposed before (`1`) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original state restored (`1`). |
| `GATE:2:0:0:0:2` | **Reversible Guard Verified (Non-Zero Pre-Probe Exit `2`):** Pre-fix probe returned exit code `2` (config/file absent before apply) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original absent state restored (`2`). |
| `GATE:0:0:0:0:0` (`UPGRADED: old -> new`) | **Native Package / Policy Verified:** Shell syntax validated (`sh -n`) and native distro package manager upgrade or compliance check completed cleanly (`0`); pinned vulnerable baselines record exact `BEFORE -> AFTER` package version diffs. |
| `N/A:PKG_ABSENT` | **Safe Non-Destructive Skip (`N/A`):** Target package/service is absent in that minimal OS image; remediation verified syntax-clean (`sh -n`) and recorded `N/A` (never `PASSED`) without installing unrelated software. |
| `GATE:1:2:1:0:1` | **Honest Fail-Closed Abstention:** Remediation exited `2` (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) with zero host mutation; advisory is **not** promoted to `LAB_AND_VENDOR_VERIFIED`. |

> **Baseline History Note (2026-12-09 / 2026-12-10):** All remediation proofs were wiped and rebuilt from scratch on `2026-12-09` under the strict multi-OS gate (eliminating legacy `NOT_APPLICABLE` passes, retired CentOS 7 / FreeBSD slots, and historical synthetic rows); on `2026-12-10`, 6 genuine Windows Server Hyper-V baselines (`2008 R2 SP1` through `2025`) were added to bring the active fleet to 30 sandboxes. Any counts prior to `2026-12-09` in `lab-reports/` reflect the pre-reset corpus.

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.

| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | 4 Vetted Distros | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-11 14:16Z` | [`CVE-2022-49385`](https://exultia.tech/cve/cve-2022-49385) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000501)) | 🟠 `HIGH` (8.2) | USN-9780-1: Linux kernel vulnerabilities<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (150218ms) |
| `2026-12-11 14:16Z` | [`CVE-2022-49555`](https://exultia.tech/cve/cve-2022-49555) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000502)) | 🟠 `HIGH` (8.2) | USN-9779-1: Linux kernel vulnerabilities<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (150218ms) |
| `2026-12-11 13:46Z` | [`CVE-2026-141380`](https://exultia.tech/cve/cve-2026-141380) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141380)) | 🟠 `HIGH` (7.8) | telnetd-ssl (netkit-telnet-ssl) unfixed zero-day / open Debian vulnerability<br>`EXPR-TELNETD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (483ms) |
| `2026-12-11 13:45Z` | [`UVI-2026-12-00001163`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001163) | 🟠 `HIGH` (8.2) **KEV** | Emerging Threats Compromised Host Digest (2026-12-11): 650 Host IPs<br>`EXPR-PERIMETER-IP-BLOCKLIST` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (1610ms) |
| `2026-12-11 13:45Z` | [`CVE-2026-146724`](https://exultia.tech/cve/cve-2026-146724) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91146724)) | 🟠 `HIGH` (7.8) | rsyslog (rsyslog) unfixed zero-day / open Debian vulnerability<br>`EXPR-RSYSLOG-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (488ms) |
| `2026-12-11 13:45Z` | [`CVE-2026-146723`](https://exultia.tech/cve/cve-2026-146723) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91146723)) | 🟠 `HIGH` (7.8) | rsyslog (rsyslog) unfixed zero-day / open Debian vulnerability<br>`EXPR-RSYSLOG-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (488ms) |
| `2026-12-11 13:41Z` | [`CVE-2026-149063`](https://exultia.tech/cve/cve-2026-149063) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91149063)) | 🟠 `HIGH` (7.8) | proftpd-core (proftpd-dfsg) unfixed zero-day / open Debian vulnerability<br>`EXPR-FTPD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (742ms) |
| `2026-12-11 13:22Z` | [`CVE-2026-105326`](https://exultia.tech/cve/cve-2026-105326) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91105326)) | 🟡 `MEDIUM` (6.1) | cups (cups) Debian security update<br>`EXPR-CUPS-DAEMON-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (28 N/A) | `GATE:1:0:0:0:1` (17023ms) |
| `2026-12-11 13:22Z` | [`CVE-2026-107655`](https://exultia.tech/cve/cve-2026-107655) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107655)) | 🟡 `MEDIUM` (6.1) | cups (cups) Debian security update<br>`EXPR-CUPS-DAEMON-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (28 N/A) | `GATE:1:0:0:0:1` (17023ms) |
| `2026-12-11 09:43Z` | [`CVE-2025-47907`](https://exultia.tech/cve/cve-2025-47907) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-11-00000174)) | 🟠 `HIGH` (7.8) | ALSA-2025:20909: Important: podman security update<br>`EXPR-CONTAINER-RUNTIME-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (46950ms) |
| `2026-12-11 09:41Z` | [`CVE-2024-6104`](https://exultia.tech/cve/cve-2024-6104) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-09-00000025)) | 🟠 `HIGH` (7.8) | ALSA-2024:6194: Important: podman security update<br>`EXPR-CONTAINER-RUNTIME-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (61535ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-11 14:16Z` | [`CVE-2022-49385`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000501) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:db6d111dd8c57ae3…` |
| `2026-12-11 14:16Z` | [`CVE-2022-49555`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000502) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:dccc3024e1b3939d…` |
| `2026-12-11 14:16Z` | [`CVE-2023-53285`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000512) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:1297ffe7e214fcb6…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100082`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008124) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:830a9abb4ba675d5…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100041`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008125) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:ac537c6bfe04e8e3…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100081`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008126) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:eab68d8c12073657…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100080`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008127) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:7770b87a2b3dc9be…` |
| `2026-12-11 14:16Z` | [`CVE-2026-138844`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008128) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:206c61c311b7a3ea…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100044`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008129) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:24fbc48e2f8926da…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100085`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008130) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:2738956bdc512c7a…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100061`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008131) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:48a98db83dbeb72f…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100067`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008132) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:cb32be2b0421076d…` |
| `2026-12-11 14:16Z` | [`CVE-2026-138832`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008133) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:b3d5e23ace1d1270…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100063`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008134) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:ef1d97cbfef55ae8…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100090`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008135) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:9b3a14974877d1d8…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100062`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008136) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:7cd4a2aa3c5400aa…` |
| `2026-12-11 14:16Z` | [`CVE-2026-138925`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008137) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:cbfc6b3822e608dd…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100068`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008138) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:2771cb41577310ad…` |
| `2026-12-11 14:16Z` | [`CVE-2026-138843`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008139) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6edebcd8a5066243…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100097`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008140) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:aa162d090bd940a2…` |
| `2026-12-11 14:16Z` | [`CVE-2026-138929`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008141) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:abd2090f0b4876e5…` |
| `2026-12-11 14:16Z` | [`CVE-2026-138846`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008142) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:56e4b56ba459e1b7…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100024`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008143) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:8a68fe1b40f0b410…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100040`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008144) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:2b7ca8a9b453f227…` |
| `2026-12-11 14:16Z` | [`CVE-2026-100025`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008145) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6eaae4e46a0a0fbe…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 19:25Z` | [`CVE-2015-1635`](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | 🟠 `HIGH` (8.8) | `ABSTAIN-WINDOWS-WUA-MANUAL` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-09 14:32Z` | [`CVE-2026-122732`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006061) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122637`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006029) | 🟡 `MEDIUM` (6.5) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122618`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006016) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122617`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006015) | 🟡 `MEDIUM` (6.3) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122613`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006011) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122599`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006008) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122562`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005988) | 🟢 `LOW` (3.5) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122553`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005984) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122195`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005911) | 🟠 `HIGH` (7.2) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-11` | 103 | **13,854** | 416 | `████████████████` |
| `2026-12-10` | 1,089 | **4,192** | 95 | `██████████████` |
| `2026-12-09` | 87 | **1,187** | 3,913 | `████████████` |
| `2026-12-08` | 1,489 | **0** | 0 | `·` |
| `2026-12-07` | 257 | **0** | 0 | `·` |
| `2026-12-06` | 4,739 | **0** | 0 | `·` |
| `2026-12-05` | 51 | **0** | 0 | `·` |
| `2026-12-04` | 334 | **0** | 0 | `·` |
| `2026-12-03` | 534 | **0** | 0 | `·` |
| `2026-12-02` | 407 | **0** | 0 | `·` |
| `2026-12-01` | 438 | **0** | 0 | `·` |
| `2026-11-30` | 308 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,592** | `2026-12-11 14:16Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,206** | `2026-12-11 05:20Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,131** | `2026-12-10 20:15Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **874** | `2026-12-11 09:38Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **309** | `2026-12-11 05:30Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-11 09:32Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **212** | `2026-12-11 09:25Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-11 09:02Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-11 06:27Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **115** | `2026-12-11 11:36Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **115** | `2026-12-09 23:21Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **101** | `2026-12-11 09:38Z` |
| `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `gstreamer1-0-plugins-bad` | **92** | `2026-12-09 21:04Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **85** | `2026-12-11 09:24Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **81** | `2026-12-11 12:41Z` |

---

## 6. Multi-OS Validation Lab Matrix

Pending Vantage FBOMs are tested across isolated Linux distribution sandboxes, pinned unpatched point-release baselines (ephemeral `--rm` containers for package upgrades), a full-kernel Ubuntu 22.04.0 GA VM, and 6 genuine Microsoft Windows Server Hyper-V VMs (2008 R2 SP1, 2012 R2, 2016, 2019, 2022, and 2025 — IIS + ASP.NET + WUA COM) with deterministic snapshot reversion (plus the 4 vetted Linux distributions verified independently via GitHub Actions 9-Gate CI):

| Target ID | Operating System / Distribution | Package Manager | Lab Tier |
| :--- | :--- | :--- | :--- |
| `vm-ubuntu` | Ubuntu 24.04.5 LTS (Noble Numbat) | `apt` | Vetted Linux (Continuous Lab + 9-Gate CI) |
| `vm-ubuntu-2204` | Ubuntu 22.04 LTS (Jammy Jellyfish) | `apt` | Extended Linux Matrix (Continuous Lab) |
| `vm-ubuntu-2004` | Ubuntu 20.04 LTS (Focal Fossa) | `apt` | Extended Linux Matrix (Continuous Lab) |
| `vm-ubuntu-1804` | Ubuntu 18.04 LTS (Bionic Beaver) | `apt` | Extended Linux Matrix (Continuous Lab) |
| `vm-debian` | Debian GNU/Linux 12 (Bookworm) | `apt` | Vetted Linux (Continuous Lab + 9-Gate CI) |
| `vm-debian-11` | Debian GNU/Linux 11 (Bullseye) | `apt` | Extended Linux Matrix (Continuous Lab) |
| `vm-debian-10` | Debian GNU/Linux 10 (Buster) | `apt` | Extended Linux Matrix (Continuous Lab) |
| `vm-debian-9` | Debian GNU/Linux 9 (Stretch) | `apt` | Extended Linux Matrix (Continuous Lab) |
| `vm-rocky` | Rocky Linux 9.4 / RHEL 9 (Blue Onyx) | `dnf` | Vetted Linux (Continuous Lab + 9-Gate CI) |
| `vm-rocky-8` | Rocky Linux 8 / RHEL 8 (Green Obsidian) | `dnf` | Extended Linux Matrix (Continuous Lab) |
| `vm-suse` | SUSE Linux Enterprise / openSUSE Leap 15.6 | `zypper` | Extended Linux Matrix (Continuous Lab) |
| `vm-suse-155` | openSUSE Leap 15.5 | `zypper` | Extended Linux Matrix (Continuous Lab) |
| `vm-suse-154` | openSUSE Leap 15.4 | `zypper` | Extended Linux Matrix (Continuous Lab) |
| `vm-suse-153` | openSUSE Leap 15.3 | `zypper` | Extended Linux Matrix (Continuous Lab) |
| `vm-arch` | Arch Linux Rolling | `pacman` | Extended Linux Matrix (Continuous Lab) |
| `vm-alpine` | Alpine Linux v3.20 / Wolfi | `apk` | Vetted Linux (Continuous Lab + 9-Gate CI) |
| `vm-alpine-319` | Alpine Linux v3.19 | `apk` | Extended Linux Matrix (Continuous Lab) |
| `vm-alpine-318` | Alpine Linux v3.18 | `apk` | Extended Linux Matrix (Continuous Lab) |
| `vm-alpine-317` | Alpine Linux v3.17 | `apk` | Extended Linux Matrix (Continuous Lab) |
| `vm-debian-12-pinned` | Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `vm-ubuntu-2204-pinned` | Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `vm-almalinux-90-pinned` | AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline) | `dnf` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `vm-alpine-321-pinned` | Alpine Linux 3.21.0 (Pinned Vulnerable Baseline) | `apk` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `vm-hyperv-ubuntu-2204-ga` | Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `exultia-ws2025` | Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2022` | Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baselin… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2019` | Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baselin… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2016` | Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baselin… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2012r2` | Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Basel… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2008r2` | Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET B… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-141380</code> (<code>EXPR-TELNETD-ZERO-DAY-ISOLATION</code>, verified <code>2026-12-11 13:46Z</code>)</summary>

- **Advisory:** `CVE-2026-141380` — telnetd-ssl (netkit-telnet-ssl) unfixed zero-day / open Debian vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91141380](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141380) | **SHA-256:** `sha256:0498672e1877dc11c28090743…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-141380`](https://exultia.tech/cve/cve-2026-141380)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `6 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (telnetd) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (telnetd) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (telnetd) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (telnetd) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (telnetd) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (telnetd) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |   1159ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 1159ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    551ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 551ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    523ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 523ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    600ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 600ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    387ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 387ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    483ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 483ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    473ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 473ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    658ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 658ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    507ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 507ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    606ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 606ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    703ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 703ms
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2022-49385</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-11 14:16Z</code>)</summary>

- **Advisory:** `CVE-2022-49385` — USN-9780-1: Linux kernel vulnerabilities (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000501](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000501) | **SHA-256:** `sha256:db6d111dd8c57ae334852d1a7…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2022-49385`](https://exultia.tech/cve/cve-2022-49385)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `29 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     | 150218ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: linux-image-generic 5.15.0.25.27 -> 5.15.0.208.180, linux-libc-dev 5.15.0-25.25 -> 5.15.0-208.218 | sh -n OK; package check/upgrade verified in 1502...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |    814ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |    908ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |    855ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    716ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    550ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    773ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1433ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   2149ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   1165ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    983ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2022-49385</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-11 14:16Z</code>)</summary>

- **Advisory:** `CVE-2022-49385` — USN-9780-1: Linux kernel vulnerabilities (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000501](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000501) | **SHA-256:** `sha256:db6d111dd8c57ae334852d1a7…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2022-49385`](https://exultia.tech/cve/cve-2022-49385)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `29 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     | 150218ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: linux-image-generic 5.15.0.25.27 -> 5.15.0.208.180, linux-libc-dev 5.15.0-25.25 -> 5.15.0-208.218 | sh -n OK; package check/upgrade verified in 1502...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |    814ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |    908ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |    855ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    716ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    550ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    773ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1433ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   2149ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   1165ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    983ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2015-1635</code> (<code>ABSTAIN-WINDOWS-WUA-MANUAL</code>, verified <code>2026-12-10 19:25Z</code>)</summary>

- **Advisory:** `CVE-2015-1635` — Microsoft HTTP.sys Remote Code Execution Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2022-02-00000015](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | **SHA-256:** `sha256:4b2ef21e4928ae2053e676182…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2015-1635`](https://exultia.tech/cve/cve-2015-1635)
- **Sandbox Verdict:** `0 PASSED` · `6 FAILED` · `24 N/A`

```text
[FAILED] exultia-ws2025            | ABSTAINED          |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2022            | ABSTAINED          |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2019            | ABSTAINED          |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2016            | ABSTAINED          |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2012r2          | ABSTAINED          |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2008r2          | ABSTAINED          |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A                |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-debian-12-pinned       | N/A                |      0ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on debian.
[N/A   ] vm-ubuntu-2204-pinned     | N/A                |      0ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-almalinux-90-pinned    | N/A                |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine-321-pinned      | N/A                |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on alpine.
[N/A   ] vm-ubuntu                 | N/A                |      0ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-debian                 | N/A                |      0ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — Fix (windows) is NOT_APPLICABLE on debian.
[N/A   ] vm-rocky                  | N/A                |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — Fix (windows) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine                 | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — Fix (windows) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse                   | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (windows) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch                   | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (windows) is NOT_APPLICABLE on arch.
```

</details>

---

## 8. Independently Spot-Check Any Entry (Zero Trust Required)

Don't take a committed Markdown file at face value — every number above can be checked directly against live `https://exultia.tech` APIs or reproduced on your own Linux machine in under 60 seconds:

```bash
# 1. Fetch this exact live lab validation dataset directly from exultia.tech
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'

# 2. Inspect any individual Fix Bill of Materials (FBOM-1.0) proof record
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000501' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
