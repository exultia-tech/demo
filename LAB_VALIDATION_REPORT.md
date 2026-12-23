<!-- exultia-lab-fingerprint: 8ca796c8791ba82f9e63e5bc810c572c8c8a8a33b3892b5b136884fe5ccf1846 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-23 22:12Z`  
- **Latest Lab Verification (UTC):** `2026-12-23 22:11Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **40,426** total (`+2,236` last 7d / `+16,498` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (25,575 OS-scoped FBOMs; 14,851 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **23,001** verified across **1,695** distinct live-tested executable command signatures (683 rule families) (`+1,120` 24h / `+4,105` 7d / `+23,001` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **2,574** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **28 registered sandboxes** (24 always-on Linux + 4 supported Windows Server Hyper-V baselines) (including **9** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 4 supported Windows Server generations (2016, 2019, 2022 & 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #61](https://github.com/exultia-tech/demo/actions/runs/50879073011) (`2026-12-21 19:19Z`) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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
| `2026-12-23 22:11Z` | [`CVE-2026-53355`](https://exultia.tech/cve/cve-2026-53355) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003106)) | 🟠 `HIGH` (8.2) | USN-9905-1: Linux kernel (Xilinx) vulnerabilities<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (75206ms) |
| `2026-12-23 21:25Z` | [`CVE-2023-53320`](https://exultia.tech/cve/cve-2023-53320) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001096)) | 🟠 `HIGH` (8.2) | USN-9912-1: Linux kernel (Xilinx ZynqMP) vulnerabilities<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (74991ms) |
| `2026-12-23 16:22Z` | [`CVE-2026-158892`](https://exultia.tech/cve/cve-2026-158892) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003536)) | 🟠 `HIGH` (8.2) | CVE-2026-158892 - Presenton 0.4.7-beta before 0.8.7-beta Path Traversal via n…<br>`EXPR-NGINX-HTTP-HARDENING` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:2:0:0:0:2` (7897ms) |
| `2026-12-23 11:56Z` | [`CVE-2026-88821`](https://exultia.tech/cve/cve-2026-88821) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012152)) | 🔴 `CRITICAL` (9.2) | CVE-2026-88821: In Eclipse Grizzly Memcached versions Vulnerability<br>`EXPR-MEMCACHED-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (750ms) |
| `2026-12-22 15:07Z` | [`CVE-2026-146274`](https://exultia.tech/cve/cve-2026-146274) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001430)) | 🟠 `HIGH` (8.2) | CVE-2026-146274 - ksmbd: fix out-of-bounds read in expired-session LOCK check<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (367ms) |
| `2026-12-22 12:37Z` | [`CVE-2019-25788`](https://exultia.tech/cve/cve-2019-25788) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000047)) | 🔴 `CRITICAL` (9.8) | CVE-2019-25788 - wiki-plugin-datalog 0.1.0 before 0.1.6 OS Command Injection…<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅`<br>`Win: 4 N/A` | **21/21** PASS (7 N/A) | `GATE:0:0:0:0:0` (10088ms) |
| `2026-12-22 12:36Z` | [`CVE-2026-157031`](https://exultia.tech/cve/cve-2026-157031) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000112)) | 🔴 `CRITICAL` (9.8) | CVE-2026-157031: joeferner redis-commander (CWE-306: Missing Authentication f…<br>`EXPR-REDIS-COMMAND-LOCKDOWN` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (7498ms) |
| `2026-12-21 04:10Z` | [`CVE-2026-156314`](https://exultia.tech/cve/cve-2026-156314) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156314)) | 🟠 `HIGH` (7.8) | proftpd-core (proftpd-dfsg) unfixed zero-day / open Debian vulnerability<br>`EXPR-FTPD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (1182ms) |
| `2026-12-21 04:10Z` | [`CVE-2026-156312`](https://exultia.tech/cve/cve-2026-156312) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156312)) | 🟠 `HIGH` (7.8) | proftpd-core (proftpd-dfsg) unfixed zero-day / open Debian vulnerability<br>`EXPR-FTPD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (1182ms) |
| `2026-12-20 09:10Z` | [`CVE-2026-155025`](https://exultia.tech/cve/cve-2026-155025) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91155025)) | 🟠 `HIGH` (7.8) | sudo (sudo) unfixed zero-day / open Debian vulnerability<br>`EXPR-SUDO-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (406ms) |
| `2026-12-20 05:21Z` | [`CVE-2026-111483`](https://exultia.tech/cve/cve-2026-111483) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001175)) | 🟠 `HIGH` (8.2) | CVE-2026-111483 - GnuTLS accepts non-successful OCSP staples<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅`<br>`Win: 4 N/A` | **21/21** PASS (7 N/A) | `GATE:0:0:0:0:0` (12857ms) |
| `2026-12-19 14:15Z` | [`CVE-2026-155918`](https://exultia.tech/cve/cve-2026-155918) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91155918)) | 🟠 `HIGH` (7.8) | sudo (sudo) unfixed zero-day / open Debian vulnerability<br>`EXPR-SUDO-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (342ms) |
| `2026-12-19 05:21Z` | [`CVE-2026-98432`](https://exultia.tech/cve/cve-2026-98432) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000002)) | 🔴 `CRITICAL` (9.8) **KEV** | Linux Kernel IPv4 TCP Handshake Options (ireq_opt) Use-After-Free Remote Code…<br>`EXPR-KERNEL-IPV4-TCP-OPTIONS-UAF` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (670ms) |
| `2026-12-17 23:40Z` | [`CVE-2026-109619`](https://exultia.tech/cve/cve-2026-109619) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000044)) | 🔴 `CRITICAL` (9.2) **KEV** | PHP2Shell: PHP session.upload_progress Multipart Heap Grooming Arbitrary Code…<br>`EXPR-PHP-RUNTIME-GUARD` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (6875ms) |
| `2026-12-17 23:34Z` | [`CVE-2026-109618`](https://exultia.tech/cve/cve-2026-109618) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | PHP Core Memory Management 'PHP2Shell' (CVE-2026-109618 / CVE-2026-109619) Re…<br>`EXPR-PHP-RUNTIME-GUARD` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (34222ms) |
| `2026-12-17 23:31Z` | [`CVE-2024-3094`](https://exultia.tech/cve/cve-2024-3094) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-03-00000001)) | 🔴 `CRITICAL` (10.0) **KEV** | XZ Utils / Liblzma Upstream Supply Chain Backdoor in sshd Authentication<br>`EXPR-COMPRESSION-BROTLI-GUARD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **20/20** PASS (8 N/A) | `GATE:0:0:0:0:0` (11493ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-23 22:11Z` | [`CVE-2026-53355`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003106) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:fcc3b10470b68093…` |
| `2026-12-23 21:25Z` | [`CVE-2023-53320`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001096) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:4147ab20a6847343…` |
| `2026-12-23 21:25Z` | [`CVE-2025-68768`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001273) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6b216007012015d1…` |
| `2026-12-23 21:25Z` | [`CVE-2026-43240`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002937) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:56e6c6164eeedd5d…` |
| `2026-12-23 21:25Z` | [`CVE-2026-53229`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003103) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:deb83670be1f13b8…` |
| `2026-12-23 21:25Z` | [`CVE-2026-53232`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003105) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:36908b9b875241f1…` |
| `2026-12-23 21:25Z` | [`CVE-2026-53237`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003107) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:038b66429b5867cd…` |
| `2026-12-23 21:25Z` | [`CVE-2026-53238`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003108) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:d6197e00a5ecea26…` |
| `2026-12-23 20:24Z` | [`CVE-2024-50271`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001119) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:b8699a9ad838e8cc…` |
| `2026-12-23 20:24Z` | [`CVE-2025-68296`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001258) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:d2980e9209c5051c…` |
| `2026-12-23 20:24Z` | [`CVE-2026-43311`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002949) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:32850a9d75958445…` |
| `2026-12-23 20:24Z` | [`CVE-2026-45930`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002966) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:e5a7ef4eeb7db337…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53137`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003058) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:b45e02e6764e4366…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53138`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003059) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:35e9dfdb9be5b4d1…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53140`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003060) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:c48f80f00046b1d3…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53144`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003062) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:50764fc7b685918a…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53154`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003068) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:3c9a7231c035d477…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53156`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003069) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:d07a371d43df6cb0…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53158`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003071) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:3415e58e2b73cb6e…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53159`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003072) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:f887187c806a7e61…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53160`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003073) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:37300e4943319b20…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53161`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003074) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:401e9567aff6041c…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53186`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003086) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:ce574b817ff2aa06…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53190`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003087) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6698b765d608675f…` |
| `2026-12-23 20:24Z` | [`CVE-2026-53194`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003088) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:7c5bd058c54f860b…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-21 05:22Z` | [`CVE-2026-106069`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000007) | 🔴 `CRITICAL` (9.4) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-21 05:22Z` | [`CVE-2026-105483`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000006) | 🔴 `CRITICAL` (9.4) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-21 05:22Z` | [`CVE-2026-105482`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000005) | 🔴 `CRITICAL` (9.4) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-21 05:22Z` | [`CVE-2026-156301`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001729) | 🟠 `HIGH` (8.2) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-58226`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009285) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-150395`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91150395) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125939`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125939) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125940`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125940) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125941`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125941) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125943`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125943) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-23` | 1,164 | **1,119** | 15 | `███████████` |
| `2026-12-22` | 81 | **89** | 36 | `███████` |
| `2026-12-21` | 34 | **17** | 16 | `█████` |
| `2026-12-20` | 16 | **17** | 57 | `█████` |
| `2026-12-19` | 8 | **35** | 11 | `██████` |
| `2026-12-18` | 271 | **74** | 15 | `███████` |
| `2026-12-17` | 231 | **2,754** | 1,386 | `█████████████` |
| `2026-12-16` | 431 | **542** | 713 | `██████████` |
| `2026-12-15` | 594 | **345** | 24 | `██████████` |
| `2026-12-14` | 388 | **78** | 1 | `███████` |
| `2026-12-13` | 89 | **17,931** | 279 | `████████████████` |
| `2026-12-12` | 74 | **0** | 0 | `·` |
| `2026-12-11` | 274 | **0** | 3 | `·` |
| `2026-12-10` | 1,449 | **0** | 1 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **7,823** | `2026-12-23 22:11Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,263** | `2026-12-20 14:22Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,134** | `2026-12-13 21:10Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **876** | `2026-12-17 23:37Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **307** | `2026-12-17 22:49Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-17 23:28Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **281** | `2026-12-21 11:11Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-17 22:58Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **127** | `2026-12-19 05:22Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **115** | `2026-12-23 05:37Z` |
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
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-88821</code> (<code>EXPR-MEMCACHED-ZERO-DAY-ISOLATION</code>, verified <code>2026-12-23 11:56Z</code>)</summary>

- **Advisory:** `CVE-2026-88821` — CVE-2026-88821: In Eclipse Grizzly Memcached versions Vulnerability (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94012152](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012152) | **SHA-256:** `sha256:df9592be49316989f54a40088…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-88821`](https://exultia.tech/cve/cve-2026-88821)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (memcached) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (memcached) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (memcached) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (memcached) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |   1347ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 1347ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    715ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 715ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    609ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 609ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    726ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 726ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    600ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 600ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    750ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 750ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    796ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 796ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    867ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 867ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    661ms | [vm-alpine] (Alpine Linux v3.20) 5-step gate GATE:1:0:0:0:1 passed in 661ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    877ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 877ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    784ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 784ms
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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-158892</code> (<code>EXPR-NGINX-HTTP-HARDENING</code>, verified <code>2026-12-23 16:22Z</code>)</summary>

- **Advisory:** `CVE-2026-158892` — CVE-2026-158892 - Presenton 0.4.7-beta before 0.8.7-beta Path Traversal via nginx /static Alias (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00003536](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003536) | **SHA-256:** `sha256:5e58e74783a5ac2539583b25f…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-158892`](https://exultia.tech/cve/cve-2026-158892)
- **Sandbox Verdict:** `4 PASSED` · `0 FAILED` · `24 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (nginx) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (nginx) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (nginx) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (nginx) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:2:0:0:0:2     |  22748ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: nginx 1.18.0-6ubuntu14 -> 1.18.0-6ubuntu14.25, nginx-common 1.18.0-6ubuntu14 -> 1.18.0-6ubuntu14.25, nginx-core 1.18.0-6ubuntu14 -> 1.18.0-6ubuntu14...
[PASSED] vm-debian-12-pinned       | GATE:2:0:0:0:2     |   7897ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: nginx 1.22.1-9 -> 1.22.1-9+deb12u12, nginx-common 1.22.1-9 -> 1.22.1-9+deb12u12 | 5-step gate GATE:2:0:0:0:2 passed in 7897ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:2:0:0:0:2     |  14701ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: nginx 1.18.0-6ubuntu14 -> 1.18.0-6ubuntu14.25, nginx-common 1.18.0-6ubuntu14 -> 1.18.0-6ubuntu14.25, nginx-core 1.18.0-6ubuntu14 -> 1.18.0-6ubuntu14.25 | 5-step gat...
[PASSED] vm-almalinux-90-pinned    | GATE:2:0:0:0:2     |  32363ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: nginx 1.20.1-10.el9.alma -> 1.20.1-32.el9_9.2.alma.2 | 5-step gate GATE:2:0:0:0:2 passed in 32363ms
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    256ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    326ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    341ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    399ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1227ms | [vm-alpine] (Alpine Linux v3.20) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    348ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    489ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-53355</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-23 22:11Z</code>)</summary>

- **Advisory:** `CVE-2026-53355` — USN-9905-1: Linux kernel (Xilinx) vulnerabilities (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00003106](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003106) | **SHA-256:** `sha256:fcc3b10470b6809339766ab5f…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-53355`](https://exultia.tech/cve/cve-2026-53355)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `27 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  75206ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: linux-image-generic 5.15.0.25.27 -> 5.15.0.217.182, linux-libc-dev 5.15.0-25.25 -> 5.15.0-217.227 | sh -n OK; package check/upgrade verified in 7520...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |   1421ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |   1315ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |   1518ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |   1081ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    287ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |   1331ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1352ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   2687ms | [vm-alpine] (Alpine Linux v3.20) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   1174ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |   1288ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-106069</code> (<code>ABSTAIN-UNSUPPORTED-GENERIC</code>, verified <code>2026-12-21 05:22Z</code>)</summary>

- **Advisory:** `CVE-2026-106069` — Waiting on a Node.js Upgrade? Build a Stopgap with the Controls You Own (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-10-00000007](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000007) | **SHA-256:** `sha256:e71375632bcac0ec3d8abbe37…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-106069`](https://exultia.tech/cve/cve-2026-106069)
- **Sandbox Verdict:** `0 PASSED` · `24 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (nodejs) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (nodejs) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (nodejs) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (nodejs) is NOT_APPLICABLE on Windows.
[FAILED] vm-hyperv-ubuntu-2204-ga  | ABSTAINED          |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian-12-pinned       | ABSTAINED          |      0ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu-2204-pinned     | ABSTAINED          |      0ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-almalinux-90-pinned    | ABSTAINED          |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine-321-pinned      | ABSTAINED          |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu                 | ABSTAINED          |      0ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian                 | ABSTAINED          |      0ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-rocky                  | ABSTAINED          |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine                 | ABSTAINED          |      0ms | [vm-alpine] (Alpine Linux v3.20) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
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
