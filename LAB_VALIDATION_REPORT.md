<!-- exultia-lab-fingerprint: 4e9fb6b7d3658c7be56fd9cb828d1fe3d1e86379a2337da2136af13f75690062 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-10 19:26Z`  
- **Latest Lab Verification (UTC):** `2026-12-10 18:58Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **34,834** total (`+8,502` last 7d / `+19,116` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **5,294** verified (`+4,478` 24h / `+5,294` 7d / `+5,294` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **18,302** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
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
| `2026-12-10 18:58Z` | [`UVI-2026-12-94000105`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000105) | 🟡 `MEDIUM` (6.1) | rsyslog: imfile: local users can crash rsyslogd through followed<br>`EXPR-RSYSLOG-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (3955ms) |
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
| `2026-12-10 18:58Z` | [`UVI-2026-12-94000105`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000105) | `EXPR-RSYSLOG-ZERO-DAY-HARDENING` | `rsyslog` | `24/24` | `sha256:b6181bd74b1dab40…` |
| `2026-12-10 14:17Z` | [`CVE-2026-141138`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141138) | `EXPR-NGINX-ZERO-DAY-HARDENING` | `nginx` | `24/24` | `sha256:f793f8fddc9795ee…` |
| `2026-12-10 14:17Z` | [`CVE-2026-141135`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141135) | `EXPR-NGINX-ZERO-DAY-HARDENING` | `nginx` | `24/24` | `sha256:018df01aacfabdfd…` |
| `2026-12-10 14:17Z` | [`CVE-2026-141133`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141133) | `EXPR-NGINX-ZERO-DAY-HARDENING` | `nginx` | `24/24` | `sha256:dc9834959b5a7cbc…` |
| `2026-12-10 14:17Z` | [`CVE-2026-141132`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141132) | `EXPR-NGINX-ZERO-DAY-HARDENING` | `nginx` | `24/24` | `sha256:f4b2db8a0e4fdf07…` |
| `2026-12-10 14:17Z` | [`CVE-2026-141128`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141128) | `EXPR-NGINX-ZERO-DAY-HARDENING` | `nginx` | `24/24` | `sha256:1d3b47df9ee653c5…` |
| `2026-12-10 14:17Z` | [`CVE-2026-137663`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91137663) | `EXPR-NGINX-ZERO-DAY-HARDENING` | `nginx` | `24/24` | `sha256:88ff03b34debf5d1…` |
| `2026-12-10 11:46Z` | [`CVE-2026-144468`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007999) | `EXPR-NGINX-ZERO-DAY-HARDENING` | `nginx` | `24/24` | `sha256:690b2c8b9420e057…` |
| `2026-12-10 10:23Z` | [`CVE-2026-146722`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000656) | `EXPR-RSYSLOG-PACKAGE-UPGRADE` | `rsyslog` | `1/1` | `sha256:67fbd58f66768d08…` |
| `2026-12-10 08:26Z` | [`UVI-2026-12-00000391`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000391) | `EXPR-PERIMETER-DNS-SINKHOLE` | `dns` | `24/24` | `sha256:df7407524114a5af…` |
| `2026-12-10 08:20Z` | [`CVE-2026-146716`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000885) | `EXPR-RSYSLOG-PACKAGE-UPGRADE` | `rsyslog` | `1/1` | `sha256:30977c40751db47f…` |
| `2026-12-10 04:44Z` | [`CVE-2026-96240`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007209) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:6adb6ea7df2692fd…` |
| `2026-12-10 04:44Z` | [`CVE-2026-45590`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007186) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:79c8949bf223fff9…` |
| `2026-12-10 04:44Z` | [`CVE-2026-45493`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007185) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:48b9753ddec4f84a…` |
| `2026-12-10 04:44Z` | [`CVE-2026-44816`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007183) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:49805cbc2ea8376f…` |
| `2026-12-10 04:44Z` | [`CVE-2026-96221`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007208) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:2324e2704732b6bc…` |
| `2026-12-10 04:44Z` | [`CVE-2026-145296`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007127) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:87b97097ce27a19b…` |
| `2026-12-10 04:44Z` | [`CVE-2026-144373`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007086) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:71ae5e460ef87fcf…` |
| `2026-12-10 04:44Z` | [`CVE-2026-128258`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006464) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:d18deade2939754d…` |
| `2026-12-10 04:44Z` | [`CVE-2026-122779`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006092) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:0e10df63d34358d8…` |
| `2026-12-10 04:44Z` | [`CVE-2026-96170`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007207) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:b027e5daed76f5dd…` |
| `2026-12-10 04:44Z` | [`CVE-2026-142739`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007042) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:ccf0abbbdd96745b…` |
| `2026-12-10 04:44Z` | [`CVE-2026-124092`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006210) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:68e4f927a5bff0b9…` |
| `2026-12-10 04:44Z` | [`CVE-2026-122208`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005920) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:9674ebe30d928095…` |
| `2026-12-10 04:44Z` | [`CVE-2026-95967`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007206) | `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | `1/1` | `sha256:34243deb3af7c0ab…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 19:25Z` | [`CVE-2015-1635`](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | 🟠 `HIGH` (8.8) | `ABSTAIN-WINDOWS-WUA-MANUAL` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122732`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006061) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122637`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006029) | 🟡 `MEDIUM` (6.5) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122618`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006016) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122617`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006015) | 🟡 `MEDIUM` (6.3) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122613`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006011) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122599`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006008) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122562`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005988) | 🟢 `LOW` (3.5) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122553`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005984) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122195`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005911) | 🟠 `HIGH` (7.2) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-10` | 1,143 | **4,106** | 1,333 | `████████████████` |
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
| `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | **37** | `2026-12-09 23:23Z` |
| `EXPR-EXPAT-PACKAGE-UPGRADE` | `expat` | **37** | `2026-12-09 20:29Z` |
| `EXPR-GLIBC-PACKAGE-UPGRADE` | `glibc` | **36** | `2026-12-09 21:15Z` |
| `EXPR-PERIMETER-DNS-SINKHOLE` | `network-perimeter` | **27** | `2026-12-10 08:26Z` |
| `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | **26** | `2026-12-09 23:25Z` |
| `EXPR-LIBSSH-4-PACKAGE-UPGRADE` | `libssh-4` | **26** | `2026-12-09 20:00Z` |
| `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | **21** | `2026-12-09 23:19Z` |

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
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>UVI-2026-12-94000105</code> (<code>EXPR-RSYSLOG-ZERO-DAY-HARDENING</code>, verified <code>2026-12-10 18:58Z</code>)</summary>

- **Advisory:** `UVI-2026-12-94000105` — rsyslog: imfile: local users can crash rsyslogd through followed (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94000105](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000105) | **SHA-256:** `sha256:b6181bd74b1dab404d671b5f2…`
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `6 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |   2157ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 2157ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |   1709ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 1709ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |   1281ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 1281ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |   1796ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 1796ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    430ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 430ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |   3955ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 3955ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |   5000ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 5000ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |   4422ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 4422ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |   1425ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 1425ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |   4427ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 4427ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |   4796ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 4796ms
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
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2015-1635</code> (<code>ABSTAIN-WINDOWS-WUA-MANUAL</code>, verified <code>2026-12-10 19:25Z</code>)</summary>

- **Advisory:** `CVE-2015-1635` — Microsoft HTTP.sys Remote Code Execution Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2022-02-00000015](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | **SHA-256:** `sha256:8e305e869d5f35a34167c58c0…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2015-1635`](https://exultia.tech/cve/cve-2015-1635)
- **Sandbox Verdict:** `0 PASSED` · `3 FAILED` · `27 N/A`

```text
[FAILED] exultia-ws2025            | ABSTAINED          |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2022            | ABSTAINED          |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2019            | ABSTAINED          |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on Windows.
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
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000105' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
