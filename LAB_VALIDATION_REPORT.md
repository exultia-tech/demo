<!-- exultia-lab-fingerprint: a97a6aa35b54a99ce77e570e34a13dc8393afe7d77afce837e87bdd3315ee4b8 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-12 21:21Z`  
- **Latest Lab Verification (UTC):** `2026-12-12 17:56Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **35,320** total (`+8,172` last 7d / `+18,413` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (23,659 OS-scoped FBOMs; 11,661 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,987** verified across **159** distinct live-tested rule families (`+48` 24h / `+18,987` 7d / `+18,987` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **4,672** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **30 registered sandboxes** (24 always-on Linux + 6 ephemeral Windows Server Hyper-V baselines) (including **11** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 6 genuine Windows Server generations (2008 R2 SP1 through 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #44](https://github.com/exultia-tech/demo/actions/runs/48829446178) (`2026-12-11 16:50Z`) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

## 2. How to Read the 5-Step Lab Proof Gates

Every remediation tested by Exultia's continuous lab records a 5-stage exit-code gate string `GATE:<pre>:<apply>:<post>:<rollback>:<post_rollback>` per target OS:

| Gate Signature | Meaning in Plain English |
| :--- | :--- |
| `GATE:1:0:0:0:1` | **Reversible Runtime Guard Verified:** Target verified exposed before (`1`) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original state restored (`1`). |
| `GATE:2:0:0:0:2` | **Reversible Guard Verified (Non-Zero Pre-Probe Exit `2`):** Pre-fix probe returned exit code `2` (config/file absent before apply) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original absent state restored (`2`). |
| `GATE:0:0:0:0:0` (`UPGRADED: old -> new`) | **Native Package / Policy Verified:** Shell syntax validated (`sh -n`) and native distro package manager upgrade completed cleanly (`0`) with exact `BEFORE -> AFTER` package version diffs recorded on pinned vulnerable baselines. |
| `WUA_SYNTAX_AND_COM_VERIFIED` | **Windows Server MSRC KB Validation:** PowerShell AST syntax parsed cleanly, `Get-HotFix` queried, and `Microsoft.Update.Session` WUA COM search executed on Windows Server (stages KB for maintenance-window install without forcing an unscheduled reboot). |
| `N/A:PKG_ABSENT` | **Safe Non-Destructive Skip (`N/A`):** Target package/service is absent in that minimal OS image; remediation verified syntax-clean (`sh -n`) and recorded `N/A` (never `PASSED`) without installing unrelated software. |
| `GATE:1:2:1:0:1` | **Honest Fail-Closed Abstention:** Remediation exited `2` (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) with zero host mutation; advisory is **not** promoted to `LAB_AND_VENDOR_VERIFIED`. |

> **Signature-Group Attribution (`LIVE_SANDBOX_RULE_FAMILY_SIGNATURE`):** To avoid redundantly burning thousands of sandbox hours running byte-identical commands (e.g., multiple kernel CVEs fixed by the same distro `linux-image-generic` upgrade command), the validation orchestrator deduplicates pending FBOMs by normalized executable command signature, executes each unique signature live across the multi-OS fleet, and attributes the resulting sandbox proof (including `signatureGroupSize` and `representativeTargetId` inside each FBOM's `verificationScope`) to all advisories sharing that exact command payload.

> **Baseline History Note (2026-12-09 / 2026-12-10):** All remediation proofs were wiped and rebuilt from scratch on `2026-12-09` under the strict multi-OS gate (eliminating legacy `NOT_APPLICABLE` passes, retired CentOS 7 / FreeBSD slots, and historical synthetic rows); on `2026-12-10`, 6 genuine Windows Server Hyper-V baselines (`2008 R2 SP1` through `2025`) were added to bring the active fleet to 30 sandboxes. Any counts prior to `2026-12-09` in `lab-reports/` reflect the pre-reset corpus.

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.  
_Vetted Linux: `Ubu` (Ubuntu 24.04), `Deb` (Debian 12), `Rky` (Rocky 9), `Alp` (Alpine) · Windows Server Lab VMs: `WS25` (2025), `WS22` (2022), `WS19` (2019), `WS16` (2016), `WS12R2` (2012 R2), `WS08R2` (2008 R2)._

| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | Vetted Linux & Windows VMs | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 19:51Z` | [`CVE-2024-38063`](https://exultia.tech/cve/cve-2024-38063) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution<br>`EXPR-WINDOWS-TCPIP-IPV6-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅ WS12R2:✅ WS08R2:✅`<br>`Linux: 4 N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (13828ms) |
| `2026-12-10 19:51Z` | [`CVE-2026-145290`](https://exultia.tech/cve/cve-2026-145290) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007122)) | 🟡 `MEDIUM` (4.7) | Windows SMB Information Disclosure Vulnerability<br>`EXPR-WINDOWS-SMB-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅ WS12R2:✅ WS08R2:✅`<br>`Linux: 4 N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (8822ms) |
| `2026-12-10 19:37Z` | [`CVE-2026-49160`](https://exultia.tech/cve/cve-2026-49160) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94002627)) | 🟠 `HIGH` (7.5) | Microsoft HTTP.sys Denial of Service Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅ WS12R2:✅ WS08R2:✅`<br>`Linux: 4 N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (7031ms) |
| `2026-12-10 19:37Z` | [`CVE-2026-145705`](https://exultia.tech/cve/cve-2026-145705) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007177)) | 🟠 `HIGH` (7.5) | Microsoft HTTP.sys Information Disclosure Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅ WS12R2:✅ WS08R2:✅`<br>`Linux: 4 N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (7031ms) |
| `2026-12-12 17:56Z` | [`CVE-2026-143757`](https://exultia.tech/cve/cve-2026-143757) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008765)) | 🟠 `HIGH` (7.5) | CVE-2026-143757: In the Linux kernel, the Vulnerability<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (84709ms) |
| `2026-12-12 17:16Z` | [`CVE-2026-150649`](https://exultia.tech/cve/cve-2026-150649) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000334)) | 🔴 `CRITICAL` (9.4) | CVE-2026-150649 - Letta through 0.16.8 Default PostgreSQL Superuser Credentia…<br>`EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (26294ms) |
| `2026-12-12 15:56Z` | [`CVE-2026-143718`](https://exultia.tech/cve/cve-2026-143718) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008758)) | 🟠 `HIGH` (7.0) | CVE-2026-143718: In the Linux kernel, the Vulnerability<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (91763ms) |
| `2026-12-12 15:46Z` | [`CVE-2026-150646`](https://exultia.tech/cve/cve-2026-150646) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001031)) | 🟠 `HIGH` (8.2) | CVE-2026-150646 - FFmpeg through 9.1 Heap Out-of-Bounds Read via libswscale B…<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **3/3** PASS (27 N/A) | `GATE:0:0:0:0:0` (11310ms) |
| `2026-12-12 10:35Z` | [`CVE-2026-137154`](https://exultia.tech/cve/cve-2026-137154) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91137154)) | 🟡 `MEDIUM` (6.1) | unbound (unbound) Debian security update<br>`EXPR-UNBOUND-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (29500ms) |
| `2026-12-12 10:35Z` | [`CVE-2026-134918`](https://exultia.tech/cve/cve-2026-134918) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91134918)) | 🟡 `MEDIUM` (6.1) | unbound (unbound) Debian security update<br>`EXPR-UNBOUND-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (29500ms) |
| `2026-12-12 04:27Z` | [`CVE-2026-150513`](https://exultia.tech/cve/cve-2026-150513) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001037)) | 🟠 `HIGH` (8.2) | CVE-2026-150513 - Luzifer nginx-sso before 0.27.8 Incorrect Authorization via…<br>`EXPR-NGINX-HTTP-HARDENING` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **4/4** PASS (26 N/A) | `GATE:2:0:0:0:2` (46130ms) |
| `2026-12-11 20:26Z` | [`CVE-2026-136495`](https://exultia.tech/cve/cve-2026-136495) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000632)) | 🟠 `HIGH` (8.2) | CVE-2026-136495 - PostgreSQL Anonymizer: masked roles can reach RESTRICTED fu…<br>`EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (385837ms) |
| `2026-12-11 18:36Z` | [`CVE-2026-138296`](https://exultia.tech/cve/cve-2026-138296) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91138296)) | 🟡 `MEDIUM` (6.1) | p7zip (p7zip) Debian security update<br>`EXPR-P7ZIP-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (31723ms) |
| `2026-12-11 18:23Z` | [`CVE-2026-150135`](https://exultia.tech/cve/cve-2026-150135) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000324)) | 🔴 `CRITICAL` (9.4) | CVE-2026-150135 - Sudo 1.9.8 through 1.9.17p2 NULL Pointer Dereference in sud…<br>`EXPR-SUDO-POLKIT-BOUNDARY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 6 N/A` | **23/23** PASS (7 N/A) | `GATE:1:0:0:0:1` (12165ms) |
| `2026-12-11 18:18Z` | [`CVE-2026-150003`](https://exultia.tech/cve/cve-2026-150003) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001059)) | 🟠 `HIGH` (8.2) | CVE-2026-150003 - FFmpeg 8.0 through 9.1 NULL Pointer Dereference via libswsc…<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **3/3** PASS (27 N/A) | `GATE:0:0:0:0:0` (466605ms) |
| `2026-12-11 17:57Z` | [`CVE-2026-107565`](https://exultia.tech/cve/cve-2026-107565) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008410)) | 🟡 `MEDIUM` (6.1) | ALSA-2026:111464: Moderate: luksmeta security update<br>`EXPR-LUKSMETA-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (91537ms) |
| `2026-12-11 17:57Z` | [`CVE-2026-111555`](https://exultia.tech/cve/cve-2026-111555) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008411)) | 🟡 `MEDIUM` (6.1) | ALSA-2026:111464: Moderate: luksmeta security update<br>`EXPR-LUKSMETA-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (91537ms) |
| `2026-12-11 16:23Z` | [`CVE-2026-11850`](https://exultia.tech/cve/cve-2026-11850) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-07-00000062)) | 🟡 `MEDIUM` (6.1) | USN-8585-1: Kerberos vulnerabilities<br>`EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **11/11** PASS (19 N/A) | `GATE:0:0:0:0:0` (13006ms) |
| `2026-12-11 16:23Z` | [`CVE-2026-112316`](https://exultia.tech/cve/cve-2026-112316) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035264)) | 🟡 `MEDIUM` (6.1) | USN-9202-1: Kerberos vulnerabilities<br>`EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **11/11** PASS (19 N/A) | `GATE:0:0:0:0:0` (13006ms) |
| `2026-12-11 16:21Z` | [`CVE-2025-1376`](https://exultia.tech/cve/cve-2025-1376) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035267)) | 🟡 `MEDIUM` (6.1) | USN-9200-1: elfutils vulnerabilities<br>`EXPR-DEBUGINFOD-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 6 N/A` | **6/6** PASS (24 N/A) | `GATE:0:0:0:0:0` (8076ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-12 17:56Z` | [`CVE-2026-143757`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008765) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6850438ab723008d…` |
| `2026-12-12 17:16Z` | [`CVE-2026-150649`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000334) | `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | `4/4` | `sha256:aa1c931562baa60c…` |
| `2026-12-12 15:56Z` | [`CVE-2026-143718`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008758) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:b5b674ee8dd33d40…` |
| `2026-12-12 15:56Z` | [`CVE-2026-143724`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008759) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:5b1f00783ad8b22e…` |
| `2026-12-12 15:56Z` | [`CVE-2026-143725`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008760) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:fe92fd259d36aeca…` |
| `2026-12-12 15:56Z` | [`CVE-2026-143726`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008761) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:01d642dbbb74e56a…` |
| `2026-12-12 15:56Z` | [`CVE-2026-143727`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008762) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:d06066eaecad4744…` |
| `2026-12-12 15:56Z` | [`CVE-2026-143741`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008763) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:e14195c06d9a009c…` |
| `2026-12-12 15:56Z` | [`CVE-2026-143744`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008764) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:0a0c16039f4ced1a…` |
| `2026-12-12 15:46Z` | [`CVE-2026-150646`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001031) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `3/3` | `sha256:3289a213c0af1b07…` |
| `2026-12-12 11:58Z` | [`CVE-2026-139735`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008719) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:f582413c868c989b…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143140`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008720) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:55aa451d944bddcc…` |
| `2026-12-12 11:58Z` | [`CVE-2026-64125`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008721) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:e36e968f039a8e9e…` |
| `2026-12-12 11:58Z` | [`CVE-2026-74578`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008722) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:c61a6ea5ba17c5b3…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143517`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008723) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:bb084e3fcc636250…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143527`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008724) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:7c2e7669067ebeb0…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143528`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008725) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:4c76d9b9af5c1b85…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143534`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008726) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:93b2db410c648beb…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143540`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008727) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:7ed22658f8a4fb82…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143546`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008728) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:4f47e93728b3b12c…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143552`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008729) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6ce871d0d2a08831…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143554`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008730) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:0c1fe39ce2c000d4…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143556`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008731) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:4859d4afc42a43e9…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143557`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008732) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:2d5a28f17bff483b…` |
| `2026-12-12 11:58Z` | [`CVE-2026-143558`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008733) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:46086abbf7c9cb60…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 19:25Z` | [`CVE-2015-1635`](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | 🟠 `HIGH` (8.8) | `ABSTAIN-WINDOWS-WUA-MANUAL` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-09 23:25Z` | [`CVE-2025-6965`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000079) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:24Z` | [`CVE-2026-11822`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000165) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:24Z` | [`CVE-2026-11824`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000166) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:24Z` | [`CVE-2026-27135`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000571) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:23Z` | [`CVE-2025-61984`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000292) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:23Z` | [`CVE-2025-61985`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000293) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:23Z` | [`CVE-2026-3497`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000672) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:22Z` | [`CVE-2026-40355`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000675) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:21Z` | [`CVE-2026-41989`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000676) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-12` | 82 | **48** | 24 | `███████` |
| `2026-12-11` | 59 | **13,888** | 432 | `████████████████` |
| `2026-12-10` | 1,087 | **4,189** | 95 | `██████████████` |
| `2026-12-09` | 87 | **862** | 4,121 | `███████████` |
| `2026-12-08` | 1,486 | **0** | 0 | `·` |
| `2026-12-07` | 309 | **0** | 0 | `·` |
| `2026-12-06` | 4,848 | **0** | 0 | `·` |
| `2026-12-05` | 214 | **0** | 0 | `·` |
| `2026-12-04` | 331 | **0** | 0 | `·` |
| `2026-12-03` | 531 | **0** | 0 | `·` |
| `2026-12-02` | 404 | **0** | 0 | `·` |
| `2026-12-01` | 429 | **0** | 0 | `·` |
| `2026-11-30` | 305 | **0** | 0 | `·` |
| `2026-11-29` | 3 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,630** | `2026-12-12 17:56Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,206** | `2026-12-11 05:20Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,131** | `2026-12-10 20:15Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **874** | `2026-12-11 09:38Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **309** | `2026-12-11 05:30Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-11 09:32Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **214** | `2026-12-12 15:46Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-11 09:02Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **120** | `2026-12-12 17:16Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-11 06:27Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **114** | `2026-12-09 21:23Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **101** | `2026-12-11 09:38Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **85** | `2026-12-11 09:24Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **81** | `2026-12-11 12:41Z` |
| `EXPR-CURL-PROTOCOL-GUARD` | `curl` | **71** | `2026-12-09 21:28Z` |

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
| `exultia-ws2022` | Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2019` | Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2016` | Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2012r2` | Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2008r2` | Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-150135</code> (<code>EXPR-SUDO-POLKIT-BOUNDARY</code>, verified <code>2026-12-11 18:23Z</code>)</summary>

- **Advisory:** `CVE-2026-150135` — CVE-2026-150135 - Sudo 1.9.8 through 1.9.17p2 NULL Pointer Dereference in sudo_logsrvd via AlertMessage (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000324](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000324) | **SHA-256:** `sha256:c87a1a07f6ca23ddc134b8b22…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-150135`](https://exultia.tech/cve/cve-2026-150135)
- **Sandbox Verdict:** `23 PASSED` · `0 FAILED` · `7 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     | 134768ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: libpam-modules 1.4.0-11ubuntu2 -> 1.4.0-11ubuntu2.8, sudo 1.9.9-1ubuntu2 -> 1.9.9-1ubuntu2.7 | 5-step gate GATE:1:0:0:0:1 passed in 134768ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     | 284351ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libpam-modules 1.5.2-6 -> 1.5.2-6+deb12u3, sudo 1.9.13p3-1 -> 1.9.13p3-1+deb12u4 | 5-step gate GATE:1:0:0:0:1 passed in 284351ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     | 189862ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: libpam-modules 1.4.0-11ubuntu2.1 -> 1.4.0-11ubuntu2.8, sudo 1.9.9-1ubuntu2 -> 1.9.9-1ubuntu2.7 | 5-step gate GATE:1:0:0:0:1 passed in 189862ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     | 138194ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: pam 1.5.1-9.el9_0.1 -> 1.5.1-29.el9, sudo 1.9.5p2-7.el9 -> 1.9.17p2-4.el9_9.3 | 5-step gate GATE:1:0:0:0:1 passed in 138194ms
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    171ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |  12165ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 12165ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |   7293ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 7293ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |   2615ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 2615ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |   4418ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 4418ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     | 114059ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 114059ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |   5162ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 5162ms
```

</details>

<details>
<summary><strong>Windows Server 2008 R2 -> 2025 Deterministic Runtime Mitigation (6/6 Fleet)</strong> — <code>CVE-2024-38063</code> (<code>EXPR-WINDOWS-TCPIP-IPV6-MITIGATION</code>, verified <code>2026-12-10 19:51Z</code>)</summary>

- **Advisory:** `CVE-2024-38063` — Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2024-08-00000001](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001) | **SHA-256:** `sha256:9809d5860f61186fdcd74905d…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-38063`](https://exultia.tech/cve/cve-2024-38063)
- **Sandbox Verdict:** `6 PASSED` · `0 FAILED` · `24 N/A`

```text
[PASSED] exultia-ws2025            | GATE:1:0:0:0:1     |  13828ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 13828ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2022            | GATE:1:0:0:0:1     |  15029ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 15029ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2019            | GATE:1:0:0:0:1     |  11334ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 11334ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2016            | GATE:1:0:0:0:1     |  10369ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 10369ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2012r2          | GATE:1:0:0:0:1     |  13573ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 13573ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2008r2          | GATE:1:0:0:0:1     |  14657ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 14657ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb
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

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-150649</code> (<code>EXPR-POSTGRESQL-PACKAGE-UPGRADE</code>, verified <code>2026-12-12 17:16Z</code>)</summary>

- **Advisory:** `CVE-2026-150649` — CVE-2026-150649 - Letta through 0.16.8 Default PostgreSQL Superuser Credentials Exposed via compose.yaml (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000334](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000334) | **SHA-256:** `sha256:aa1c931562baa60c3c498f260…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-150649`](https://exultia.tech/cve/cve-2026-150649)
- **Sandbox Verdict:** `4 PASSED` · `0 FAILED` · `26 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (postgresql) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (postgresql) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (postgresql) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (postgresql) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (postgresql) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (postgresql) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  48926ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: libpq5 14.2-1ubuntu1 -> 14.25-0ubuntu0.22.04.2, postgresql-14 14.2-1ubuntu1 -> 14.25-0ubuntu0.22.04.2 | sh -n OK; package check/upgrade verified in...
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |  26294ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libpq5 15.3-0+deb12u1 -> 15.20-0+deb12u1, postgresql 15+248 -> 15+248+deb12u2, postgresql-15 15.3-0+deb12u1 -> 15.20-0+deb12u1 | sh -n OK; package check/upgrade v...
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  26002ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: libpq5 14.2-1ubuntu1 -> 14.25-0ubuntu0.22.04.2, postgresql-14 14.2-1ubuntu1 -> 14.25-0ubuntu0.22.04.2 | sh -n OK; package check/upgrade verified in 26002ms (GATE:0:...
[PASSED] vm-almalinux-90-pinned    | GATE:0:0:0:0:0     |  19245ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: postgresql 13.7-1.el9_0 -> 13.23-11.el9_9, postgresql-server 13.7-1.el9_0 -> 13.23-11.el9_9 | sh -n OK; package check/upgrade verified in 19245ms (GATE:0:0:0:0:0); AlmaLi...
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    364ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    461ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    522ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    661ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1696ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    461ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    589ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-143757</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-12 17:56Z</code>)</summary>

- **Advisory:** `CVE-2026-143757` — CVE-2026-143757: In the Linux kernel, the Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94008765](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008765) | **SHA-256:** `sha256:6850438ab723008d8a80abdaa…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-143757`](https://exultia.tech/cve/cve-2026-143757)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `29 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  84709ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: linux-image-generic 5.15.0.25.27 -> 5.15.0.208.180, linux-libc-dev 5.15.0-25.25 -> 5.15.0-208.218 | sh -n OK; package check/upgrade verified in 8470...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |   1050ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |    981ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |   1100ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    640ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    809ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    660ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1075ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   2069ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   1114ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |   1022ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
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
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
