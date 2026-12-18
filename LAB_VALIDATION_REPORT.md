<!-- exultia-lab-fingerprint: cdeebc6cf6196c24b99e86de5be03194d35a70be7afa6f5e2867b3f28c6e1ef7 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-18 06:16Z`  
- **Latest Lab Verification (UTC):** `2026-12-18 06:06Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **37,533** total (`+912` last 7d / `+16,896` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (24,163 OS-scoped FBOMs; 13,370 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **21,708** verified across **1,689** distinct live-tested executable command signatures (678 rule families) (`+2,805` 24h / `+21,707` 7d / `+21,708` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **2,455** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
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
| `2026-12-18 06:06Z` | [`CVE-2026-155439`](https://exultia.tech/cve/cve-2026-155439) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001855)) | 🟠 `HIGH` (8.2) | CVE-2026-155439 - In HAProxy 3.2 before 3.2.29, 3.3 before 3.3.20, 3<br>`EXPR-HAPROXY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (68926ms) |
| `2026-12-18 06:06Z` | [`CVE-2026-155440`](https://exultia.tech/cve/cve-2026-155440) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001856)) | 🟠 `HIGH` (8.2) | CVE-2026-155440 - In HAProxy 3.4 before 3.4.10 and 3.5 before 3.5.1,<br>`EXPR-HAPROXY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (68926ms) |
| `2026-12-18 05:22Z` | [`CVE-2026-77473`](https://exultia.tech/cve/cve-2026-77473) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007832)) | 🟠 `HIGH` (7.8) | USN-9760-1: AsyncSSH vulnerability<br>`EXPR-PYTHON3-ASYNCSSH-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (19016ms) |
| `2026-12-18 05:22Z` | [`CVE-2024-42283`](https://exultia.tech/cve/cve-2024-42283) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-11-00000043)) | 🟡 `MEDIUM` (6.1) | ALSA-2024:9605: Moderate: kernel security update<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (128348ms) |
| `2026-12-18 05:22Z` | [`CVE-2024-26643`](https://exultia.tech/cve/cve-2024-26643) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-05-00000024)) | 🟡 `MEDIUM` (6.1) | ALSA-2024:3306: Moderate: kernel security and bug fix update<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (128348ms) |
| `2026-12-18 03:13Z` | [`CVE-2026-139843`](https://exultia.tech/cve/cve-2026-139843) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010810)) | 🟡 `MEDIUM` (6.1) | USN-9884-1: Perl vulnerabilities<br>`EXPR-PERL-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **6/6** PASS (22 N/A) | `GATE:0:0:0:0:0` (13742ms) |
| `2026-12-18 03:13Z` | [`CVE-2026-151128`](https://exultia.tech/cve/cve-2026-151128) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010811)) | 🟡 `MEDIUM` (6.1) | USN-9884-1: Perl vulnerabilities<br>`EXPR-PERL-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **6/6** PASS (22 N/A) | `GATE:0:0:0:0:0` (13742ms) |
| `2026-12-18 03:07Z` | [`CVE-2022-32744`](https://exultia.tech/cve/cve-2022-32744) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010796)) | 🟡 `MEDIUM` (6.1) | USN-9885-1: Samba vulnerabilities<br>`EXPR-SAMBA-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (26959ms) |
| `2026-12-18 03:07Z` | [`CVE-2021-3671`](https://exultia.tech/cve/cve-2021-3671) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010797)) | 🟡 `MEDIUM` (6.1) | USN-9885-1: Samba vulnerabilities<br>`EXPR-SAMBA-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (26959ms) |
| `2026-12-17 23:40Z` | [`CVE-2026-109619`](https://exultia.tech/cve/cve-2026-109619) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000044)) | 🔴 `CRITICAL` (9.2) **KEV** | PHP2Shell: PHP session.upload_progress Multipart Heap Grooming Arbitrary Code…<br>`EXPR-PHP-RUNTIME-GUARD` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (6875ms) |
| `2026-12-17 23:39Z` | [`CVE-2026-95818`](https://exultia.tech/cve/cve-2026-95818) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00004080)) | 🟠 `HIGH` (8.2) | USN-9065-1: GNU C Library vulnerabilities<br>`EXPR-GLIBC-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:0:0:0:0:0` (12140ms) |
| `2026-12-17 23:38Z` | [`CVE-2020-22217`](https://exultia.tech/cve/cve-2020-22217) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001737)) | 🟠 `HIGH` (8.2) | USN-8951-1: c-ares vulnerabilities<br>`EXPR-LIBC-ARES2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:✅`<br>`Win: 4 N/A` | **6/6** PASS (22 N/A) | `GATE:0:0:0:0:0` (6450ms) |
| `2026-12-17 23:38Z` | [`CVE-2023-38545`](https://exultia.tech/cve/cve-2023-38545) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2023-10-00000002)) | 🔴 `CRITICAL` (9.8) **KEV** | libcurl SOCKS5 Hostname Resolution Heap Buffer Overflow<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅`<br>`Win: 4 N/A` | **21/21** PASS (7 N/A) | `GATE:0:0:0:0:0` (11446ms) |
| `2026-12-17 23:37Z` | [`CVE-2024-9680`](https://exultia.tech/cve/cve-2024-9680) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-10-00000004)) | 🔴 `CRITICAL` (9.8) **KEV** | Mozilla Firefox Use-After-Free Vulnerability<br>`EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (27281ms) |
| `2026-12-17 23:37Z` | [`CVE-2025-27363`](https://exultia.tech/cve/cve-2025-27363) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-05-00000011)) | 🟠 `HIGH` (8.8) **KEV** | FreeType Out-of-Bounds Write Vulnerability<br>`EXPR-LIBFREETYPE6-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (7027ms) |
| `2026-12-17 23:36Z` | [`CVE-2025-24813`](https://exultia.tech/cve/cve-2025-24813) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-04-00000010)) | 🟠 `HIGH` (8.8) **KEV** | Apache Tomcat Path Equivalence Vulnerability<br>`EXPR-TOMCAT10-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (22052ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-18 06:06Z` | [`CVE-2026-155439`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001855) | `EXPR-HAPROXY-PACKAGE-UPGRADE` | `network` | `4/4` | `sha256:156fcc044dbf7690…` |
| `2026-12-18 06:06Z` | [`CVE-2026-155440`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001856) | `EXPR-HAPROXY-PACKAGE-UPGRADE` | `network` | `4/4` | `sha256:f673363b2df945ce…` |
| `2026-12-18 05:22Z` | [`CVE-2026-77473`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007832) | `EXPR-PYTHON3-ASYNCSSH-PACKAGE-UPGRADE` | `python` | `1/1` | `sha256:c704e944ec25902d…` |
| `2026-12-18 05:22Z` | [`CVE-2024-42283`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-11-00000043) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:c083c4613eff3664…` |
| `2026-12-18 05:22Z` | [`CVE-2024-26643`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-05-00000024) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:19ded66ff09868d9…` |
| `2026-12-18 05:22Z` | [`CVE-2024-26642`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-05-00000023) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:ca4cee59ce966905…` |
| `2026-12-18 05:22Z` | [`CVE-2024-50262`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-12-00000046) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:dee6b0c2c027e2c9…` |
| `2026-12-18 05:22Z` | [`CVE-2024-50148`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-12-00000042) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:0b0bc80d1c22a78a…` |
| `2026-12-18 05:22Z` | [`CVE-2024-50142`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-12-00000041) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:cd4765bfe18e253e…` |
| `2026-12-18 05:22Z` | [`CVE-2026-72095`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010628) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:4a1796ea7a5bb04e…` |
| `2026-12-18 05:22Z` | [`CVE-2026-143638`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010627) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:46163ef4b6532e98…` |
| `2026-12-18 05:22Z` | [`CVE-2026-143567`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010626) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:2326aaca161b1f5f…` |
| `2026-12-18 05:22Z` | [`CVE-2026-143533`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010625) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:366aa708a2acdace…` |
| `2026-12-18 05:22Z` | [`CVE-2026-143514`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010624) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:f717de36acc39e5c…` |
| `2026-12-18 05:22Z` | [`CVE-2026-143511`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010623) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:a18cf00da60fff28…` |
| `2026-12-18 05:22Z` | [`CVE-2026-143332`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010622) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:3fe4f7681210946a…` |
| `2026-12-18 05:22Z` | [`CVE-2026-142903`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010621) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:bc9eaa599be08f37…` |
| `2026-12-18 05:22Z` | [`CVE-2026-139770`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010620) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6a2fedce4df74ccb…` |
| `2026-12-18 05:22Z` | [`CVE-2026-139479`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010619) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:25f86c67d54848ee…` |
| `2026-12-18 05:22Z` | [`CVE-2026-139400`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010618) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:cb98965d7e0edc01…` |
| `2026-12-18 05:22Z` | [`CVE-2026-139388`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010617) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:a9c8e708163ed2e4…` |
| `2026-12-18 05:22Z` | [`CVE-2026-139361`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010616) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:65707faa005d80bf…` |
| `2026-12-18 03:13Z` | [`CVE-2026-139843`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010810) | `EXPR-PERL-PACKAGE-UPGRADE` | `linux` | `6/6` | `sha256:7a74aaf9743f8e1f…` |
| `2026-12-18 03:13Z` | [`CVE-2026-151128`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010811) | `EXPR-PERL-PACKAGE-UPGRADE` | `linux` | `6/6` | `sha256:7bb4faaa0208d943…` |
| `2026-12-18 03:13Z` | [`CVE-2026-139845`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010812) | `EXPR-PERL-PACKAGE-UPGRADE` | `linux` | `6/6` | `sha256:32a250ed2846a746…` |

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
| `2026-12-18` | 124 | **46** | 12 | `██████` |
| `2026-12-17` | 35 | **2,759** | 1,411 | `█████████████` |
| `2026-12-16` | 115 | **542** | 713 | `██████████` |
| `2026-12-15` | 254 | **345** | 24 | `██████████` |
| `2026-12-14` | 39 | **78** | 1 | `███████` |
| `2026-12-13` | 22 | **17,937** | 274 | `████████████████` |
| `2026-12-12` | 50 | **0** | 0 | `·` |
| `2026-12-11` | 273 | **1** | 2 | `█` |
| `2026-12-10` | 1,448 | **0** | 1 | `·` |
| `2026-12-09` | 514 | **0** | 17 | `·` |
| `2026-12-08` | 1,928 | **0** | 0 | `·` |
| `2026-12-07` | 478 | **0** | 0 | `·` |
| `2026-12-06` | 4,848 | **0** | 0 | `·` |
| `2026-12-05` | 214 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,672** | `2026-12-18 05:22Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,254** | `2026-12-14 00:34Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,134** | `2026-12-13 21:10Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **876** | `2026-12-17 23:37Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **308** | `2026-12-17 22:49Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-17 23:28Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **240** | `2026-12-17 22:45Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-17 22:58Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **114** | `2026-12-14 00:36Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **101** | `2026-12-17 23:33Z` |
| `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `gstreamer1-0-plugins-bad` | **95** | `2026-12-17 23:02Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **94** | `2026-12-14 00:34Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **90** | `2026-12-17 23:28Z` |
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
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-105437</code> (<code>EXPR-GIT-PROTOCOL-LOCKDOWN</code>, verified <code>2026-12-17 23:17Z</code>)</summary>

- **Advisory:** `CVE-2026-105437` — Git security vulnerabilities announced (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00000586](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000586) | **SHA-256:** `sha256:b6c9a1d3df1c54c6e9a334c6f…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-105437`](https://exultia.tech/cve/cve-2026-105437)
- **Sandbox Verdict:** `23 PASSED` · `0 FAILED` · `5 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (git) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (git) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (git) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (git) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |  16539ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: git 1:2.34.1-1ubuntu1 -> 1:2.34.1-1ubuntu1.20, git-man 1:2.34.1-1ubuntu1 -> 1:2.34.1-1ubuntu1.20 | 5-step gate GATE:1:0:0:0:1 passed in 16539ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |  15508ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: git 1:2.39.2-1.1 -> 1:2.39.5-0+deb12u3, git-man 1:2.39.2-1.1 -> 1:2.39.5-0+deb12u3 | 5-step gate GATE:1:0:0:0:1 passed in 15508ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |  15969ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: git 1:2.34.1-1ubuntu1 -> 1:2.34.1-1ubuntu1.20, git-man 1:2.34.1-1ubuntu1 -> 1:2.34.1-1ubuntu1.20 | 5-step gate GATE:1:0:0:0:1 passed in 15969ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |  17559ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: git 2.31.1-2.el9.2 -> 2.52.1-1.el9_9, git-core 2.31.1-2.el9.2 -> 2.52.1-1.el9_9 | 5-step gate GATE:1:0:0:0:1 passed in 17559ms
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    334ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |  12257ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 12257ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |   7917ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 7917ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |   2433ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 2433ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |   5379ms | [vm-alpine] (Alpine Linux v3.20) 5-step gate GATE:1:0:0:0:1 passed in 5379ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |  17693ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 17693ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |   2733ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 2733ms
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
[N/A   ] vm-alpine                 | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20) N/A — Fix (windows) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse                   | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (windows) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch                   | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (windows) is NOT_APPLICABLE on arch.
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-155439</code> (<code>EXPR-HAPROXY-PACKAGE-UPGRADE</code>, verified <code>2026-12-18 06:06Z</code>)</summary>

- **Advisory:** `CVE-2026-155439` — CVE-2026-155439 - In HAProxy 3.2 before 3.2.29, 3.3 before 3.3.20, 3 (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00001855](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001855) | **SHA-256:** `sha256:156fcc044dbf76907d2804290…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-155439`](https://exultia.tech/cve/cve-2026-155439)
- **Sandbox Verdict:** `4 PASSED` · `0 FAILED` · `24 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (network) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (network) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (network) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (network) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  73444ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: haproxy 2.4.14-1ubuntu1 -> 2.4.30-0ubuntu0.22.04.4 | sh -n OK; package check/upgrade verified in 73444ms (GATE:0:0:0:0:0); Reading package lists......
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |  68926ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: haproxy 2.6.12-1 -> 2.6.12-1+deb12u4 | sh -n OK; package check/upgrade verified in 68926ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree......
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  44090ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: haproxy 2.4.14-1ubuntu1 -> 2.4.30-0ubuntu0.22.04.4 | sh -n OK; package check/upgrade verified in 44090ms (GATE:0:0:0:0:0); Reading package lists... Building depende...
[PASSED] vm-almalinux-90-pinned    | GATE:0:0:0:0:0     |  45694ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: haproxy 2.4.7-2.el9_0 -> 2.8.14-4.el9_9.1 | sh -n OK; package check/upgrade verified in 45694ms (GATE:0:0:0:0:0); AlmaLinux 9 - AppStream 14 MB/s | 19 MB 00:01 AlmaLinux...
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    296ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    318ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    375ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    479ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1413ms | [vm-alpine] (Alpine Linux v3.20) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    409ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    471ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2024-42283</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-18 05:22Z</code>)</summary>

- **Advisory:** `CVE-2024-42283` — ALSA-2024:9605: Moderate: kernel security update (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2024-11-00000043](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-11-00000043) | **SHA-256:** `sha256:c083c4613eff3664af92eaf64…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-42283`](https://exultia.tech/cve/cve-2024-42283)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `27 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     | 128348ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: linux-image-generic 5.15.0.25.27 -> 5.15.0.208.180, linux-libc-dev 5.15.0-25.25 -> 5.15.0-208.218 | sh -n OK; package check/upgrade verified in 1283...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |   1357ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |    977ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |   1469ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |   1235ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    563ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |   1059ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1365ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   2566ms | [vm-alpine] (Alpine Linux v3.20) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   1113ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |   1151ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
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
