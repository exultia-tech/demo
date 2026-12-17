<!-- exultia-lab-fingerprint: f0f55c7b7d5c025d34185528d80ef4ad0260e9e9060ebe80b7a69431d42d53db -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-17 05:21Z`  
- **Latest Lab Verification (UTC):** `2026-12-16 19:29Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **37,045** total (`+1,903` last 7d / `+17,003` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (24,073 OS-scoped FBOMs; 12,972 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,906** verified across **899** distinct live-tested executable command signatures (309 rule families) (`+540` 24h / `+18,906` 7d / `+18,906` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **5,167** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **28 registered sandboxes** (24 always-on Linux + 4 supported Windows Server Hyper-V baselines) (including **9** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 4 supported Windows Server generations (2016, 2019, 2022 & 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #57](https://github.com/exultia-tech/demo/actions/runs/49835404448) (`2026-12-16 15:38Z`) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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
| `2026-12-16 19:29Z` | [`CVE-2019-20916`](https://exultia.tech/cve/cve-2019-20916) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001048)) | 🟠 `HIGH` (8.2) | USN-9852-1: pip vulnerabilities<br>`EXPR-PYTHON3-PIP-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (50772ms) |
| `2026-12-16 19:29Z` | [`CVE-2025-27221`](https://exultia.tech/cve/cve-2025-27221) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000049)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:4488: Moderate: ruby:3.1 security update<br>`EXPR-RUBYGEMS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (11729ms) |
| `2026-12-16 19:28Z` | [`CVE-2023-7250`](https://exultia.tech/cve/cve-2023-7250) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000042)) | 🟡 `MEDIUM` (6.1) | RLSA-2024:9185: Moderate: iperf3 security update<br>`EXPR-IPERF3-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (17392ms) |
| `2026-12-16 19:27Z` | [`CVE-2025-11468`](https://exultia.tech/cve/cve-2025-11468) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-01-93069451)) | 🟡 `MEDIUM` (6.1) | python3.11 (python3.11) Debian security update<br>`EXPR-PYTHON3-11-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (10246ms) |
| `2026-12-16 19:27Z` | [`CVE-2026-25075`](https://exultia.tech/cve/cve-2026-25075) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93132872)) | 🟡 `MEDIUM` (6.1) | strongswan (strongswan) Debian security update<br>`EXPR-STRONGSWAN-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (11822ms) |
| `2026-12-16 19:27Z` | [`CVE-2023-45290`](https://exultia.tech/cve/cve-2023-45290) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000037)) | 🟡 `MEDIUM` (6.1) | RLSA-2024:9135: Moderate: toolbox security update<br>`EXPR-TOOLBOX-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (110147ms) |
| `2026-12-16 19:25Z` | [`CVE-2022-4055`](https://exultia.tech/cve/cve-2022-4055) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000241)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:7672: Moderate: xdg-utils security update<br>`EXPR-XDG-UTILS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (17336ms) |
| `2026-12-16 19:24Z` | [`CVE-2025-8732`](https://exultia.tech/cve/cve-2025-8732) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-01-93069424)) | 🟡 `MEDIUM` (6.1) | libxml2 (libxml2) Debian security update<br>`EXPR-LIBXML2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (4801ms) |
| `2026-12-16 19:24Z` | [`CVE-2026-81893`](https://exultia.tech/cve/cve-2026-81893) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010118)) | 🟡 `MEDIUM` (6.1) | USN-9842-1: GDK-PixBuf vulnerability<br>`EXPR-GIR1-2-GDKPIXBUF-2-0-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **2/2** PASS (26 N/A) | `GATE:0:0:0:0:0` (89360ms) |
| `2026-12-16 19:23Z` | [`CVE-2025-23167`](https://exultia.tech/cve/cve-2025-23167) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000025)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:8468: Important: nodejs:20 security update<br>`EXPR-NODEJS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (12228ms) |
| `2026-12-16 19:23Z` | [`CVE-2023-41915`](https://exultia.tech/cve/cve-2023-41915) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-05-00000043)) | 🟡 `MEDIUM` (6.1) | RLSA-2024:2199: Important: pmix security update<br>`EXPR-PMIX-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (18176ms) |
| `2026-12-16 19:22Z` | [`CVE-2024-0450`](https://exultia.tech/cve/cve-2024-0450) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93058270)) | 🟡 `MEDIUM` (6.1) | pypy3 (pypy3) Debian security update<br>`EXPR-PYPY3-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (10477ms) |
| `2026-12-16 19:22Z` | [`CVE-2025-1244`](https://exultia.tech/cve/cve-2025-1244) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-05-00000035)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:1915: Important: emacs security update<br>`EXPR-EMACS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (4951ms) |
| `2026-12-16 19:19Z` | [`CVE-2026-107161`](https://exultia.tech/cve/cve-2026-107161) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93132844)) | 🟡 `MEDIUM` (6.1) | libsasl2-2 (cyrus-sasl2) Debian security update<br>`EXPR-LIBSASL2-2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **5/5** PASS (23 N/A) | `GATE:0:0:0:0:0` (4625ms) |
| `2026-12-16 19:19Z` | [`CVE-2025-0395`](https://exultia.tech/cve/cve-2025-0395) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000057)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:4244: Moderate: glibc security update<br>`EXPR-GLIBC-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:0:0:0:0:0` (9675ms) |
| `2026-12-16 19:18Z` | [`CVE-2023-46316`](https://exultia.tech/cve/cve-2023-46316) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-05-00000046)) | 🟡 `MEDIUM` (6.1) | RLSA-2024:2483: Moderate: traceroute security update<br>`EXPR-TRACEROUTE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (15828ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-16 19:29Z` | [`CVE-2019-20916`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001048) | `EXPR-PYTHON3-PIP-PACKAGE-UPGRADE` | `python` | `1/1` | `sha256:b12d91a7e6546e51…` |
| `2026-12-16 19:29Z` | [`CVE-2025-27221`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000049) | `EXPR-RUBYGEMS-PACKAGE-UPGRADE` | `ruby` | `1/1` | `sha256:e889e5485f1c73f4…` |
| `2026-12-16 19:28Z` | [`CVE-2023-7250`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000042) | `EXPR-IPERF3-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:1316b04066edee8a…` |
| `2026-12-16 19:27Z` | [`CVE-2025-11468`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-01-93069451) | `EXPR-PYTHON3-11-PACKAGE-UPGRADE` | `python` | `1/1` | `sha256:ade6feee079b1547…` |
| `2026-12-16 19:27Z` | [`CVE-2026-25075`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93132872) | `EXPR-STRONGSWAN-PACKAGE-UPGRADE` | `network` | `1/1` | `sha256:c401bc0299f5545e…` |
| `2026-12-16 19:27Z` | [`CVE-2023-45290`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000037) | `EXPR-TOOLBOX-PACKAGE-UPGRADE` | `docker` | `1/1` | `sha256:e5c3593d86fbf4cc…` |
| `2026-12-16 19:25Z` | [`CVE-2022-4055`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000241) | `EXPR-XDG-UTILS-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:5630112ba2e9db29…` |
| `2026-12-16 19:24Z` | [`CVE-2025-8732`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-01-93069424) | `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | `1/1` | `sha256:e0e0ab4b6617ec14…` |
| `2026-12-16 19:24Z` | [`CVE-2026-81893`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010118) | `EXPR-GIR1-2-GDKPIXBUF-2-0-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:4e906ec5828de426…` |
| `2026-12-16 19:23Z` | [`CVE-2025-23167`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000025) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `1/1` | `sha256:abab68633a330c71…` |
| `2026-12-16 19:23Z` | [`CVE-2023-41915`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-05-00000043) | `EXPR-PMIX-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:fc41abba19c105d0…` |
| `2026-12-16 19:22Z` | [`CVE-2024-0450`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93058270) | `EXPR-PYPY3-PACKAGE-UPGRADE` | `python` | `1/1` | `sha256:8de6c9a1da632ba5…` |
| `2026-12-16 19:22Z` | [`CVE-2025-1244`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-05-00000035) | `EXPR-EMACS-PACKAGE-UPGRADE` | `linux` | `3/3` | `sha256:38d0514f6d179804…` |
| `2026-12-16 19:19Z` | [`CVE-2026-107161`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93132844) | `EXPR-LIBSASL2-2-PACKAGE-UPGRADE` | `c/c++` | `5/5` | `sha256:b5881d81881ad879…` |
| `2026-12-16 19:19Z` | [`CVE-2025-0395`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000057) | `EXPR-GLIBC-PACKAGE-UPGRADE` | `glibc` | `24/24` | `sha256:44efb5dd940bff42…` |
| `2026-12-16 19:18Z` | [`CVE-2023-46316`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-05-00000046) | `EXPR-TRACEROUTE-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:3d2606952d3ec994…` |
| `2026-12-16 19:18Z` | [`CVE-2024-2313`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000044) | `EXPR-BPFTRACE-PACKAGE-UPGRADE` | `kernel` | `2/2` | `sha256:ae36a93e79907c95…` |
| `2026-12-16 19:17Z` | [`CVE-2024-32487`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93058260) | `EXPR-LESS-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:093ff9a2c2331b52…` |
| `2026-12-16 19:17Z` | [`CVE-2023-5992`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-05-00000044) | `EXPR-OPENSC-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:5483e9ae70206334…` |
| `2026-12-16 19:16Z` | [`CVE-2024-26462`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93058262) | `EXPR-LIBKRB5-3-PACKAGE-UPGRADE` | `linux` | `5/5` | `sha256:2082e6f8f41f1791…` |
| `2026-12-16 19:16Z` | [`CVE-2026-105712`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010056) | `EXPR-GNUPG2-SMIME-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:03cc333a2ace14f5…` |
| `2026-12-16 19:16Z` | [`CVE-2026-24476`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93132885) | `EXPR-SHAARLI-PACKAGE-UPGRADE` | `web` | `1/1` | `sha256:1cf6bb4ed8eb073d…` |
| `2026-12-16 19:16Z` | [`CVE-2023-47038`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-05-00000036) | `EXPR-PERL-PACKAGE-UPGRADE` | `linux` | `7/7` | `sha256:b3e20274b8f61dd5…` |
| `2026-12-16 19:15Z` | [`CVE-2026-24765`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93132874) | `EXPR-PHPUNIT-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:327ab59ff9100eaa…` |
| `2026-12-16 19:15Z` | [`CVE-2024-26306`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000043) | `EXPR-IPERF3-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:02bc5c0d78181a9f…` |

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
| `2026-12-17` | 86 | **0** | 13 | `·` |
| `2026-12-16` | 112 | **543** | 734 | `██████████` |
| `2026-12-15` | 254 | **345** | 24 | `██████████` |
| `2026-12-14` | 44 | **78** | 2 | `███████` |
| `2026-12-13` | 22 | **17,939** | 4,374 | `████████████████` |
| `2026-12-12` | 4 | **0** | 0 | `·` |
| `2026-12-11` | 68 | **1** | 2 | `█` |
| `2026-12-10` | 1,313 | **0** | 1 | `·` |
| `2026-12-09` | 514 | **0** | 17 | `·` |
| `2026-12-08` | 1,928 | **0** | 0 | `·` |
| `2026-12-07` | 478 | **0** | 0 | `·` |
| `2026-12-06` | 4,848 | **0** | 0 | `·` |
| `2026-12-05` | 214 | **0** | 0 | `·` |
| `2026-12-04` | 331 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,649** | `2026-12-16 18:41Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,254** | `2026-12-14 00:34Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,134** | `2026-12-13 21:10Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **856** | `2026-12-16 12:05Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **280** | `2026-12-16 12:26Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **243** | `2026-12-16 18:43Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **238** | `2026-12-16 13:54Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **114** | `2026-12-14 00:36Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **94** | `2026-12-14 00:34Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **79** | `2026-12-16 18:45Z` |
| `EXPR-ROUNDCUBE-PACKAGE-UPGRADE` | `roundcube` | **61** | `2026-12-13 21:28Z` |
| `EXPR-FIREFOX-PACKAGE-UPGRADE` | `firefox` | **60** | `2026-12-16 19:14Z` |
| `EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `thunderbird` | **58** | `2026-12-16 18:51Z` |
| `EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `mediawiki` | **52** | `2026-12-13 21:31Z` |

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
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-87875</code> (<code>EXPR-CUPS-DAEMON-ISOLATION</code>, verified <code>2026-12-16 13:21Z</code>)</summary>

- **Advisory:** `CVE-2026-87875` — cups (cups) Debian security update (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91087875](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91087875) | **SHA-256:** `sha256:d1dd4ed6a7c458ce0238700e6…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-87875`](https://exultia.tech/cve/cve-2026-87875)
- **Sandbox Verdict:** `2 PASSED` · `0 FAILED` · `26 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A:PKG_ABSENT     |   1272ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |   6765ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libcups2 2.4.2-3 -> 2.4.2-3+deb12u11 | 5-step gate GATE:1:0:0:0:1 passed in 6765ms
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |   1511ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |  37219ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: cups 2.3.3op2-13.el9_0.1 -> 2.3.3op2-42.el9_9, cups-filters 1.28.7-10.el9 -> 1.28.7-27.el9_8 | [staged historical baseline cups=2.3.3op2-13.el9_0.1] 5-step gate GATE:1:0:...
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    303ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    366ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    400ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    557ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1557ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    526ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    552ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2019-20916</code> (<code>EXPR-PYTHON3-PIP-PACKAGE-UPGRADE</code>, verified <code>2026-12-16 19:29Z</code>)</summary>

- **Advisory:** `CVE-2019-20916` — USN-9852-1: pip vulnerabilities (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00001048](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001048) | **SHA-256:** `sha256:b12d91a7e6546e51193027277…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2019-20916`](https://exultia.tech/cve/cve-2019-20916)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `27 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (python) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (python) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (python) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (python) is NOT_APPLICABLE on Windows.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A:PKG_ABSENT     |   1228ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian-12-pinned       | N/A                |      0ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — Fix (python) is NOT_APPLICABLE on debian.
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  50772ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: python3-pip 22.0.2+dfsg-1 -> 22.0.2+dfsg-1ubuntu0.7 | [staged historical baseline python3-pip=22.0.2+dfsg-1] sh -n OK; package check/upgrade verified in 50772ms (GA...
[N/A   ] vm-almalinux-90-pinned    | N/A                |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — Fix (python) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine-321-pinned      | N/A                |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — Fix (python) is NOT_APPLICABLE on alpine.
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    268ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A                |      0ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — Fix (python) is NOT_APPLICABLE on debian.
[N/A   ] vm-rocky                  | N/A                |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — Fix (python) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine                 | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — Fix (python) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse                   | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (python) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch                   | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (python) is NOT_APPLICABLE on arch.
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2025-38676</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-16 18:41Z</code>)</summary>

- **Advisory:** `CVE-2025-38676` — USN-9847-1: Linux kernel vulnerabilities (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94010054](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94010054) | **SHA-256:** `sha256:a2fcffcf731bf6d82fd302ea6…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2025-38676`](https://exultia.tech/cve/cve-2025-38676)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `27 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |   4844ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) sh -n OK; package check/upgrade verified in 4844ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... linux-i...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |    765ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |    802ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |    902ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    707ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    746ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    459ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    897ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1600ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    789ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    812ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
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
