<!-- exultia-lab-fingerprint: 55568a99fe3922ed596b93d8d7bf4c86a1f3ad83c41c6457d6f36c5f90d52751 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-22 12:42Z`  
- **Latest Lab Verification (UTC):** `2026-12-22 12:37Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **38,696** total (`+1,119` last 7d / `+14,891` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (24,359 OS-scoped FBOMs; 14,337 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **21,820** verified across **1,692** distinct live-tested executable command signatures (681 rule families) (`+28` 24h / `+3,811` 7d / `+21,820` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **2,539** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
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
| `2026-12-22 12:37Z` | [`CVE-2019-25788`](https://exultia.tech/cve/cve-2019-25788) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000047)) | 🔴 `CRITICAL` (9.8) | CVE-2019-25788 - wiki-plugin-datalog 0.1.0 before 0.1.6 OS Command Injection…<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅`<br>`Win: 4 N/A` | **21/21** PASS (7 N/A) | `GATE:0:0:0:0:0` (10088ms) |
| `2026-12-22 12:36Z` | [`CVE-2026-157031`](https://exultia.tech/cve/cve-2026-157031) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000112)) | 🔴 `CRITICAL` (9.8) | CVE-2026-157031: joeferner redis-commander (CWE-306: Missing Authentication f…<br>`EXPR-REDIS-COMMAND-LOCKDOWN` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (7498ms) |
| `2026-12-22 12:36Z` | [`CVE-2026-145459`](https://exultia.tech/cve/cve-2026-145459) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001428)) | 🟠 `HIGH` (8.2) | CVE-2026-145459 - Apple iOS and iPadOS SQLite Database Arbitrary Code Executi…<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **9/9** PASS (19 N/A) | `GATE:0:0:0:0:0` (7889ms) |
| `2026-12-22 12:36Z` | [`CVE-2026-154740`](https://exultia.tech/cve/cve-2026-154740) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011541)) | 🟠 `HIGH` (7.8) | RHSA-2026:120213: sqlite: sqlite: Arbitrary code execution via heap buffer ov…<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **9/9** PASS (19 N/A) | `GATE:0:0:0:0:0` (7889ms) |
| `2026-12-22 12:35Z` | [`CVE-2026-137067`](https://exultia.tech/cve/cve-2026-137067) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011768)) | 🟡 `MEDIUM` (6.1) | ALSA-2026:117416: Moderate: libxml2 security update<br>`EXPR-LIBXML2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (1618ms) |
| `2026-12-22 12:35Z` | [`CVE-2026-137068`](https://exultia.tech/cve/cve-2026-137068) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011769)) | 🟡 `MEDIUM` (6.1) | ALSA-2026:117416: Moderate: libxml2 security update<br>`EXPR-LIBXML2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (1618ms) |
| `2026-12-22 12:34Z` | [`CVE-2026-151341`](https://exultia.tech/cve/cve-2026-151341) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151341)) | 🟡 `MEDIUM` (6.1) | mediawiki (mediawiki) Debian security update<br>`EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (53891ms) |
| `2026-12-22 12:34Z` | [`CVE-2026-151333`](https://exultia.tech/cve/cve-2026-151333) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151333)) | 🟡 `MEDIUM` (6.1) | mediawiki (mediawiki) Debian security update<br>`EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (53891ms) |
| `2026-12-21 18:25Z` | [`CVE-2026-99998`](https://exultia.tech/cve/cve-2026-99998) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001828)) | 🟠 `HIGH` (8.2) | CVE-2026-99998 - HID: magicmouse: Prevent out-of-bounds (OOB) read during DOU…<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (85230ms) |
| `2026-12-21 11:11Z` | [`CVE-2026-156405`](https://exultia.tech/cve/cve-2026-156405) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001741)) | 🟠 `HIGH` (8.2) | CVE-2026-156405 - FFmpeg through 9.1 Heap Buffer Overflow via afir Filter Par…<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (11614ms) |
| `2026-12-21 11:11Z` | [`CVE-2026-156414`](https://exultia.tech/cve/cve-2026-156414) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001750)) | 🟠 `HIGH` (8.2) | CVE-2026-156414 - FFmpeg 5.0 through 9.1 Heap Out-of-Bounds Access via morpho…<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (11614ms) |
| `2026-12-21 04:10Z` | [`CVE-2026-156314`](https://exultia.tech/cve/cve-2026-156314) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156314)) | 🟠 `HIGH` (7.8) | proftpd-core (proftpd-dfsg) unfixed zero-day / open Debian vulnerability<br>`EXPR-FTPD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (1182ms) |
| `2026-12-21 04:10Z` | [`CVE-2026-156312`](https://exultia.tech/cve/cve-2026-156312) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156312)) | 🟠 `HIGH` (7.8) | proftpd-core (proftpd-dfsg) unfixed zero-day / open Debian vulnerability<br>`EXPR-FTPD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (1182ms) |
| `2026-12-20 20:05Z` | [`CVE-2026-93424`](https://exultia.tech/cve/cve-2026-93424) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91093424)) | 🟡 `MEDIUM` (6.1) | fastnetmon (fastnetmon) Debian security update<br>`EXPR-FASTNETMON-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (22542ms) |
| `2026-12-20 20:05Z` | [`CVE-2026-92698`](https://exultia.tech/cve/cve-2026-92698) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91092698)) | 🟡 `MEDIUM` (6.1) | fastnetmon (fastnetmon) Debian security update<br>`EXPR-FASTNETMON-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (22542ms) |
| `2026-12-20 14:22Z` | [`CVE-2026-155257`](https://exultia.tech/cve/cve-2026-155257) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91155257)) | 🟡 `MEDIUM` (6.1) | chromium (chromium) Debian security update<br>`EXPR-CHROMIUM-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (60587ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-22 12:37Z` | [`CVE-2019-25788`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000047) | `EXPR-CURL-PROTOCOL-GUARD` | `curl` | `21/21` | `sha256:707d60a821c7b3fe…` |
| `2026-12-22 12:36Z` | [`CVE-2026-157031`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000112) | `EXPR-REDIS-COMMAND-LOCKDOWN` | `redis` | `4/4` | `sha256:abfad4328e95c537…` |
| `2026-12-22 12:36Z` | [`CVE-2026-145459`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001428) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `9/9` | `sha256:e4e21f0477ced30b…` |
| `2026-12-22 12:36Z` | [`CVE-2026-154740`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011541) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `9/9` | `sha256:fa9b8760044dd17b…` |
| `2026-12-22 12:35Z` | [`CVE-2026-137067`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011768) | `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | `3/3` | `sha256:534762198ba74d3d…` |
| `2026-12-22 12:35Z` | [`CVE-2026-137068`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011769) | `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | `3/3` | `sha256:019a2452fa2f6694…` |
| `2026-12-22 12:35Z` | [`CVE-2026-137072`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011770) | `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | `3/3` | `sha256:86f766e052ac49d9…` |
| `2026-12-22 12:35Z` | [`CVE-2026-137073`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011771) | `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | `3/3` | `sha256:3f1208fa783da608…` |
| `2026-12-22 12:35Z` | [`CVE-2026-137075`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011772) | `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | `3/3` | `sha256:aeb66c9b3f7593be…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151341`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151341) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:cf14b1db903829b2…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151333`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151333) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:56b1d3fe8e2da813…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151323`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151323) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:514598b27cae3f7c…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151292`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151292) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:ad61101d040691cb…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151291`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151291) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:b3e9627e804854ff…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151289`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151289) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:b105449d8f809050…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151288`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151288) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:587b1a4f375d495a…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151286`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151286) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:1145d8f35b56639e…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151285`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151285) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:6518fa08fb9228ed…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151280`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151280) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:daab6c58e90c528f…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151279`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151279) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:04194aceb5ea0d79…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151278`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151278) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:fa9a168bfabd79c4…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151277`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151277) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:ced046668bb7db8d…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151275`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151275) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:a20d5cbf74c253f0…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151274`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151274) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:998ab8538831daaa…` |
| `2026-12-22 12:34Z` | [`CVE-2026-151265`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151265) | `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:312bd165f96b62c1…` |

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
| `2026-12-22` | 97 | **27** | 16 | `█████` |
| `2026-12-21` | 24 | **17** | 16 | `█████` |
| `2026-12-20` | 16 | **17** | 57 | `█████` |
| `2026-12-19` | 9 | **35** | 11 | `██████` |
| `2026-12-18` | 269 | **74** | 15 | `███████` |
| `2026-12-17` | 42 | **2,754** | 1,386 | `█████████████` |
| `2026-12-16` | 121 | **542** | 713 | `██████████` |
| `2026-12-15` | 541 | **345** | 24 | `██████████` |
| `2026-12-14` | 388 | **78** | 1 | `███████` |
| `2026-12-13` | 89 | **17,931** | 279 | `████████████████` |
| `2026-12-12` | 74 | **0** | 0 | `·` |
| `2026-12-11` | 274 | **0** | 3 | `·` |
| `2026-12-10` | 1,449 | **0** | 1 | `·` |
| `2026-12-09` | 514 | **0** | 17 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,674** | `2026-12-21 18:25Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,263** | `2026-12-20 14:22Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,134** | `2026-12-13 21:10Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **876** | `2026-12-17 23:37Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **307** | `2026-12-17 22:49Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-17 23:28Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **281** | `2026-12-21 11:11Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-17 22:58Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **127** | `2026-12-19 05:22Z` |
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
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-156314</code> (<code>EXPR-FTPD-ZERO-DAY-ISOLATION</code>, verified <code>2026-12-21 04:10Z</code>)</summary>

- **Advisory:** `CVE-2026-156314` — proftpd-core (proftpd-dfsg) unfixed zero-day / open Debian vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91156314](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156314) | **SHA-256:** `sha256:b21c9600c3ea3887ca896d652…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-156314`](https://exultia.tech/cve/cve-2026-156314)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |    712ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 712ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    774ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 774ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    779ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 779ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    847ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 847ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    626ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 626ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |   1182ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 1182ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    730ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 730ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |   1458ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 1458ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    968ms | [vm-alpine] (Alpine Linux v3.20) 5-step gate GATE:1:0:0:0:1 passed in 968ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |   1302ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 1302ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |   1264ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 1264ms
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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2019-25788</code> (<code>EXPR-CURL-PROTOCOL-GUARD</code>, verified <code>2026-12-22 12:37Z</code>)</summary>

- **Advisory:** `CVE-2019-25788` — CVE-2019-25788 - wiki-plugin-datalog 0.1.0 before 0.1.6 OS Command Injection via /plugin/datalog/curl (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000047](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000047) | **SHA-256:** `sha256:707d60a821c7b3fe9fb7779ad…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2019-25788`](https://exultia.tech/cve/cve-2019-25788)
- **Sandbox Verdict:** `21 PASSED` · `0 FAILED` · `7 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (curl) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  14584ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: curl 7.81.0-1 -> 7.81.0-1ubuntu1.32, libcurl4 7.81.0-1 -> 7.81.0-1ubuntu1.32 | sh -n OK; package check/upgrade verified in 14584ms (GATE:0:0:0:0:0);...
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |   8199ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: curl 7.88.1-10 -> 7.88.1-10+deb12u15, libcurl4 7.88.1-10 -> 7.88.1-10+deb12u15 | sh -n OK; package check/upgrade verified in 8199ms (GATE:0:0:0:0:0); Reading pack...
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  13329ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: curl 7.81.0-1 -> 7.81.0-1ubuntu1.32, libcurl4 7.81.0-1 -> 7.81.0-1ubuntu1.32 | sh -n OK; package check/upgrade verified in 13329ms (GATE:0:0:0:0:0); Reading package...
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |   9564ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (not available in AlmaLinux 9.0 vault baseline) (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    494ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-ubuntu                 | GATE:0:0:0:0:0     |  10088ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) sh -n OK; package check/upgrade verified in 10088ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... curl is already the newest version (8.5.0-2ubuntu10.17). l
[PASSED] vm-debian                 | GATE:0:0:0:0:0     |   5372ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) sh -n OK; package check/upgrade verified in 5372ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... curl is already the newest version (7.88.1-10+deb12u15). l
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    780ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-alpine                 | GATE:0:0:0:0:0     |   7060ms | [vm-alpine] (Alpine Linux v3.20) sh -n OK; package check/upgrade verified in 7060ms (GATE:0:0:0:0:0); fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/main/x86_64/APKINDEX.tar.gz fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/community/x8
[PASSED] vm-suse                   | GATE:0:0:0:0:0     |  11558ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) sh -n OK; package check/upgrade verified in 11558ms (GATE:0:0:0:0:0); Loading repository data... Warning: Repository 'Update repository of openSUSE Backports' metadata expired since 2026-07-10 11:19:15...
[PASSED] vm-arch                   | GATE:0:0:0:0:0     |   1728ms | [vm-arch] (Arch Linux Rolling) sh -n OK; package check/upgrade verified in 1728ms (GATE:0:0:0:0:0); :: Synchronizing package databases... core downloading... extra downloading... warning: curl-8.24.0-1 is up to date -- reinstalling resolv
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-99998</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-21 18:25Z</code>)</summary>

- **Advisory:** `CVE-2026-99998` — CVE-2026-99998 - HID: magicmouse: Prevent out-of-bounds (OOB) read during DOUBLE_REPORT_ID (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00001828](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001828) | **SHA-256:** `sha256:52a88c9d0389366380c85ae0e…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-99998`](https://exultia.tech/cve/cve-2026-99998)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `27 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  85230ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: linux-image-generic 5.15.0.25.27 -> 5.15.0.208.180, linux-libc-dev 5.15.0-25.25 -> 5.15.0-208.218 | sh -n OK; package check/upgrade verified in 8523...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |    873ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |    912ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |   1160ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    778ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    708ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    995ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1248ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   2093ms | [vm-alpine] (Alpine Linux v3.20) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   1121ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |   1679ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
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
