<!-- exultia-lab-fingerprint: 4a3ebc86df84900616db3dcd9bee343e10b6ca347b2c7f51639be30ddb1bfc54 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-16 05:03Z`  
- **Latest Lab Verification (UTC):** `2026-12-16 01:44Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **36,362** total (`+1,736` last 7d / `+16,604` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (23,961 OS-scoped FBOMs; 12,401 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,396** verified across **715** distinct live-tested executable command signatures (168 rule families) (`+351` 24h / `+18,396` 7d / `+18,396` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **5,565** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **28 registered sandboxes** (24 always-on Linux + 4 supported Windows Server Hyper-V baselines) (including **9** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 4 supported Windows Server generations (2016, 2019, 2022 & 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ⚠️ **FAILURE** — [Run #54](https://github.com/exultia-tech/demo/actions/runs/49727022296) (`2026-12-16 05:30Z`) (last pass: [#53](https://github.com/exultia-tech/demo/actions/runs/49540488708)) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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
| `2026-12-16 01:44Z` | [`CVE-2026-16599`](https://exultia.tech/cve/cve-2026-16599) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001687)) | 🟠 `HIGH` (8.2) | USN-9811-1: Wget vulnerabilities<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (9744ms) |
| `2026-12-16 00:33Z` | [`CVE-2026-149857`](https://exultia.tech/cve/cve-2026-149857) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001440)) | 🟠 `HIGH` (8.2) | CVE-2026-149857 - Cookie::Jar versions before 0.5.0 for Perl allow SQL and co…<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **9/9** PASS (19 N/A) | `GATE:0:0:0:0:0` (12763ms) |
| `2026-12-16 00:33Z` | [`CVE-2026-149859`](https://exultia.tech/cve/cve-2026-149859) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001442)) | 🟠 `HIGH` (8.2) | CVE-2026-149859 - Cookie::Jar versions before 0.5.0 for Perl import a cookie…<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **9/9** PASS (19 N/A) | `GATE:0:0:0:0:0` (12763ms) |
| `2026-12-15 23:34Z` | [`CVE-2025-29481`](https://exultia.tech/cve/cve-2025-29481) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009691)) | 🟡 `MEDIUM` (6.1) | USN-9808-1: LibBPF vulnerability<br>`EXPR-LIBBPF1-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (8353ms) |
| `2026-12-15 23:32Z` | [`CVE-2026-73681`](https://exultia.tech/cve/cve-2026-73681) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001492)) | 🟠 `HIGH` (8.2) | CVE-2026-73681 - FFmpeg before 8.1.3 Information Disclosure via LCL/ZLIB Deco…<br>`EXPR-COMPRESSION-BROTLI-GUARD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **20/20** PASS (8 N/A) | `GATE:0:0:0:0:0` (12310ms) |
| `2026-12-15 21:18Z` | [`CVE-2026-152646`](https://exultia.tech/cve/cve-2026-152646) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91152646)) | 🟠 `HIGH` (7.8) | avahi-daemon (avahi) unfixed zero-day / open Debian vulnerability<br>`EXPR-AVAHI-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (660ms) |
| `2026-12-15 21:17Z` | [`CVE-2026-150246`](https://exultia.tech/cve/cve-2026-150246) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-94150246)) | 🟡 `MEDIUM` (6.1) | CVE-2026-150246: LPE via AccountsService and shadow-utils - Prefix<br>`EXPR-PASSWD-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **5/5** PASS (23 N/A) | `GATE:0:0:0:0:0` (8668ms) |
| `2026-12-15 19:22Z` | [`CVE-2026-147407`](https://exultia.tech/cve/cve-2026-147407) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001255)) | 🟠 `HIGH` (8.2) | CVE-2026-147407 - Io.netty/netty-handler: netty: trustmanager(file/inputstrea…<br>`EXPR-OPENSSL-CRYPTO-POLICY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:0:0:0:0:0` (11595ms) |
| `2026-12-15 19:22Z` | [`UVI-2026-12-94000152`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000152) | 🟡 `MEDIUM` (6.1) | rsyslog: omusrmsg: local users can make rsyslogd overwrite files as root<br>`EXPR-RSYSLOG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (8304ms) |
| `2026-12-15 18:42Z` | [`CVE-2025-48708`](https://exultia.tech/cve/cve-2025-48708) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-06-00000037)) | 🟢 `LOW` (3.7) | AVG-2883: Arch Linux ghostscript information disclosure<br>`EXPR-GHOSTSCRIPT-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (23214ms) |
| `2026-12-15 18:41Z` | [`CVE-2026-123095`](https://exultia.tech/cve/cve-2026-123095) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004203)) | 🟠 `HIGH` (7.8) | USN-9455-1: mpv vulnerabilities<br>`EXPR-MPV-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (79417ms) |
| `2026-12-15 18:35Z` | [`CVE-2026-42171`](https://exultia.tech/cve/cve-2026-42171) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004192)) | 🟠 `HIGH` (7.8) | USN-9516-1: NSIS vulnerabilities<br>`EXPR-NSIS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (17004ms) |
| `2026-12-15 18:35Z` | [`CVE-2025-43715`](https://exultia.tech/cve/cve-2025-43715) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004193)) | 🟠 `HIGH` (8.1) | USN-9516-1: NSIS vulnerabilities<br>`EXPR-NSIS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (17004ms) |
| `2026-12-15 18:33Z` | [`CVE-2024-6383`](https://exultia.tech/cve/cve-2024-6383) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004198)) | 🟠 `HIGH` (7.8) | USN-9487-1: libbson-xs-perl vulnerabilities<br>`EXPR-LIBBSON-XS-PERL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (21589ms) |
| `2026-12-15 18:33Z` | [`CVE-2025-0755`](https://exultia.tech/cve/cve-2025-0755) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004199)) | 🟠 `HIGH` (7.8) | USN-9487-1: libbson-xs-perl vulnerabilities<br>`EXPR-LIBBSON-XS-PERL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (21589ms) |
| `2026-12-15 18:24Z` | [`CVE-2024-1488`](https://exultia.tech/cve/cve-2024-1488) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-04-00000017)) | 🟠 `HIGH` (7.8) | ALSA-2024:1750: Important: unbound security update<br>`EXPR-PYTHON3-UNBOUND-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (20918ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-16 01:44Z` | [`CVE-2026-16599`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001687) | `EXPR-CURL-PROTOCOL-GUARD` | `curl` | `4/4` | `sha256:151acede47bfd4d2…` |
| `2026-12-16 00:33Z` | [`CVE-2026-149857`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001440) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `9/9` | `sha256:069ff1106d5e30d9…` |
| `2026-12-16 00:33Z` | [`CVE-2026-149859`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001442) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `9/9` | `sha256:f7d735d82cc05593…` |
| `2026-12-16 00:33Z` | [`CVE-2026-149863`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001446) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `9/9` | `sha256:7a9ff15f1c44e4b5…` |
| `2026-12-15 23:34Z` | [`CVE-2025-29481`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009691) | `EXPR-LIBBPF1-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:0d6d65e64684bdee…` |
| `2026-12-15 23:32Z` | [`CVE-2026-73681`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001492) | `EXPR-COMPRESSION-BROTLI-GUARD` | `compression` | `20/20` | `sha256:8bc8ad37ece958f6…` |
| `2026-12-15 21:18Z` | [`CVE-2026-152646`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91152646) | `EXPR-AVAHI-ZERO-DAY-ISOLATION` | `linux` | `24/24` | `sha256:61640c52fb0c0d15…` |
| `2026-12-15 21:17Z` | [`CVE-2026-150246`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-94150246) | `EXPR-PASSWD-PACKAGE-UPGRADE` | `linux` | `5/5` | `sha256:55a8d6bd358ee056…` |
| `2026-12-15 19:22Z` | [`CVE-2026-147407`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001255) | `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | `24/24` | `sha256:504aa5318d56227d…` |
| `2026-12-15 19:22Z` | [`UVI-2026-12-94000152`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000152) | `EXPR-RSYSLOG-PACKAGE-UPGRADE` | `rsyslog` | `4/4` | `sha256:f8229de7a4ee4adf…` |
| `2026-12-15 18:42Z` | [`CVE-2025-48708`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-06-00000037) | `EXPR-GHOSTSCRIPT-PACKAGE-UPGRADE` | `linux` | `3/3` | `sha256:b4c0e2d42b13b832…` |
| `2026-12-15 18:41Z` | [`CVE-2026-123095`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004203) | `EXPR-MPV-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:db772b1a770f4011…` |
| `2026-12-15 18:35Z` | [`CVE-2026-42171`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004192) | `EXPR-NSIS-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:286833c5746e8e4b…` |
| `2026-12-15 18:35Z` | [`CVE-2025-43715`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004193) | `EXPR-NSIS-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:fded8b8277139330…` |
| `2026-12-15 18:33Z` | [`CVE-2024-6383`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004198) | `EXPR-LIBBSON-XS-PERL-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:3f058566a281a993…` |
| `2026-12-15 18:33Z` | [`CVE-2025-0755`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004199) | `EXPR-LIBBSON-XS-PERL-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:36ac516f4046d7b4…` |
| `2026-12-15 18:33Z` | [`CVE-2024-6381`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94004200) | `EXPR-LIBBSON-XS-PERL-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:d85320913fc82f48…` |
| `2026-12-15 18:24Z` | [`CVE-2024-1488`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-04-00000017) | `EXPR-PYTHON3-UNBOUND-PACKAGE-UPGRADE` | `python` | `1/1` | `sha256:c2a5ac69524bb14b…` |
| `2026-12-15 18:23Z` | [`CVE-2024-28102`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-04-00000048) | `EXPR-PYTHON3-JWCRYPTO-PACKAGE-UPGRADE` | `python` | `1/1` | `sha256:74a166592de0f73d…` |
| `2026-12-15 18:22Z` | [`CVE-2024-2905`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-06-00000018) | `EXPR-RPM-OSTREE-LIBS-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:b6d5ad8d7254affe…` |
| `2026-12-15 18:22Z` | [`CVE-2024-6472`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000072) | `EXPR-AUTOCORR-PL-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:1e9807efeff22d26…` |
| `2026-12-15 18:22Z` | [`CVE-2024-39331`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-09-00000026) | `EXPR-EMACS-LUCID-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:66e5071f51934ed1…` |
| `2026-12-15 18:21Z` | [`CVE-2024-3019`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-04-00000051) | `EXPR-PCP-PMDA-ZSWAP-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:da3b6d2b43d84e56…` |
| `2026-12-15 18:20Z` | [`CVE-2024-28176`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-06-00000019) | `EXPR-CONTAINER-RUNTIME-ISOLATION` | `docker` | `4/4` | `sha256:2431cce0ef026618…` |
| `2026-12-15 18:18Z` | [`CVE-2024-1481`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-04-00000028) | `EXPR-IPA-SELINUX-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:f56657cfec665796…` |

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
| `2026-12-16` | 85 | **4** | 1 | `███` |
| `2026-12-15` | 248 | **347** | 34 | `██████████` |
| `2026-12-14` | 44 | **79** | 23 | `███████` |
| `2026-12-13` | 22 | **17,965** | 5,487 | `████████████████` |
| `2026-12-12` | 4 | **0** | 0 | `·` |
| `2026-12-11` | 68 | **1** | 2 | `█` |
| `2026-12-10` | 1,088 | **0** | 1 | `·` |
| `2026-12-09` | 177 | **0** | 17 | `·` |
| `2026-12-08` | 1,928 | **0** | 0 | `·` |
| `2026-12-07` | 478 | **0** | 0 | `·` |
| `2026-12-06` | 4,848 | **0** | 0 | `·` |
| `2026-12-05` | 214 | **0** | 0 | `·` |
| `2026-12-04` | 331 | **0** | 0 | `·` |
| `2026-12-03` | 531 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,666** | `2026-12-15 14:53Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,255** | `2026-12-14 00:34Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,134** | `2026-12-13 21:10Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **836** | `2026-12-13 21:39Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **258** | `2026-12-13 21:20Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **236** | `2026-12-15 15:26Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **230** | `2026-12-15 17:38Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **114** | `2026-12-14 00:36Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **94** | `2026-12-14 00:34Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **72** | `2026-12-13 21:27Z` |
| `EXPR-ROUNDCUBE-PACKAGE-UPGRADE` | `roundcube` | **61** | `2026-12-13 21:28Z` |
| `EXPR-FIREFOX-PACKAGE-UPGRADE` | `firefox` | **59** | `2026-12-13 21:29Z` |
| `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `mediawiki` | **52** | `2026-12-13 21:31Z` |
| `EXPR-BIND9-PACKAGE-UPGRADE` | `bind9` | **50** | `2026-12-14 00:35Z` |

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
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-152646</code> (<code>EXPR-AVAHI-ZERO-DAY-ISOLATION</code>, verified <code>2026-12-15 21:18Z</code>)</summary>

- **Advisory:** `CVE-2026-152646` — avahi-daemon (avahi) unfixed zero-day / open Debian vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91152646](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91152646) | **SHA-256:** `sha256:61640c52fb0c0d154660422e7…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-152646`](https://exultia.tech/cve/cve-2026-152646)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |    547ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 547ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    600ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 600ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    577ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 577ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    669ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 669ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    459ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 459ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    660ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 660ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    603ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 603ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |   1027ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 1027ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    656ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 656ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    655ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 655ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    884ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 884ms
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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-16599</code> (<code>EXPR-CURL-PROTOCOL-GUARD</code>, verified <code>2026-12-16 01:44Z</code>)</summary>

- **Advisory:** `CVE-2026-16599` — USN-9811-1: Wget vulnerabilities (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00001687](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001687) | **SHA-256:** `sha256:151acede47bfd4d2a1c118ce7…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-16599`](https://exultia.tech/cve/cve-2026-16599)
- **Sandbox Verdict:** `4 PASSED` · `0 FAILED` · `24 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  39688ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: wget 1.21.2-2ubuntu1 -> 1.21.2-2ubuntu1.5 | sh -n OK; package check/upgrade verified in 39688ms (GATE:0:0:0:0:0); Reading package lists... Building...
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |   9744ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: wget 1.21.3-1+b2 -> 1.21.3-1+deb12u1 | sh -n OK; package check/upgrade verified in 9744ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... R...
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  13772ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: wget 1.21.2-2ubuntu1 -> 1.21.2-2ubuntu1.5 | sh -n OK; package check/upgrade verified in 13772ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree....
[PASSED] vm-almalinux-90-pinned    | GATE:0:0:0:0:0     |  13703ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: wget 1.21.1-7.el9 -> 1.21.1-11.el9_8 | sh -n OK; package check/upgrade verified in 13703ms (GATE:0:0:0:0:0); AlmaLinux 9 - AppStream 26 MB/s | 18 MB 00:00 AlmaLinux 9 - B...
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    245ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    306ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    298ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    476ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1505ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    407ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    467ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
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
