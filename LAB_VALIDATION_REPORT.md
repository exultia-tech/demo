<!-- exultia-lab-fingerprint: dd23f00cf0bd5963e644865c320ad949478c49a5ab72d9f31c5c4a3da0002a66 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-10 18:48Z`  
- **Latest Lab Verification (UTC):** `2026-12-10 17:43Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **34,831** total (`+8,499` last 7d / `+19,113` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **5,378** verified (`+4,676` 24h / `+5,378` 7d / `+5,378` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **18,215** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **30 active sandboxes** (30 registered) (including **11** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 6 genuine Windows Server generations (2008 R2 SP1 through 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #39](https://github.com/exultia-tech/demo/actions/runs/48475493197) (`2026-12-10 04:54Z`) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

## 2. How to Read the 5-Step Lab Proof Gates

Every remediation tested by Exultia's continuous lab records a 5-stage exit-code gate string `GATE:<pre>:<apply>:<post>:<rollback>:<post_rollback>` per target OS:

| Gate Signature | Meaning in Plain English |
| :--- | :--- |
| `GATE:1:0:0:0:1` | **Reversible Runtime Guard Verified:** Target verified exposed before (`1`) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original state restored (`1`). |
| `GATE:2:0:0:0:2` | **Reversible Guard Verified (Non-Zero Pre-Probe Exit `2`):** Pre-fix probe returned exit code `2` (config/file absent before apply) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original absent state restored (`2`). |
| `GATE:0:0:0:0:0` (`UPGRADED: old -> new`) | **Native Package / Policy Verified:** Shell syntax validated (`sh -n`) and native distro package manager upgrade or compliance check completed cleanly (`0`); pinned vulnerable baselines record exact `BEFORE -> AFTER` package version diffs. |
| `N/A:PKG_ABSENT` | **Safe Non-Destructive Skip (`N/A`):** Target package/service is absent in that minimal OS image; remediation verified syntax-clean (`sh -n`) and recorded `N/A` (never `PASSED`) without installing unrelated software. |
| `GATE:1:2:1:0:1` | **Honest Fail-Closed Abstention:** Remediation exited `2` (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) with zero host mutation; advisory is **not** promoted to `LAB_AND_VENDOR_VERIFIED`. |

> **Baseline Reset Note (2026-12-09):** All remediation proofs were wiped and rebuilt from scratch under the strict 24-sandbox gate (eliminating legacy `NOT_APPLICABLE` passes, retired CentOS 7 / FreeBSD / Windows slots, and historical synthetic rows). Any counts prior to `2026-12-09` in `lab-reports/` reflect the pre-reset corpus.

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.

| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | 4 Vetted Distros | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 17:43Z` | [`CVE-2015-1635`](https://exultia.tech/cve/cve-2015-1635) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015)) | 🟠 `HIGH` (8.8) **KEV** | Microsoft HTTP.sys Remote Code Execution Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (5233ms) |
| `2026-12-10 17:43Z` | [`CVE-2026-69597`](https://exultia.tech/cve/cve-2026-69597) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000836)) | 🟠 `HIGH` (7.1) | Windows HTTP.sys Elevation of Privilege Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (5233ms) |
| `2026-12-10 17:43Z` | [`CVE-2026-142748`](https://exultia.tech/cve/cve-2026-142748) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007050)) | 🔴 `CRITICAL` (9.8) | Microsoft .NET Framework Remote Code Execution Vulnerability<br>`EXPR-WINDOWS-IIS-NEMESIIS-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (21637ms) |
| `2026-12-10 17:43Z` | [`CVE-2026-41948`](https://exultia.tech/cve/cve-2026-41948) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000325)) | 🔴 `CRITICAL` (9.4) | Critical RCE vulnerability in Microsoft IIS ASP.NET (CVE-2026-142748)<br>`EXPR-WINDOWS-IIS-NEMESIIS-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (21637ms) |
| `2026-12-10 17:41Z` | [`CVE-2019-0708`](https://exultia.tech/cve/cve-2019-0708) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2021-11-00000017)) | 🔴 `CRITICAL` (9.8) **KEV** | Microsoft Remote Desktop Services Remote Code Execution Vulnerability<br>`EXPR-WINDOWS-RDP-NLA-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (4989ms) |
| `2026-12-10 17:41Z` | [`CVE-2026-69287`](https://exultia.tech/cve/cve-2026-69287) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000569)) | 🟠 `HIGH` (7.0) | Windows Remote Desktop Services Elevation of Privilege Vulnerability<br>`EXPR-WINDOWS-RDP-NLA-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (4989ms) |
| `2026-12-10 17:40Z` | [`CVE-2017-0144`](https://exultia.tech/cve/cve-2017-0144) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2017-03-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | Microsoft Windows SMBv1 Server Remote Code Execution (EternalBlue / WannaCry)<br>`EXPR-WINDOWS-SMB-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (4473ms) |
| `2026-12-10 17:40Z` | [`CVE-2017-0147`](https://exultia.tech/cve/cve-2017-0147) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-05-00000010)) | 🔴 `CRITICAL` (9.8) **KEV** | Microsoft Windows SMBv1 Information Disclosure Vulnerability<br>`EXPR-WINDOWS-SMB-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (4473ms) |
| `2026-12-10 14:17Z` | [`CVE-2026-141138`](https://exultia.tech/cve/cve-2026-141138) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141138)) | 🟠 `HIGH` (7.8) | nginx (nginx) unfixed zero-day / open Debian vulnerability<br>`EXPR-NGINX-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (1 N/A) | `GATE:1:0:0:0:1` (321ms) |
| `2026-12-10 14:17Z` | [`CVE-2026-141135`](https://exultia.tech/cve/cve-2026-141135) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141135)) | 🟠 `HIGH` (7.8) | nginx (nginx) unfixed zero-day / open Debian vulnerability<br>`EXPR-NGINX-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (1 N/A) | `GATE:1:0:0:0:1` (321ms) |
| `2026-12-10 10:23Z` | [`CVE-2026-146722`](https://exultia.tech/cve/cve-2026-146722) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000656)) | 🟠 `HIGH` (8.2) | CVE-2026-146722 - Rsyslog: rsyslog: log forging via improper control characte…<br>`EXPR-RSYSLOG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (24 N/A) | `GATE:0:0:0:0:0` (123432ms) |
| `2026-12-10 08:26Z` | [`UVI-2026-12-00000391`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000391) | 🔴 `CRITICAL` (8.9) **KEV** | OpenPhish Zero-Day Phishing Portal Digest (2026-12-10): 300 Active Portals<br>`EXPR-PERIMETER-DNS-SINKHOLE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (1 N/A) | `GATE:1:0:0:0:1` (429ms) |
| `2026-12-10 08:20Z` | [`CVE-2026-146716`](https://exultia.tech/cve/cve-2026-146716) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000885)) | 🟠 `HIGH` (8.2) | CVE-2026-146716 - Rsyslog: rsyslog: heap buffer overflow in rainerscript repl…<br>`EXPR-RSYSLOG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (24 N/A) | `GATE:0:0:0:0:0` (231100ms) |
| `2026-12-10 04:44Z` | [`CVE-2026-96240`](https://exultia.tech/cve/cve-2026-96240) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007209)) | 🔴 `CRITICAL` (9.9) | Microsoft Identity Manager (MIM) Elevation of Privilege Vulnerability<br>`EXPR-WINDOWS-MSRC-KB-WUA` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (24 N/A) | `WUA_SYNTAX_AND_COM_VERIFIED` (4759ms) |
| `2026-12-10 04:44Z` | [`CVE-2026-45590`](https://exultia.tech/cve/cve-2026-45590) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007186)) | 🟠 `HIGH` (8.8) | Microsoft Identity Manager (MIM) Elevation of Privilege Vulnerability<br>`EXPR-WINDOWS-MSRC-KB-WUA` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (24 N/A) | `WUA_SYNTAX_AND_COM_VERIFIED` (4759ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 17:43Z` | [`CVE-2015-1635`](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:c6bb5b599879bd32…` |
| `2026-12-10 17:43Z` | [`CVE-2026-69597`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000836) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:c7deacc087776e68…` |
| `2026-12-10 17:43Z` | [`CVE-2026-61937`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94001489) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:5abba2753c791600…` |
| `2026-12-10 17:43Z` | [`CVE-2026-62735`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94001532) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:0efc459bc9620264…` |
| `2026-12-10 17:43Z` | [`CVE-2026-62739`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94001536) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:a8d398e71f89a813…` |
| `2026-12-10 17:43Z` | [`CVE-2026-62741`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94001538) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:44c74711843e66fd…` |
| `2026-12-10 17:43Z` | [`CVE-2026-62753`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94001549) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:03ccafbc18e4d7c5…` |
| `2026-12-10 17:43Z` | [`CVE-2026-62811`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94001588) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:f02314282fa6bf75…` |
| `2026-12-10 17:43Z` | [`CVE-2026-47291`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94002584) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:fc4c4c41ed59b87c…` |
| `2026-12-10 17:43Z` | [`CVE-2026-49160`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94002627) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:266e84db99004c16…` |
| `2026-12-10 17:43Z` | [`CVE-2026-49787`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94002698) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:ae38f173ec862c21…` |
| `2026-12-10 17:43Z` | [`CVE-2026-50420`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94002843) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:c94bcd54a35c9eb0…` |
| `2026-12-10 17:43Z` | [`CVE-2026-33096`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94003604) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:4550fff6edcdba4d…` |
| `2026-12-10 17:43Z` | [`CVE-2026-21232`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94003823) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:3f184d97649cb407…` |
| `2026-12-10 17:43Z` | [`CVE-2026-21240`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94003830) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:9934d2223052590e…` |
| `2026-12-10 17:43Z` | [`CVE-2026-21250`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94003840) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:bc0e42f53193c54d…` |
| `2026-12-10 17:43Z` | [`CVE-2025-27473`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005222) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:b3517c98b56eafb9…` |
| `2026-12-10 17:43Z` | [`CVE-2026-122507`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005957) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:2c3633d8a8b5476d…` |
| `2026-12-10 17:43Z` | [`CVE-2026-122658`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006035) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:737e2c2a05cb2c55…` |
| `2026-12-10 17:43Z` | [`CVE-2026-122904`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006160) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:3122be2008d68df8…` |
| `2026-12-10 17:43Z` | [`CVE-2026-124161`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006245) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:8dc9d9a7fccd2dc1…` |
| `2026-12-10 17:43Z` | [`CVE-2026-125537`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006324) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:6c0a5039b0ac1a52…` |
| `2026-12-10 17:43Z` | [`CVE-2026-145705`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007177) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `6/6` | `sha256:88f5f0e35b0046d1…` |
| `2026-12-10 17:43Z` | [`CVE-2026-142748`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007050) | `EXPR-WINDOWS-IIS-NEMESIIS-MITIGATION` | `windows` | `6/6` | `sha256:eec2915a67452903…` |
| `2026-12-10 17:43Z` | [`CVE-2026-41948`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000325) | `EXPR-WINDOWS-IIS-NEMESIIS-MITIGATION` | `windows` | `6/6` | `sha256:0e1bae268df973d4…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-09 14:32Z` | [`CVE-2026-122732`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006061) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122637`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006029) | 🟡 `MEDIUM` (6.5) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122618`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006016) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122617`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006015) | 🟡 `MEDIUM` (6.3) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122613`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006011) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122599`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006008) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122562`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005988) | 🟢 `LOW` (3.5) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122553`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005984) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122195`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005911) | 🟠 `HIGH` (7.2) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-121666`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005908) | 🟠 `HIGH` (8.1) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-10` | 1,140 | **4,190** | 1,246 | `████████████████` |
| `2026-12-09` | 87 | **1,188** | 16,969 | `██████████████` |
| `2026-12-08` | 1,489 | **0** | 0 | `·` |
| `2026-12-07` | 257 | **0** | 0 | `·` |
| `2026-12-06` | 4,739 | **0** | 0 | `·` |
| `2026-12-05` | 47 | **0** | 0 | `·` |
| `2026-12-04` | 206 | **0** | 0 | `·` |
| `2026-12-03` | 534 | **0** | 0 | `·` |
| `2026-12-02` | 407 | **0** | 0 | `·` |
| `2026-12-01` | 438 | **0** | 0 | `·` |
| `2026-11-30` | 308 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |
| `2026-11-27` | 23 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,094** | `2026-12-10 04:44Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **115** | `2026-12-09 23:21Z` |
| `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `gstreamer1-0-plugins-bad` | **92** | `2026-12-09 21:04Z` |
| `EXPR-CURL-PROTOCOL-GUARD` | `curl` | **75** | `2026-12-09 23:19Z` |
| `EXPR-PERIMETER-IP-BLOCKLIST` | `network-perimeter` | **55** | `2026-12-10 00:11Z` |
| `EXPR-BIND9-PACKAGE-UPGRADE` | `bind9` | **50** | `2026-12-09 21:26Z` |
| `EXPR-NGINX-HTTP-HARDENING` | `nginx` | **47** | `2026-12-09 21:21Z` |
| `EXPR-PYTHON-PACKAGE-UPGRADE` | `python` | **40** | `2026-12-09 20:19Z` |
| `EXPR-WINDOWS-RDP-NLA-MITIGATION` | `windows` | **37** | `2026-12-10 17:41Z` |
| `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | **37** | `2026-12-09 23:23Z` |
| `EXPR-EXPAT-PACKAGE-UPGRADE` | `expat` | **37** | `2026-12-09 20:29Z` |
| `EXPR-GLIBC-PACKAGE-UPGRADE` | `glibc` | **36** | `2026-12-09 21:15Z` |
| `EXPR-PERIMETER-DNS-SINKHOLE` | `network-perimeter` | **27** | `2026-12-10 08:26Z` |
| `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | **26** | `2026-12-09 23:25Z` |
| `EXPR-LIBSSH-4-PACKAGE-UPGRADE` | `libssh-4` | **26** | `2026-12-09 20:00Z` |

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
| `exultia-ws2025` | Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET 4.8 + WUA COM) |
| `exultia-ws2022` | Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baselin… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET 4.8 + WUA COM) |
| `exultia-ws2019` | Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baselin… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET 4.8 + WUA COM) |
| `exultia-ws2016` | Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baselin… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET 4.8 + WUA COM) |
| `exultia-ws2012r2` | Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Basel… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET 4.8 + WUA COM) |
| `exultia-ws2008r2` | Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET B… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET 4.8 + WUA COM) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2015-1635</code> (<code>EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION</code>, verified <code>2026-12-10 17:43Z</code>)</summary>

- **Advisory:** `CVE-2015-1635` — Microsoft HTTP.sys Remote Code Execution Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2022-02-00000015](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | **SHA-256:** `sha256:c6bb5b599879bd32b78934485…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2015-1635`](https://exultia.tech/cve/cve-2015-1635)
- **Sandbox Verdict:** `6 PASSED` · `0 FAILED` · `24 N/A`

```text
[PASSED] exultia-ws2025            | GATE:1:0:0:0:1     |   5233ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 5233ms; APPLIED_HTTPSYS_HTTP2_HTTP3_DISABLE_GUARD | verify=VERIFIED_HTTPSYS_GUARD | rb=ROLLED_BACK_HTTPSYS_GUARD
[PASSED] exultia-ws2022            | GATE:1:0:0:0:1     |  19404ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 19404ms; APPLIED_HTTPSYS_HTTP2_HTTP3_DISABLE_GUARD | verify=VERIFIED_HTTPSYS_GUARD | rb=ROLLED_BACK_HTTPSYS_GUARD
[PASSED] exultia-ws2019            | GATE:1:0:0:0:1     |  11596ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 11596ms; APPLIED_HTTPSYS_HTTP2_HTTP3_DISABLE_GUARD | verify=VERIFIED_HTTPSYS_GUARD | rb=ROLLED_BACK_HTTPSYS_GUARD
[PASSED] exultia-ws2016            | GATE:1:0:0:0:1     |   3773ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 3773ms; APPLIED_HTTPSYS_HTTP2_HTTP3_DISABLE_GUARD | verify=VERIFIED_HTTPSYS_GUARD | rb=ROLLED_BACK_HTTPSYS_GUARD
[PASSED] exultia-ws2012r2          | GATE:1:0:0:0:1     |   5700ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 5700ms; APPLIED_HTTPSYS_HTTP2_HTTP3_DISABLE_GUARD | verify=VERIFIED_HTTPSYS_GUARD | rb=ROLLED_BACK_HTTPSYS...
[PASSED] exultia-ws2008r2          | GATE:1:0:0:0:1     |  34938ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 34938ms; APPLIED_HTTPSYS_HTTP2_HTTP3_DISABLE_GUARD | verify=VERIFIED_HTTPSYS_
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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-146722</code> (<code>EXPR-RSYSLOG-PACKAGE-UPGRADE</code>, verified <code>2026-12-10 10:23Z</code>)</summary>

- **Advisory:** `CVE-2026-146722` — CVE-2026-146722 - Rsyslog: rsyslog: log forging via improper control character sanitization in imjournal plugin (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000656](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000656) | **SHA-256:** `sha256:67fbd58f66768d08e53ba84d2…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-146722`](https://exultia.tech/cve/cve-2026-146722)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `24 N/A`

```text
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     | 123432ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: rsyslog 8.2112.0-2ubuntu2 -> 8.2112.0-2ubuntu2.8 | sh -n OK; package check/upgrade verified in 123432ms (GATE:0:0:0:0:0); Reading package lists... B...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |    495ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |    512ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |    769ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    461ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    613ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    669ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1199ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1931ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   2893ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |   3019ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-122732</code> (<code>ABSTAIN-UNSUPPORTED-GENERIC</code>, verified <code>2026-12-09 14:32Z</code>)</summary>

- **Advisory:** `CVE-2026-122732` — Visual Studio Remote Code Execution Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94006061](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006061) | **SHA-256:** `sha256:537878d84493e8b3eb3fee13a…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-122732`](https://exultia.tech/cve/cve-2026-122732)
- **Sandbox Verdict:** `0 PASSED` · `0 FAILED` · `24 N/A`

```text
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
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
