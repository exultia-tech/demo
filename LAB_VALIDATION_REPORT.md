<!-- exultia-lab-fingerprint: c037b2e7d04790e548a6102374e2e47f284c11f799fc9cc5abb2995f369b9aac -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-20 09:54Z`  
- **Latest Lab Verification (UTC):** `2026-12-20 09:10Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **38,070** total (`+1,076` last 7d / `+14,887` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (24,216 OS-scoped FBOMs; 13,854 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **21,764** verified across **1,693** distinct live-tested executable command signatures (681 rule families) (`+6` 24h / `+21,764` 7d / `+21,764` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **2,452** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **28 registered sandboxes** (24 always-on Linux + 4 supported Windows Server Hyper-V baselines) (including **9** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 4 supported Windows Server generations (2016, 2019, 2022 & 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #58](https://github.com/exultia-tech/demo/actions/runs/50183514514) (`2026-12-17 23:29Z`) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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

> **Baseline History Note (2026-12-09 / 2026-12-14):** All remediation proofs were wiped and rebuilt from scratch on `2026-12-09` under the strict multi-OS gate (eliminating legacy `NOT_APPLICABLE` passes, retired CentOS 7 / FreeBSD slots, and historical synthetic rows); EOL Windows Server 2008 R2 / 2012 R2 baselines were retired on `2026-12-14`, focusing the continuous fleet on 28 active sandboxes (24 Linux + 4 supported Windows Server generations: 2016, 2019, 2022, and 2025). Any counts prior to `2026-12-09` in `lab-reports/` reflect the pre-reset corpus.

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.  
_Vetted Linux: `Ubu` (Ubuntu 24.04), `Deb` (Debian 12), `Rky` (Rocky 9), `Alp` (Alpine) · Windows Server Lab VMs: `WS25` (2025), `WS22` (2022), `WS19` (2019), `WS16` (2016)._

| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | Vetted Linux & Windows VMs | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-13 21:10Z` | [`CVE-2024-38063`](https://exultia.tech/cve/cve-2024-38063) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution<br>`EXPR-WINDOWS-TCPIP-IPV6-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (16356ms) |
| `2026-12-13 20:43Z` | [`CVE-2026-49160`](https://exultia.tech/cve/cve-2026-49160) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94002627)) | 🟠 `HIGH` (7.5) | Microsoft HTTP.sys Denial of Service Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (5201ms) |
| `2026-12-13 20:34Z` | [`CVE-2017-0144`](https://exultia.tech/cve/cve-2017-0144) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2017-03-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | Microsoft Windows SMBv1 Server Remote Code Execution (EternalBlue / WannaCry)<br>`EXPR-WINDOWS-SMB-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (5218ms) |
| `2026-12-13 20:34Z` | [`CVE-2017-0147`](https://exultia.tech/cve/cve-2017-0147) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-05-00000010)) | 🔴 `CRITICAL` (9.8) **KEV** | Microsoft Windows SMBv1 Information Disclosure Vulnerability<br>`EXPR-WINDOWS-SMB-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (5218ms) |
| `2026-12-20 09:10Z` | [`CVE-2026-155025`](https://exultia.tech/cve/cve-2026-155025) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91155025)) | 🟠 `HIGH` (7.8) | sudo (sudo) unfixed zero-day / open Debian vulnerability<br>`EXPR-SUDO-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (406ms) |
| `2026-12-20 05:21Z` | [`CVE-2026-111483`](https://exultia.tech/cve/cve-2026-111483) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001175)) | 🟠 `HIGH` (8.2) | CVE-2026-111483 - GnuTLS accepts non-successful OCSP staples<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅`<br>`Win: 4 N/A` | **21/21** PASS (7 N/A) | `GATE:0:0:0:0:0` (12857ms) |
| `2026-12-19 16:21Z` | [`CVE-2026-101932`](https://exultia.tech/cve/cve-2026-101932) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91101932)) | 🟡 `MEDIUM` (6.1) | libreoffice (libreoffice) Debian security update<br>`EXPR-LIBREOFFICE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (102922ms) |
| `2026-12-19 16:21Z` | [`CVE-2026-101931`](https://exultia.tech/cve/cve-2026-101931) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91101931)) | 🟡 `MEDIUM` (6.1) | libreoffice (libreoffice) Debian security update<br>`EXPR-LIBREOFFICE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (102922ms) |
| `2026-12-19 15:10Z` | [`CVE-2026-141142`](https://exultia.tech/cve/cve-2026-141142) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141142)) | 🟡 `MEDIUM` (6.1) | rkhunter (rkhunter) Debian security update<br>`EXPR-RKHUNTER-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (23190ms) |
| `2026-12-19 14:15Z` | [`CVE-2026-155918`](https://exultia.tech/cve/cve-2026-155918) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91155918)) | 🟠 `HIGH` (7.8) | sudo (sudo) unfixed zero-day / open Debian vulnerability<br>`EXPR-SUDO-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (342ms) |
| `2026-12-19 05:22Z` | [`CVE-2026-143945`](https://exultia.tech/cve/cve-2026-143945) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010975)) | 🔴 `CRITICAL` (9.8) | Node.js: V8's JSON parser has a use-after-free<br>`EXPR-NODEJS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (10080ms) |
| `2026-12-19 05:22Z` | [`CVE-2026-3381`](https://exultia.tech/cve/cve-2026-3381) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91003381)) | 🟡 `MEDIUM` (6.1) | libcompress-raw-zlib-perl (libcompress-raw-zlib-perl) Debian security update<br>`EXPR-LIBCOMPRESS-RAW-ZLIB-PERL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (12365ms) |
| `2026-12-19 05:21Z` | [`CVE-2026-98432`](https://exultia.tech/cve/cve-2026-98432) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000002)) | 🔴 `CRITICAL` (9.8) **KEV** | Linux Kernel IPv4 TCP Handshake Options (ireq_opt) Use-After-Free Remote Code…<br>`EXPR-KERNEL-IPV4-TCP-OPTIONS-UAF` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (670ms) |
| `2026-12-19 05:21Z` | [`CVE-2026-143948`](https://exultia.tech/cve/cve-2026-143948) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010860)) | 🟠 `HIGH` (7.8) | ALSA-2026:117817: Important: nodejs:22 security, bug fix, and enhancement upd…<br>`EXPR-NODEJS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (40700ms) |
| `2026-12-18 23:11Z` | [`CVE-2026-154756`](https://exultia.tech/cve/cve-2026-154756) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91154756)) | 🟡 `MEDIUM` (6.1) | ffmpeg (ffmpeg) Debian security update<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (37375ms) |
| `2026-12-18 23:11Z` | [`CVE-2026-154755`](https://exultia.tech/cve/cve-2026-154755) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91154755)) | 🟡 `MEDIUM` (6.1) | ffmpeg (ffmpeg) Debian security update<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (37375ms) |
| `2026-12-18 15:12Z` | [`CVE-2026-146174`](https://exultia.tech/cve/cve-2026-146174) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000897)) | 🔴 `CRITICAL` (9.4) | CVE-2026-146174: Linux Linux (CWE-Other)<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (105168ms) |
| `2026-12-18 06:06Z` | [`CVE-2026-155439`](https://exultia.tech/cve/cve-2026-155439) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001855)) | 🟠 `HIGH` (8.2) | CVE-2026-155439 - In HAProxy 3.2 before 3.2.29, 3.3 before 3.3.20, 3<br>`EXPR-HAPROXY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (68926ms) |
| `2026-12-18 06:06Z` | [`CVE-2026-155440`](https://exultia.tech/cve/cve-2026-155440) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001856)) | 🟠 `HIGH` (8.2) | CVE-2026-155440 - In HAProxy 3.4 before 3.4.10 and 3.5 before 3.5.1,<br>`EXPR-HAPROXY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (68926ms) |
| `2026-12-18 05:22Z` | [`CVE-2026-77473`](https://exultia.tech/cve/cve-2026-77473) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007832)) | 🟠 `HIGH` (7.8) | USN-9760-1: AsyncSSH vulnerability<br>`EXPR-PYTHON3-ASYNCSSH-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (19016ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-20 09:10Z` | [`CVE-2026-155025`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91155025) | `EXPR-SUDO-ZERO-DAY-HARDENING` | `sudo` | `24/24` | `sha256:6469c2669f1b3a37…` |
| `2026-12-20 05:21Z` | [`CVE-2026-111483`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001175) | `EXPR-CURL-PROTOCOL-GUARD` | `curl` | `21/21` | `sha256:abd64807d81edaa2…` |
| `2026-12-19 16:21Z` | [`CVE-2026-101932`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91101932) | `EXPR-LIBREOFFICE-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:80aac75707ba78aa…` |
| `2026-12-19 16:21Z` | [`CVE-2026-101931`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91101931) | `EXPR-LIBREOFFICE-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:be49d890a3d14077…` |
| `2026-12-19 15:10Z` | [`CVE-2026-141142`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141142) | `EXPR-RKHUNTER-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:d989296a111cffbb…` |
| `2026-12-19 14:15Z` | [`CVE-2026-155918`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91155918) | `EXPR-SUDO-ZERO-DAY-HARDENING` | `sudo` | `24/24` | `sha256:7549ab47980c40ba…` |
| `2026-12-19 05:22Z` | [`CVE-2026-143945`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010975) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:4a73da20370eae93…` |
| `2026-12-19 05:22Z` | [`CVE-2026-3381`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91003381) | `EXPR-LIBCOMPRESS-RAW-ZLIB-PERL-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:62f42aa8b0d9d0d7…` |
| `2026-12-19 05:21Z` | [`CVE-2026-98432`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000002) | `EXPR-KERNEL-IPV4-TCP-OPTIONS-UAF` | `kernel` | `24/24` | `sha256:4a83612a0b5752e4…` |
| `2026-12-19 05:21Z` | [`CVE-2026-143948`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010860) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:091d2a27a49ed0d2…` |
| `2026-12-19 05:21Z` | [`CVE-2026-143943`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010859) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:5150e863c0c90b77…` |
| `2026-12-19 05:21Z` | [`CVE-2026-143942`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010858) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:676392b4156bf277…` |
| `2026-12-19 05:21Z` | [`CVE-2026-143941`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010857) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:eef437a3fde0b813…` |
| `2026-12-19 05:20Z` | [`CVE-2023-24807`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000093) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:f4252de50c9f5bf6…` |
| `2026-12-19 05:20Z` | [`CVE-2023-23936`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000092) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:eba7f1977dd60fe2…` |
| `2026-12-19 05:20Z` | [`CVE-2023-23920`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000091) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:90742655fb8e7315…` |
| `2026-12-19 05:20Z` | [`CVE-2023-23919`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000090) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:a1d99d5d906b67dc…` |
| `2026-12-19 05:20Z` | [`CVE-2023-23918`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000089) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:f26de6df33f59d7b…` |
| `2026-12-19 05:20Z` | [`CVE-2022-25881`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000088) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:ac4cd38dd1ac178b…` |
| `2026-12-19 05:20Z` | [`CVE-2021-35065`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000087) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:79d59430329aafc7…` |
| `2026-12-19 05:20Z` | [`CVE-2023-45143`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000079) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:dcc0f6ef47be4a65…` |
| `2026-12-19 05:20Z` | [`CVE-2023-39333`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000078) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:e09c5e4a2ee7c26a…` |
| `2026-12-19 05:20Z` | [`CVE-2023-38552`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000077) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:de9ddcea367256bf…` |
| `2026-12-19 05:20Z` | [`CVE-2026-102277`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-92102277) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:e00fa8816f679709…` |
| `2026-12-19 05:20Z` | [`CVE-2026-101911`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-92101911) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:ff21c2cd78784cbb…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-15 17:42Z` | [`CVE-2026-58226`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009285) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-150395`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91150395) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125939`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125939) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125940`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125940) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125941`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125941) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125943`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125943) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125945`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125945) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125946`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125946) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125947`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125947) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125944`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009170) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-20` | 101 | **2** | 2 | `██` |
| `2026-12-19` | 10 | **35** | 11 | `██████` |
| `2026-12-18` | 268 | **74** | 15 | `███████` |
| `2026-12-17` | 41 | **2,756** | 1,386 | `█████████████` |
| `2026-12-16` | 115 | **542** | 713 | `██████████` |
| `2026-12-15` | 254 | **345** | 24 | `██████████` |
| `2026-12-14` | 198 | **78** | 1 | `███████` |
| `2026-12-13` | 89 | **17,932** | 279 | `████████████████` |
| `2026-12-12` | 74 | **0** | 0 | `·` |
| `2026-12-11` | 273 | **0** | 3 | `·` |
| `2026-12-10` | 1,448 | **0** | 1 | `·` |
| `2026-12-09` | 514 | **0** | 17 | `·` |
| `2026-12-08` | 1,928 | **0** | 0 | `·` |
| `2026-12-07` | 478 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,673** | `2026-12-18 15:12Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,254** | `2026-12-14 00:34Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,134** | `2026-12-13 21:10Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **876** | `2026-12-17 23:37Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **307** | `2026-12-17 22:49Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-17 23:28Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **267** | `2026-12-18 23:11Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-17 22:58Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **130** | `2026-12-19 05:22Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **114** | `2026-12-14 00:36Z` |
| `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `gstreamer1-0-plugins-bad` | **95** | `2026-12-17 23:02Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **94** | `2026-12-14 00:34Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **89** | `2026-12-17 23:28Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **81** | `2026-12-17 06:40Z` |

---

## 6. Multi-OS Validation Lab Matrix

Pending Vantage FBOMs are tested across isolated Linux distribution sandboxes, pinned unpatched point-release baselines (ephemeral `--rm` containers for package upgrades), a full-kernel Ubuntu 22.04.0 GA VM, and 4 supported Microsoft Windows Server Hyper-V VMs (2016, 2019, 2022, and 2025 — IIS + ASP.NET + WUA COM) with deterministic snapshot reversion (plus the 4 vetted Linux distributions verified independently via GitHub Actions 9-Gate CI):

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
| `vm-alpine` | Alpine Linux v3.20 | `apk` | Vetted Linux (Continuous Lab + 9-Gate CI) |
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

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-155025</code> (<code>EXPR-SUDO-ZERO-DAY-HARDENING</code>, verified <code>2026-12-20 09:10Z</code>)</summary>

- **Advisory:** `CVE-2026-155025` — sudo (sudo) unfixed zero-day / open Debian vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91155025](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91155025) | **SHA-256:** `sha256:6469c2669f1b3a3756ecf1e26…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-155025`](https://exultia.tech/cve/cve-2026-155025)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (sudo) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |    602ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 602ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    379ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 379ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    333ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 333ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    408ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 408ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    317ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 317ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    406ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 406ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    440ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 440ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    469ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 469ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    397ms | [vm-alpine] (Alpine Linux v3.20) 5-step gate GATE:1:0:0:0:1 passed in 397ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    568ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 568ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    451ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 451ms
```

</details>

<details>
<summary><strong>Windows Server 2016 -> 2025 Deterministic Runtime Mitigation (4/4 Supported Fleet)</strong> — <code>CVE-2024-38063</code> (<code>EXPR-WINDOWS-TCPIP-IPV6-MITIGATION</code>, verified <code>2026-12-13 21:10Z</code>)</summary>

- **Advisory:** `CVE-2024-38063` — Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2024-08-00000001](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001) | **SHA-256:** `sha256:38026af03fbff4fd16b0f507c…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-38063`](https://exultia.tech/cve/cve-2024-38063)
- **Sandbox Verdict:** `4 PASSED` · `0 FAILED` · `24 N/A`

```text
[PASSED] exultia-ws2025            | GATE:1:0:0:0:1     |  16356ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 16356ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2022            | GATE:1:0:0:0:1     |  12426ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 12426ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2019            | GATE:1:0:0:0:1     |   9893ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 9893ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2016            | GATE:1:0:0:0:1     |  10674ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 10674ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A                |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-debian-12-pinned       | N/A                |      0ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on debian.
[N/A   ] vm-ubuntu-2204-pinned     | N/A                |      0ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-almalinux-90-pinned    | N/A                |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine-321-pinned      | N/A                |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on alpine.
[N/A   ] vm-ubuntu                 | N/A                |      0ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-debian                 | N/A                |      0ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — Fix (windows) is NOT_APPLICABLE on debian.
[N/A   ] vm-rocky                  | N/A                |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — Fix (windows) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine                 | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20) N/A — Fix (windows) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse                   | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (windows) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch                   | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (windows) is NOT_APPLICABLE on arch.
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-111483</code> (<code>EXPR-CURL-PROTOCOL-GUARD</code>, verified <code>2026-12-20 05:21Z</code>)</summary>

- **Advisory:** `CVE-2026-111483` — CVE-2026-111483 - GnuTLS accepts non-successful OCSP staples (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00001175](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001175) | **SHA-256:** `sha256:abd64807d81edaa211508b9af…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-111483`](https://exultia.tech/cve/cve-2026-111483)
- **Sandbox Verdict:** `21 PASSED` · `0 FAILED` · `7 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  38534ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: curl 7.81.0-1 -> 7.81.0-1ubuntu1.32, libcurl4 7.81.0-1 -> 7.81.0-1ubuntu1.32 | sh -n OK; package check/upgrade verified in 38534ms (GATE:0:0:0:0:0);...
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |  13456ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: curl 7.88.1-10 -> 7.88.1-10+deb12u15, libcurl4 7.88.1-10 -> 7.88.1-10+deb12u15 | sh -n OK; package check/upgrade verified in 13456ms (GATE:0:0:0:0:0); Reading pac...
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  15898ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: curl 7.81.0-1 -> 7.81.0-1ubuntu1.32, libcurl4 7.81.0-1 -> 7.81.0-1ubuntu1.32 | sh -n OK; package check/upgrade verified in 15898ms (GATE:0:0:0:0:0); Reading package...
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |  10823ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (not available in AlmaLinux 9.0 vault baseline) (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    485ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-ubuntu                 | GATE:0:0:0:0:0     |  12857ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) sh -n OK; package check/upgrade verified in 12857ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... curl is already the newest version (8.5.0-2ubuntu10.17). l
[PASSED] vm-debian                 | GATE:0:0:0:0:0     |   7661ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) sh -n OK; package check/upgrade verified in 7661ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... curl is already the newest version (7.88.1-10+deb12u15). l
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    700ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-alpine                 | GATE:0:0:0:0:0     |   5025ms | [vm-alpine] (Alpine Linux v3.20) sh -n OK; package check/upgrade verified in 5025ms (GATE:0:0:0:0:0); fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/main/x86_64/APKINDEX.tar.gz fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/community/x8
[PASSED] vm-suse                   | GATE:0:0:0:0:0     |  21570ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) sh -n OK; package check/upgrade verified in 21570ms (GATE:0:0:0:0:0); Loading repository data... Warning: Repository 'Update repository of openSUSE Backports' metadata expired since 2026-07-10 11:19:15...
[PASSED] vm-arch                   | GATE:0:0:0:0:0     |   1229ms | [vm-arch] (Arch Linux Rolling) sh -n OK; package check/upgrade verified in 1229ms (GATE:0:0:0:0:0); :: Synchronizing package databases... core downloading... extra downloading... warning: curl-8.24.0-1 is up to date -- reinstalling resolv
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-98432</code> (<code>EXPR-KERNEL-IPV4-TCP-OPTIONS-UAF</code>, verified <code>2026-12-19 05:21Z</code>)</summary>

- **Advisory:** `CVE-2026-98432` — Linux Kernel IPv4 TCP Handshake Options (ireq_opt) Use-After-Free Remote Code Execution (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-10-00000002](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000002) | **SHA-256:** `sha256:4a83612a0b5752e4d96bb33be…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-98432`](https://exultia.tech/cve/cve-2026-98432)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |   1219ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 1219ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    742ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 742ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    695ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 695ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    742ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 742ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    552ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 552ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    670ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 670ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    892ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 892ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |   1163ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 1163ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    779ms | [vm-alpine] (Alpine Linux v3.20) 5-step gate GATE:1:0:0:0:1 passed in 779ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |   1107ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 1107ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |   1041ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 1041ms
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-58226</code> (<code>ABSTAIN-UNSUPPORTED-GENERIC</code>, verified <code>2026-12-15 17:42Z</code>)</summary>

- **Advisory:** `CVE-2026-58226` — hpax: Unbounded HPACK integer decoding can cause CPU denial of service (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94009285](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009285) | **SHA-256:** `sha256:0239cf1fd4e46aa4ac44795a1…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-58226`](https://exultia.tech/cve/cve-2026-58226)
- **Sandbox Verdict:** `0 PASSED` · `24 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[FAILED] vm-hyperv-ubuntu-2204-ga  | ABSTAINED          |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian-12-pinned       | ABSTAINED          |      0ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu-2204-pinned     | ABSTAINED          |      0ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-almalinux-90-pinned    | ABSTAINED          |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine-321-pinned      | ABSTAINED          |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu                 | ABSTAINED          |      0ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian                 | ABSTAINED          |      0ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-rocky                  | ABSTAINED          |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine                 | ABSTAINED          |      0ms | [vm-alpine] (Alpine Linux v3.21) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-suse                   | ABSTAINED          |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-arch                   | ABSTAINED          |      0ms | [vm-arch] (Arch Linux Rolling) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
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
