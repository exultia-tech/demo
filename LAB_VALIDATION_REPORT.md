<!-- exultia-lab-fingerprint: c5d6c5a7aa0054e98c3c4626b4494ed5d4d050e8eed99cab4369e25c16eef4c0 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-14 13:09Z`  
- **Latest Lab Verification (UTC):** `2026-12-14 01:39Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **35,684** total (`+3,474` last 7d / `+16,098` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (23,889 OS-scoped FBOMs; 11,795 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,054** verified across **602** distinct live-tested executable command signatures (71 rule families) (`+18,052` 24h / `+18,054` 7d / `+18,054` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **5,835** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **28 registered sandboxes** (24 always-on Linux + 6 ephemeral Windows Server Hyper-V baselines) (including **9** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 6 genuine Windows Server generations (2008 R2 SP1 through 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #45](https://github.com/exultia-tech/demo/actions/runs/49131522225) (`2026-12-13 16:02Z`) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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
| `2026-12-13 21:10Z` | [`CVE-2024-38063`](https://exultia.tech/cve/cve-2024-38063) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution<br>`EXPR-WINDOWS-TCPIP-IPV6-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅ WS12R2:· WS08R2:·`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (16356ms) |
| `2026-12-13 20:43Z` | [`CVE-2026-49160`](https://exultia.tech/cve/cve-2026-49160) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94002627)) | 🟠 `HIGH` (7.5) | Microsoft HTTP.sys Denial of Service Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅ WS12R2:· WS08R2:·`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (5201ms) |
| `2026-12-13 20:34Z` | [`CVE-2017-0144`](https://exultia.tech/cve/cve-2017-0144) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2017-03-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | Microsoft Windows SMBv1 Server Remote Code Execution (EternalBlue / WannaCry)<br>`EXPR-WINDOWS-SMB-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅ WS12R2:· WS08R2:·`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (5218ms) |
| `2026-12-13 20:34Z` | [`CVE-2017-0147`](https://exultia.tech/cve/cve-2017-0147) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-05-00000010)) | 🔴 `CRITICAL` (9.8) **KEV** | Microsoft Windows SMBv1 Information Disclosure Vulnerability<br>`EXPR-WINDOWS-SMB-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅ WS12R2:· WS08R2:·`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (5218ms) |
| `2026-12-14 01:39Z` | [`CVE-2025-68615`](https://exultia.tech/cve/cve-2025-68615) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93132815)) | 🟡 `MEDIUM` (6.1) | RLSA-2026:0696: Important: net-snmp security update<br>`EXPR-SNMPD-ZERO-DAY-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:1:0:0:0:1` (20080ms) |
| `2026-12-14 01:39Z` | [`CVE-2026-138295`](https://exultia.tech/cve/cve-2026-138295) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91138295)) | 🟠 `HIGH` (7.8) | snmpd (net-snmp) unfixed zero-day / open Debian vulnerability<br>`EXPR-SNMPD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (956ms) |
| `2026-12-14 01:38Z` | [`CVE-2026-98130`](https://exultia.tech/cve/cve-2026-98130) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00003031)) | 🟠 `HIGH` (8.2) | ZDI-26-1001: Linux Kernel SCTP Subsystem Race Condition Local Privilege Escal…<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-SCTP` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (333ms) |
| `2026-12-14 01:38Z` | [`CVE-2010-3904`](https://exultia.tech/cve/cve-2010-3904) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2023-05-00000002)) | 🟠 `HIGH` (8.8) **KEV** | Linux Kernel Improper Input Validation Vulnerability<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-RDS` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (392ms) |
| `2026-12-14 01:38Z` | [`CVE-2024-6387`](https://exultia.tech/cve/cve-2024-6387) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-07-00000015)) | 🟠 `HIGH` (8.1) | OpenSSH Server RegreSSHion Pre-Authentication Remote Code Execution<br>`EXPR-OPENSSH-SSHD-DROPIN` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **7/7** PASS (21 N/A) | `GATE:1:0:0:0:1` (3130ms) |
| `2026-12-14 01:37Z` | [`CVE-2026-106026`](https://exultia.tech/cve/cve-2026-106026) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91106026)) | 🟠 `HIGH` (7.8) | tftpd-hpa (tftp-hpa) unfixed zero-day / open Debian vulnerability<br>`EXPR-TFTPD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (749ms) |
| `2026-12-14 01:37Z` | [`CVE-2026-87876`](https://exultia.tech/cve/cve-2026-87876) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91087876)) | 🟠 `HIGH` (7.8) | cups (cups) unfixed zero-day / open Debian vulnerability<br>`EXPR-CUPS-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (895ms) |
| `2026-12-14 01:34Z` | [`CVE-2026-99311`](https://exultia.tech/cve/cve-2026-99311) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00005607)) | 🟠 `HIGH` (8.2) | CVE-2026-99311 - udf: fix return value for non-recorded-allocated extents in…<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-UDF` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (452ms) |
| `2026-12-14 01:34Z` | [`CVE-2026-143399`](https://exultia.tech/cve/cve-2026-143399) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000413)) | 🟠 `HIGH` (8.2) | CVE-2026-143399 - udf: validate vat20->lengthHeader and VAT inode size in udf…<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-UDF` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (452ms) |
| `2026-12-14 01:34Z` | [`CVE-2026-64138`](https://exultia.tech/cve/cve-2026-64138) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00001321)) | 🟠 `HIGH` (8.2) | ZDI-26-1003: Linux Kernel ksmbd smb_inherit_dacl Out-Of-Bounds Read Informati…<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (482ms) |
| `2026-12-14 01:34Z` | [`CVE-2026-99289`](https://exultia.tech/cve/cve-2026-99289) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00005585)) | 🟠 `HIGH` (8.2) | CVE-2026-99289 - ksmbd: fix app-instance non-durable supersede session UAF<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (482ms) |
| `2026-12-14 00:36Z` | [`CVE-2025-12818`](https://exultia.tech/cve/cve-2025-12818) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-01-93012818)) | 🟠 `HIGH` (7.8) | postgresql16 Alpine 3.21 security fix<br>`EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (52261ms) |
| `2026-12-14 00:35Z` | [`CVE-2026-1519`](https://exultia.tech/cve/cve-2026-1519) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002428)) | 🟡 `MEDIUM` (6.1) | USN-8929-1: Bind vulnerabilities<br>`EXPR-BIND9-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (13016ms) |
| `2026-12-14 00:34Z` | [`CVE-2026-43951`](https://exultia.tech/cve/cve-2026-43951) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-07-00000242)) | 🟡 `MEDIUM` (6.1) | USN-8516-1: Apache HTTP Server vulnerabilities<br>`EXPR-APACHE-HTTPD-HARDENING` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (24489ms) |
| `2026-12-14 00:34Z` | [`CVE-2025-6558`](https://exultia.tech/cve/cve-2025-6558) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000020)) | 🟠 `HIGH` (8.8) **KEV** | Google Chromium ANGLE and GPU Improper Input Validation Vulnerability<br>`EXPR-CHROMIUM-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **2/2** PASS (26 N/A) | `GATE:0:0:0:0:0` (62278ms) |
| `2026-12-14 00:33Z` | [`CVE-2026-78002`](https://exultia.tech/cve/cve-2026-78002) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-09-00000176)) | 🟡 `MEDIUM` (6.1) | USN-8786-1: rsyslog vulnerability<br>`EXPR-RSYSLOG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (10630ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-14 01:39Z` | [`CVE-2025-68615`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93132815) | `EXPR-SNMPD-ZERO-DAY-ISOLATION` | `python` | `3/3` | `sha256:1bccd80b254c45aa…` |
| `2026-12-14 01:39Z` | [`CVE-2026-138295`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91138295) | `EXPR-SNMPD-ZERO-DAY-ISOLATION` | `linux` | `24/24` | `sha256:df3c405c56bf0d7c…` |
| `2026-12-14 01:39Z` | [`CVE-2026-89147`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035524) | `EXPR-SNMPD-ZERO-DAY-ISOLATION` | `linux` | `3/3` | `sha256:20cabbfadc0f21f0…` |
| `2026-12-14 01:38Z` | [`CVE-2026-98130`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00003031) | `EXPR-KERNEL-MODPROBE-BLACKLIST-SCTP` | `kernel` | `24/24` | `sha256:288f9a42b6fa4467…` |
| `2026-12-14 01:38Z` | [`CVE-2010-3904`](https://exultia.tech/api/fbom?id=FBOM-UVI-2023-05-00000002) | `EXPR-KERNEL-MODPROBE-BLACKLIST-RDS` | `kernel` | `24/24` | `sha256:c99275c6cfdc3454…` |
| `2026-12-14 01:38Z` | [`CVE-2024-6387`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-07-00000015) | `EXPR-OPENSSH-SSHD-DROPIN` | `openssh` | `7/7` | `sha256:25a68ec72af23966…` |
| `2026-12-14 01:37Z` | [`CVE-2026-106026`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91106026) | `EXPR-TFTPD-ZERO-DAY-ISOLATION` | `linux` | `24/24` | `sha256:e592b9205bf7baef…` |
| `2026-12-14 01:37Z` | [`CVE-2026-87876`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91087876) | `EXPR-CUPS-ZERO-DAY-ISOLATION` | `cups` | `24/24` | `sha256:30184d02dcc2ec14…` |
| `2026-12-14 01:37Z` | [`CVE-2026-59961`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00006764) | `EXPR-SNMPD-ZERO-DAY-ISOLATION` | `linux` | `3/3` | `sha256:b5ee5ec32e405669…` |
| `2026-12-14 01:34Z` | [`CVE-2026-99311`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00005607) | `EXPR-KERNEL-MODPROBE-BLACKLIST-UDF` | `kernel` | `24/24` | `sha256:aa04ed04fc72f722…` |
| `2026-12-14 01:34Z` | [`CVE-2026-143399`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000413) | `EXPR-KERNEL-MODPROBE-BLACKLIST-UDF` | `kernel` | `24/24` | `sha256:75309befa0cae279…` |
| `2026-12-14 01:34Z` | [`CVE-2026-64138`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00001321) | `EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `kernel` | `24/24` | `sha256:791c8b4896b7e1ee…` |
| `2026-12-14 01:34Z` | [`CVE-2026-99289`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00005585) | `EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `kernel` | `24/24` | `sha256:edcff4ae71aeefb0…` |
| `2026-12-14 01:34Z` | [`CVE-2026-99290`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00005586) | `EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `kernel` | `24/24` | `sha256:36e51aec4108543f…` |
| `2026-12-14 01:34Z` | [`CVE-2026-99291`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00005587) | `EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `kernel` | `24/24` | `sha256:e46db320819a18c3…` |
| `2026-12-14 01:34Z` | [`CVE-2026-99309`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00005605) | `EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `kernel` | `24/24` | `sha256:acf4b9aa911de291…` |
| `2026-12-14 01:34Z` | [`CVE-2026-99556`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00009403) | `EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `kernel` | `24/24` | `sha256:2612214048dbae54…` |
| `2026-12-14 01:34Z` | [`CVE-2026-99562`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00004615) | `EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `kernel` | `24/24` | `sha256:39fb1ea3766e825c…` |
| `2026-12-14 01:34Z` | [`CVE-2026-99565`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00004618) | `EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `kernel` | `24/24` | `sha256:0bc4f26a3d9e0f05…` |
| `2026-12-14 00:36Z` | [`CVE-2025-12818`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-01-93012818) | `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | `4/4` | `sha256:a7102aea851e97e7…` |
| `2026-12-14 00:35Z` | [`CVE-2026-1519`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002428) | `EXPR-BIND9-PACKAGE-UPGRADE` | `dns` | `4/4` | `sha256:18753b73b4df11a0…` |
| `2026-12-14 00:34Z` | [`CVE-2026-43951`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-07-00000242) | `EXPR-APACHE-HTTPD-HARDENING` | `apache` | `4/4` | `sha256:85f7bafce072d158…` |
| `2026-12-14 00:34Z` | [`CVE-2025-6558`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000020) | `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | `2/2` | `sha256:1496cb107faf54fd…` |
| `2026-12-14 00:33Z` | [`CVE-2026-78002`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-09-00000176) | `EXPR-RSYSLOG-PACKAGE-UPGRADE` | `rsyslog` | `4/4` | `sha256:ba00614fa1bb79e8…` |
| `2026-12-14 00:32Z` | [`CVE-2024-6409`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-07-00000022) | `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | `7/7` | `sha256:8cd68df0beef97c7…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-13 19:44Z` | [`CVE-2026-149676`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91149676) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-13 19:44Z` | [`CVE-2026-148825`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91148825) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-13 19:44Z` | [`CVE-2026-150108`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91150108) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-13 19:44Z` | [`CVE-2026-150649`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000334) | 🔴 `CRITICAL` (9.4) | `ABSTAIN-THIRD-PARTY-APP-OR-EXTENSION` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-13 19:44Z` | [`CVE-2026-96516`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008735) | 🟡 `MEDIUM` (6.6) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-13 19:44Z` | [`CVE-2026-121840`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008734) | 🔴 `CRITICAL` (9.1) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-13 19:44Z` | [`CVE-2026-150513`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001037) | 🟠 `HIGH` (8.2) | `ABSTAIN-THIRD-PARTY-APP-OR-EXTENSION` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-13 19:44Z` | [`CVE-2026-85280`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008524) | 🟠 `HIGH` (7.8) | `ABSTAIN-APP-DEPENDENCY-NO-OS-PACKAGE` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-13 19:44Z` | [`CVE-2026-96635`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008522) | 🟡 `MEDIUM` (4.7) | `ABSTAIN-APP-DEPENDENCY-NO-OS-PACKAGE` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-13 19:44Z` | [`CVE-2026-87003`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008518) | 🟡 `MEDIUM` (5.5) | `ABSTAIN-APP-DEPENDENCY-NO-OS-PACKAGE` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-14` | 92 | **79** | 16 | `███████` |
| `2026-12-13` | 22 | **17,973** | 5,800 | `████████████████` |
| `2026-12-12` | 4 | **0** | 0 | `·` |
| `2026-12-11` | 61 | **2** | 1 | `██` |
| `2026-12-10` | 1,088 | **0** | 1 | `·` |
| `2026-12-09` | 87 | **0** | 17 | `·` |
| `2026-12-08` | 1,642 | **0** | 0 | `·` |
| `2026-12-07` | 478 | **0** | 0 | `·` |
| `2026-12-06` | 4,848 | **0** | 0 | `·` |
| `2026-12-05` | 214 | **0** | 0 | `·` |
| `2026-12-04` | 331 | **0** | 0 | `·` |
| `2026-12-03` | 531 | **0** | 0 | `·` |
| `2026-12-02` | 404 | **0** | 0 | `·` |
| `2026-12-01` | 429 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,659** | `2026-12-13 20:12Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,255** | `2026-12-14 00:34Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,134** | `2026-12-13 21:10Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **836** | `2026-12-13 21:39Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **258** | `2026-12-13 21:20Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **235** | `2026-12-13 20:11Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **203** | `2026-12-13 21:43Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **115** | `2026-12-14 00:36Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **94** | `2026-12-14 00:34Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **72** | `2026-12-13 21:27Z` |
| `EXPR-ROUNDCUBE-PACKAGE-UPGRADE` | `roundcube` | **61** | `2026-12-13 21:28Z` |
| `EXPR-FIREFOX-PACKAGE-UPGRADE` | `firefox` | **59** | `2026-12-13 21:29Z` |
| `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `mediawiki` | **52** | `2026-12-13 21:31Z` |
| `EXPR-BIND9-PACKAGE-UPGRADE` | `bind9` | **50** | `2026-12-14 00:35Z` |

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

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2025-68615</code> (<code>EXPR-SNMPD-ZERO-DAY-ISOLATION</code>, verified <code>2026-12-14 01:39Z</code>)</summary>

- **Advisory:** `CVE-2025-68615` — RLSA-2026:0696: Important: net-snmp security update (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-93132815](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93132815) | **SHA-256:** `sha256:1bccd80b254c45aa6db75da65…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2025-68615`](https://exultia.tech/cve/cve-2025-68615)
- **Sandbox Verdict:** `3 PASSED` · `0 FAILED` · `25 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (python) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (python) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (python) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (python) is NOT_APPLICABLE on Windows.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A:PKG_ABSENT     |    602ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |  20080ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libsnmp40 5.9.3+dfsg-2 -> 5.9.3+dfsg-2+deb12u1, snmpd 5.9.3+dfsg-2 -> 5.9.3+dfsg-2+deb12u1 | [staged historical baseline snmpd=5.9.3+dfsg-2] 5-step gate GATE:1:0:...
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |  27032ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: libsnmp40 5.9.1+dfsg-1ubuntu2 -> 5.9.1+dfsg-1ubuntu2.10, snmpd 5.9.1+dfsg-1ubuntu2 -> 5.9.1+dfsg-1ubuntu2.10 | [staged historical baseline snmpd=5.9.1+dfsg-1ubuntu2...
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |  25707ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: net-snmp 5.9.1-7.el9_0.1 -> 5.9.1-22.el9, net-snmp-agent-libs 5.9.1-7.el9_0.1 -> 5.9.1-22.el9, net-snmp-libs 5.9.1-7.el9_0.1 -> 5.9.1-22.el9 | [staged historical baseline...
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    670ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    700ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |   1018ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1811ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   2687ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   1414ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |   1347ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Windows Server 2016 -> 2025 Deterministic Runtime Mitigation (4/4 Supported Fleet)</strong> — <code>CVE-2024-38063</code> (<code>EXPR-WINDOWS-TCPIP-IPV6-MITIGATION</code>, verified <code>2026-12-13 21:10Z</code>)</summary>

- **Advisory:** `CVE-2024-38063` — Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2024-08-00000001](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001) | **SHA-256:** `sha256:f073874581f297021fd6382fa…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-38063`](https://exultia.tech/cve/cve-2024-38063)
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
[N/A   ] vm-alpine                 | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — Fix (windows) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse                   | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (windows) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch                   | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (windows) is NOT_APPLICABLE on arch.
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-89147</code> (<code>EXPR-SNMPD-ZERO-DAY-ISOLATION</code>, verified <code>2026-12-14 01:39Z</code>)</summary>

- **Advisory:** `CVE-2026-89147` — USN-8997-1: Net-SNMP vulnerability (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00035524](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035524) | **SHA-256:** `sha256:20cabbfadc0f21f0e2473b082…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-89147`](https://exultia.tech/cve/cve-2026-89147)
- **Sandbox Verdict:** `3 PASSED` · `0 FAILED` · `25 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A:PKG_ABSENT     |   1156ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |  16298ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libsnmp-base 5.9.3+dfsg-2 -> 5.9.3+dfsg-2+deb12u1, libsnmp40 5.9.3+dfsg-2 -> 5.9.3+dfsg-2+deb12u1, snmpd 5.9.3+dfsg-2 -> 5.9.3+dfsg-2+deb12u1 | [staged historical...
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |  25112ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: libsnmp-base 5.9.1+dfsg-1ubuntu2 -> 5.9.1+dfsg-1ubuntu2.10, libsnmp40 5.9.1+dfsg-1ubuntu2 -> 5.9.1+dfsg-1ubuntu2.10, snmpd 5.9.1+dfsg-1ubuntu2 -> 5.9.1+dfsg-1ubuntu...
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |  52981ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: net-snmp 5.9.1-7.el9_0.1 -> 5.9.1-22.el9, net-snmp-libs 5.9.1-7.el9_0.1 -> 5.9.1-22.el9 | [staged historical baseline net-snmp=5.9.1-7.el9_0.1] 5-step gate GATE:1:0:0:0:1...
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    676ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    873ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |   1175ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1098ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   2156ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   1245ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |   1215ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-98130</code> (<code>EXPR-KERNEL-MODPROBE-BLACKLIST-SCTP</code>, verified <code>2026-12-14 01:38Z</code>)</summary>

- **Advisory:** `CVE-2026-98130` — ZDI-26-1001: Linux Kernel SCTP Subsystem Race Condition Local Privilege Escalation Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00003031](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00003031) | **SHA-256:** `sha256:288f9a42b6fa44676637248a0…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-98130`](https://exultia.tech/cve/cve-2026-98130)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |    585ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 585ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    582ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 582ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    596ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 596ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    639ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 639ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    565ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 565ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    333ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 333ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    675ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 675ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    913ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 913ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    706ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 706ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    989ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 989ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    783ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 783ms
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-149676</code> (<code>ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX</code>, verified <code>2026-12-13 19:44Z</code>)</summary>

- **Advisory:** `CVE-2026-149676` — dnsmasq (dnsmasq) unfixed zero-day / open Debian vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91149676](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91149676) | **SHA-256:** `sha256:16a5b42c316de02a467088f79…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-149676`](https://exultia.tech/cve/cve-2026-149676)
- **Sandbox Verdict:** `0 PASSED` · `24 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (dns) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (dns) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (dns) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (dns) is NOT_APPLICABLE on Windows.
[FAILED] vm-hyperv-ubuntu-2204-ga  | ABSTAINED          |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian-12-pinned       | ABSTAINED          |      0ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu-2204-pinned     | ABSTAINED          |      0ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-almalinux-90-pinned    | ABSTAINED          |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine-321-pinned      | ABSTAINED          |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu                 | ABSTAINED          |      0ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian                 | ABSTAINED          |      0ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-rocky                  | ABSTAINED          |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine                 | ABSTAINED          |      0ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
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
