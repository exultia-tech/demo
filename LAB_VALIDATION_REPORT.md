<!-- exultia-lab-fingerprint: 7ca2b9fa1ca8ddea946b747ac07afe57bdfea7bfb9d60ec07596a8bcb4e8f9d7 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-09 13:52Z`  
- **Latest Lab Verification (UTC):** `2026-12-08 21:57Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **33,389** total (`+7,256` last 7d / `+17,874` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **830** verified (`+12` 24h / `+51` 7d / `+578` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **19,145** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **24 active sandboxes** (24 registered) (including **5** pinned/full-kernel vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, and Alpine — including unpatched point-release Docker baselines & a full-kernel Hyper-V Ubuntu 22.04.0 GA VM reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #36](https://github.com/exultia-tech/demo/actions/runs/48225888181) (`2026-12-09 04:06Z`) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

## 2. How to Read the 5-Step Lab Proof Gates

Every remediation tested by Exultia's continuous lab records a 5-stage exit-code gate string `GATE:<pre>:<apply>:<post>:<rollback>:<post_rollback>` per target OS:

| Gate Signature | Meaning in Plain English |
| :--- | :--- |
| `GATE:1:0:0:0:1` | **Reversible Runtime Guard Verified:** Target verified exposed before (`1`) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original state restored (`1`). |
| `GATE:0:0:0:0:0` (`UPGRADED: old -> new`) | **Native Package / Policy Verified:** Shell syntax validated (`sh -n`) and native distro package manager upgrade or compliance check completed cleanly (`0`); pinned vulnerable baselines record exact `BEFORE -> AFTER` package version diffs. |
| `N/A:PKG_ABSENT` | **Safe Non-Destructive Skip (`N/A`):** Target package/service is absent in that minimal OS image; remediation verified syntax-clean (`sh -n`) and recorded `N/A` (never `PASSED`) without installing unrelated software. |
| `GATE:1:2:1:0:1` | **Honest Fail-Closed Abstention:** Remediation exited `2` (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) with zero host mutation; advisory is **not** promoted to `LAB_AND_VENDOR_VERIFIED`. |

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.

| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | 4 Vetted Distros | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-08 21:39Z` | [`CVE-2026-59417`](https://exultia.tech/cve/cve-2026-59417) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005780)) | 🔴 `CRITICAL` (9.1) | CVE-2026-59417: Applications using spring-ai-redis-semantic-cache with a Vuln…<br>`EXPR-REDIS-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:1:0:0:0:1` (612ms) |
| `2026-12-08 21:38Z` | [`CVE-2026-146712`](https://exultia.tech/cve/cve-2026-146712) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-94146712)) | 🟡 `MEDIUM` (6.1) | rsyslog: Templates with option.json, option.sql or option.stdsql<br>`EXPR-RSYSLOG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (23 N/A) | `GATE:0:0:0:0:0` (58611ms) |
| `2026-12-08 21:29Z` | [`UVI-2026-12-00000678`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000678) | 🟠 `HIGH` (8.2) **KEV** | Emerging Threats Compromised Host Digest (2026-12-08): 650 Host IPs<br>`EXPR-PERIMETER-IP-BLOCKLIST` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:1:0:0:0:1` (1124ms) |
| `2026-12-08 21:28Z` | [`UVI-2026-12-00000239`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000239) | 🔴 `CRITICAL` (8.9) **KEV** | OpenPhish Zero-Day Phishing Portal Digest (2026-12-08): 300 Active Portals<br>`EXPR-PERIMETER-DNS-SINKHOLE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:1:0:0:0:1` (422ms) |
| `2026-12-08 21:28Z` | [`UVI-2026-12-00000238`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000238) | 🔴 `CRITICAL` (8.9) | IPSum Multi-Blacklist Aggressor Digest (2026-12-08): 2,500 Host IPs (Max Scor…<br>`EXPR-PERIMETER-IP-BLOCKLIST` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:1:0:0:0:1` (1039ms) |
| `2026-12-08 20:42Z` | [`CVE-2026-100290`](https://exultia.tech/cve/cve-2026-100290) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91100290)) | 🟡 `MEDIUM` (6.1) | libc6 (glibc) Debian security update<br>`EXPR-GLIBC-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:0:0:0:0:0` (22449ms) |
| `2026-12-08 20:33Z` | [`CVE-2026-143951`](https://exultia.tech/cve/cve-2026-143951) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007238)) | 🟡 `MEDIUM` (6.1) | USN-9728-1: D-Bus vulnerabilities<br>`EXPR-DBUS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (22 N/A) | `GATE:0:0:0:0:0` (58796ms) |
| `2026-12-08 20:22Z` | [`CVE-2026-141596`](https://exultia.tech/cve/cve-2026-141596) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005545)) | 🟡 `MEDIUM` (6.1) | USN-9720-1: Expat vulnerabilities<br>`EXPR-EXPAT-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (18 N/A) | `GATE:0:0:0:0:0` (18081ms) |
| `2026-12-08 20:21Z` | [`CVE-2024-6409`](https://exultia.tech/cve/cve-2024-6409) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-07-00000022)) | 🟠 `HIGH` (7.0) | ALSA-2024:4457: Moderate: openssh security update<br>`EXPR-OPENSSH-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:0:0:0:0:0` (5951ms) |
| `2026-12-08 20:04Z` | [`CVE-2026-138296`](https://exultia.tech/cve/cve-2026-138296) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-94138296)) | 🟠 `HIGH` (7.8) | p7zip 16.02, p7zip-project 17.x and old 7-Zip: six memory-safety bugs<br>`EXPR-P7ZIP-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (23 N/A) | `GATE:0:0:0:0:0` (53014ms) |
| `2026-12-08 20:04Z` | [`CVE-2026-139947`](https://exultia.tech/cve/cve-2026-139947) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91139947)) | 🟡 `MEDIUM` (6.1) | p7zip (p7zip) Debian security update<br>`EXPR-P7ZIP-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (23 N/A) | `GATE:0:0:0:0:0` (53014ms) |
| `2026-12-07 23:36Z` | [`UVI-2026-12-00000190`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000190) | 🔴 `CRITICAL` (8.9) **KEV** | OpenPhish Zero-Day Phishing Portal Digest (2026-12-06): 300 Active Portals<br>`EXPR-PERIMETER-DNS-SINKHOLE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **19/19** PASS | `GATE:1:0:0:0:1` (413ms) |
| `2026-12-07 21:18Z` | [`CVE-2026-141595`](https://exultia.tech/cve/cve-2026-141595) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005546)) | 🟡 `MEDIUM` (6.1) | USN-9720-1: Expat vulnerabilities<br>`EXPR-EXPAT-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (15 N/A) | `GATE:0:0:0:0:0` (26075ms) |
| `2026-12-07 18:23Z` | [`CVE-2023-4641`](https://exultia.tech/cve/cve-2023-4641) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2023-01-92004641)) | 🟡 `MEDIUM` (6.1) | RLSA-2023:6632: Low: shadow-utils security and bug fix update<br>`EXPR-SHADOW-UTILS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **2/2** PASS (17 N/A) | `GATE:0:0:0:0:0` (15612ms) |
| `2026-12-06 00:13Z` | [`CVE-2026-120666`](https://exultia.tech/cve/cve-2026-120666) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120666)) | 🟡 `MEDIUM` (6.1) | openssl (openssl) Debian security update<br>`EXPR-OPENSSL-CRYPTO-POLICY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **19/19** PASS | `GATE:0:0:0:0:0` (41574ms) |
| `2026-12-05 16:18Z` | [`CVE-2026-145576`](https://exultia.tech/cve/cve-2026-145576) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000577)) | 🟠 `HIGH` (8.2) | CVE-2026-145576 - SQLite 3.23.0 before 3.53.2 Heap Buffer Over-Read via zipfi…<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **5/5** PASS (14 N/A) | `GATE:0:0:0:0:0` (18397ms) |
| `2026-12-05 16:18Z` | [`CVE-2026-145577`](https://exultia.tech/cve/cve-2026-145577) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000578)) | 🟠 `HIGH` (8.2) | CVE-2026-145577 - SQLite before 3.54.0 Authorizer Bypass via INSERT INTO SELE…<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **5/5** PASS (14 N/A) | `GATE:0:0:0:0:0` (18397ms) |
| `2026-12-04 06:15Z` | [`CVE-2026-88822`](https://exultia.tech/cve/cve-2026-88822) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91088822)) | 🟡 `MEDIUM` (6.1) | openssl (openssl) Debian security update<br>`EXPR-OPENSSL-CRYPTO-POLICY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **19/19** PASS | `GATE:0:0:0:0:0` (33585ms) |
| `2026-12-03 12:07Z` | [`CVE-2026-143399`](https://exultia.tech/cve/cve-2026-143399) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000413)) | 🟠 `HIGH` (8.2) | CVE-2026-143399 - udf: validate vat20->lengthHeader and VAT inode size in udf…<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-UDF` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **19/19** PASS | `GATE:1:0:0:0:1` (355ms) |
| `2026-12-03 02:43Z` | [`CVE-2026-65168`](https://exultia.tech/cve/cve-2026-65168) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000369)) | 🟠 `HIGH` (8.2) | USN-9215-1: Slurm vulnerabilities<br>`EXPR-SUDO-POLKIT-BOUNDARY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **19/19** PASS | `GATE:1:0:0:0:1` (13385ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-08 21:39Z` | [`CVE-2026-59417`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005780) | `EXPR-REDIS-ZERO-DAY-ISOLATION` | `redis` | `24/24` | `sha256:78b8629a6d3fb931…` |
| `2026-12-08 21:38Z` | [`CVE-2026-146712`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-94146712) | `EXPR-RSYSLOG-PACKAGE-UPGRADE` | `rsyslog` | `1/1` | `sha256:0071dec00bcdee77…` |
| `2026-12-08 21:29Z` | [`UVI-2026-12-00000678`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000678) | `EXPR-PERIMETER-IP-BLOCKLIST` | `network` | `24/24` | `sha256:6e9dab6021ffd579…` |
| `2026-12-08 21:28Z` | [`UVI-2026-12-00000239`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000239) | `EXPR-PERIMETER-DNS-SINKHOLE` | `dns` | `24/24` | `sha256:dec98c85c904c33e…` |
| `2026-12-08 21:28Z` | [`UVI-2026-12-00000238`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000238) | `EXPR-PERIMETER-IP-BLOCKLIST` | `network` | `24/24` | `sha256:a0a6ad5a13ca6a57…` |
| `2026-12-08 20:42Z` | [`CVE-2026-100290`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91100290) | `EXPR-GLIBC-PACKAGE-UPGRADE` | `glibc` | `24/24` | `sha256:a18e79e2f5025e04…` |
| `2026-12-08 20:33Z` | [`CVE-2026-143951`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007238) | `EXPR-DBUS-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:e79fbcf002ab61ac…` |
| `2026-12-08 20:22Z` | [`CVE-2026-141596`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005545) | `EXPR-EXPAT-PACKAGE-UPGRADE` | `expat` | `6/6` | `sha256:374fc0deac34a564…` |
| `2026-12-08 20:21Z` | [`CVE-2024-6409`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-07-00000022) | `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | `7/7` | `sha256:afe68d04b03d7432…` |
| `2026-12-08 20:04Z` | [`CVE-2026-138296`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-94138296) | `EXPR-P7ZIP-PACKAGE-UPGRADE` | `c/c++` | `1/1` | `sha256:859c28be8ccc4fff…` |
| `2026-12-08 20:04Z` | [`CVE-2026-139947`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91139947) | `EXPR-P7ZIP-PACKAGE-UPGRADE` | `c/c++` | `1/1` | `sha256:a468ccaea276d3e4…` |
| `2026-12-07 23:36Z` | [`UVI-2026-12-00000190`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000190) | `EXPR-PERIMETER-DNS-SINKHOLE` | `dns` | `19/19` | `sha256:4050e3ee78bfdc43…` |
| `2026-12-07 21:18Z` | [`CVE-2026-141595`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005546) | `EXPR-EXPAT-PACKAGE-UPGRADE` | `expat` | `4/4` | `sha256:e7f6e9ff891f2e8b…` |
| `2026-12-07 21:18Z` | [`CVE-2026-139881`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005547) | `EXPR-EXPAT-PACKAGE-UPGRADE` | `expat` | `4/4` | `sha256:f011c3ac249fb4f6…` |
| `2026-12-07 19:41Z` | [`UVI-2026-12-00000201`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000201) | `EXPR-PERIMETER-IP-BLOCKLIST` | `network` | `19/19` | `sha256:9a61da50cb30283e…` |
| `2026-12-07 18:23Z` | [`CVE-2023-4641`](https://exultia.tech/api/fbom?id=FBOM-UVI-2023-01-92004641) | `EXPR-SHADOW-UTILS-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:a9b0864b8ac21e27…` |
| `2026-12-07 01:56Z` | [`UVI-2026-12-94000227`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000227) | `EXPR-PERIMETER-DNS-SINKHOLE` | `dns` | `19/19` | `sha256:85fb31d371987582…` |
| `2026-12-07 01:56Z` | [`UVI-2026-12-00000655`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000655) | `EXPR-PERIMETER-IP-BLOCKLIST` | `network` | `19/19` | `sha256:2cfed54f2359d090…` |
| `2026-12-06 19:56Z` | [`UVI-2026-12-00000189`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000189) | `EXPR-PERIMETER-IP-BLOCKLIST` | `network` | `19/19` | `sha256:9108c59a3707b201…` |
| `2026-12-06 14:56Z` | [`UVI-2026-12-00000639`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000639) | `EXPR-PERIMETER-IP-BLOCKLIST` | `network` | `19/19` | `sha256:c766fec7ffe02f69…` |
| `2026-12-06 00:13Z` | [`CVE-2026-120666`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120666) | `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | `19/19` | `sha256:2262d77f09e81cbd…` |
| `2026-12-05 16:18Z` | [`CVE-2026-145576`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000577) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `5/5` | `sha256:357ebbed6d0ad300…` |
| `2026-12-05 16:18Z` | [`CVE-2026-145577`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000578) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `5/5` | `sha256:c0e3c07031c46ebf…` |
| `2026-12-05 00:46Z` | [`UVI-2026-12-00001871`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001871) | `EXPR-PERIMETER-IP-BLOCKLIST` | `network` | `19/19` | `sha256:b72f58e48c893b6d…` |
| `2026-12-05 00:46Z` | [`UVI-2026-12-00001872`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001872) | `EXPR-PERIMETER-DNS-SINKHOLE` | `dns` | `19/19` | `sha256:25356b6e072dcd70…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-08 21:48Z` | [`CVE-2026-135150`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00029938) | 🔴 `CRITICAL` (9.1) | `EXPR-NGINX-HTTP-HARDENING` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150 |
| `2026-12-08 21:48Z` | [`CVE-2026-135133`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030174) | 🟠 `HIGH` (8.2) | `EXPR-PHP-RUNTIME-GUARD` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135133 |
| `2026-12-08 21:48Z` | [`CVE-2026-136724`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030417) | 🟠 `HIGH` (8.2) | `EXPR-PHP-RUNTIME-GUARD` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-136724 |
| `2026-12-08 21:48Z` | [`CVE-2026-112788`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030454) | 🔴 `CRITICAL` (9.8) | `EXPR-CONTAINER-RUNTIME-ISOLATION` | `GATE:1:2:1:0:1` | UNSUPPORTED: Application dependency advisory CVE-2026-112788 requires manual application-level upgrade |
| `2026-12-08 21:48Z` | [`CVE-2026-137090`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030465) | 🔴 `CRITICAL` (9.8) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-137090 |
| `2026-12-08 21:48Z` | [`CVE-2026-137056`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030722) | 🟠 `HIGH` (8.2) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-137056 |
| `2026-12-08 21:48Z` | [`CVE-2026-81336`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00031033) | 🟠 `HIGH` (8.2) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-81336 |
| `2026-12-08 21:48Z` | [`UVI-2026-11-00031368`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00031368) | 🟠 `HIGH` (7.8) | `EXPR-PERIMETER-IP-BLOCKLIST` | `GATE:1:2:1:0:1` | INSUFFICIENT_EVIDENCE: No concrete IoC indicators embedded in digest UVI-2026-11-00031368 |
| `2026-12-08 21:34Z` | [`CVE-2026-62874`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000436) | 🔴 `CRITICAL` (10.0) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-07 02:47Z` | [`CVE-2026-21531`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94003861) | 🔴 `CRITICAL` (9.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-09` | 80 | **0** | 52 | `·` |
| `2026-12-08` | 1,481 | **12** | 298 | `███████` |
| `2026-12-07` | 240 | **7** | 1,045 | `██████` |
| `2026-12-06` | 4,739 | **3** | 36 | `████` |
| `2026-12-05` | 47 | **5** | 678 | `█████` |
| `2026-12-04` | 93 | **4** | 34 | `█████` |
| `2026-12-03` | 169 | **18** | 116 | `████████` |
| `2026-12-02` | 407 | **6** | 51 | `█████` |
| `2026-12-01` | 438 | **300** | 5,383 | `████████████████` |
| `2026-11-30` | 308 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |
| `2026-11-27` | 23 | **0** | 0 | `·` |
| `2026-11-26` | 62 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **154** | `2026-11-19` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **79** | `2026-12-06 00:13Z` |
| `EXPR-CURL-PROTOCOL-GUARD` | `curl` | **28** | `2026-12-01 16:13Z` |
| `EXPR-PERIMETER-IP-BLOCKLIST` | `network-perimeter` | **26** | `2026-12-08 21:29Z` |
| `NEURAL-EXECVE_PRIVILEGE_LOCKDOWN` | `runtime-policy` | **24** | `2026-11-18` |
| `EXPR-EXPAT-PACKAGE-UPGRADE` | `expat` | **22** | `2026-12-08 20:22Z` |
| `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `krb5-admin-server` | **19** | `2026-12-01 17:47Z` |
| `EXPR-KERNEL-MEMORY-BOUNDARY` | `linux-kernel` | **17** | `2026-11-13` |
| `EXPR-PERIMETER-DNS-SINKHOLE` | `network-perimeter` | **16** | `2026-12-08 21:28Z` |
| `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | **15** | `2026-12-05 16:18Z` |
| `EXPR-WINDOWS-SERVER-WUA-MITIGATION` | `windows` | **11** | `2026-11-23` |
| `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | **11** | `2026-12-08 20:21Z` |
| `EXPR-LIBSSH-4-PACKAGE-UPGRADE` | `libssh-4` | **11** | `2026-12-01 17:17Z` |
| `EXPR-GIT-PACKAGE-UPGRADE` | `git` | **11** | `2026-12-01 16:11Z` |
| `EXPR-VIM-TINY-PACKAGE-UPGRADE` | `vim-tiny` | **10** | `2026-12-01 17:18Z` |

---

## 6. Multi-OS Validation Lab Matrix

Pending Vantage FBOMs are tested across isolated Linux distribution sandboxes, pinned unpatched point-release baselines (ephemeral `--rm` containers for package upgrades), and a full-kernel Hyper-V Ubuntu 22.04.0 GA VM with deterministic snapshot reversion (plus the 4 vetted production distributions verified independently via GitHub Actions 9-Gate CI):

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
| `vm-debian-12-pinned` | Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |
| `vm-ubuntu-2204-pinned` | Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |
| `vm-almalinux-90-pinned` | AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline) | `dnf` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |
| `vm-alpine-321-pinned` | Alpine Linux 3.21.0 (Pinned Vulnerable Baseline) | `apk` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |
| `vm-hyperv-ubuntu-2204-ga` | Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-59417</code> (<code>EXPR-REDIS-ZERO-DAY-ISOLATION</code>, verified <code>2026-12-08 21:39Z</code>)</summary>

- **Advisory:** `CVE-2026-59417` — CVE-2026-59417: Applications using spring-ai-redis-semantic-cache with a Vulnerability (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94005780](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005780) | **SHA-256:** `sha256:78b8629a6d3fb93163a3e6507…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-59417`](https://exultia.tech/cve/cve-2026-59417)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `0 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |    741ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 741ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    503ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 503ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    483ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 483ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    492ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 492ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    313ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 313ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    612ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 612ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    542ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 542ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    624ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 624ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    506ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 506ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    668ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 668ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    632ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 632ms
[PASSED] vm-ubuntu-2204            | GATE:1:0:0:0:1     |    508ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) 5-step gate GATE:1:0:0:0:1 passed in 508ms
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-146712</code> (<code>EXPR-RSYSLOG-PACKAGE-UPGRADE</code>, verified <code>2026-12-08 21:38Z</code>)</summary>

- **Advisory:** `CVE-2026-146712` — rsyslog: Templates with option.json, option.sql or option.stdsql (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-94146712](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-94146712) | **SHA-256:** `sha256:0071dec00bcdee779be3d51e6…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-146712`](https://exultia.tech/cve/cve-2026-146712)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `23 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  58611ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: rsyslog 8.2112.0-2ubuntu2 -> 8.2112.0-2ubuntu2.7 | sh -n OK; package check/upgrade verified in 58611ms (GATE:0:0:0:0:0); Reading package lists... Bu...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |  32836ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |  31935ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |  28689ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |  30592ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |   6083ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |   2994ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   2380ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   4797ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |  19100ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |   1276ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-143399</code> (<code>EXPR-KERNEL-MODPROBE-BLACKLIST-UDF</code>, verified <code>2026-12-03 12:07Z</code>)</summary>

- **Advisory:** `CVE-2026-143399` — CVE-2026-143399 - udf: validate vat20->lengthHeader and VAT inode size in udf_load_vat() (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000413](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000413) | **SHA-256:** `sha256:fa6cb5ee1670dac239e4c12f9…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-143399`](https://exultia.tech/cve/cve-2026-143399)
- **Sandbox Verdict:** `19 PASSED` · `0 FAILED` · `0 N/A`

```text
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    355ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 355ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    348ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 348ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    431ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 431ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    358ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 358ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    463ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 463ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    460ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 460ms
[PASSED] vm-ubuntu-2204            | GATE:1:0:0:0:1     |    334ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) 5-step gate GATE:1:0:0:0:1 passed in 334ms
[PASSED] vm-ubuntu-2004            | GATE:1:0:0:0:1     |    360ms | [vm-ubuntu-2004] (Ubuntu 20.04 LTS (Focal Fossa)) 5-step gate GATE:1:0:0:0:1 passed in 360ms
[PASSED] vm-ubuntu-1804            | GATE:1:0:0:0:1     |    290ms | [vm-ubuntu-1804] (Ubuntu 18.04 LTS (Bionic Beaver)) 5-step gate GATE:1:0:0:0:1 passed in 290ms
[PASSED] vm-debian-11              | GATE:1:0:0:0:1     |    366ms | [vm-debian-11] (Debian GNU/Linux 11 (Bullseye)) 5-step gate GATE:1:0:0:0:1 passed in 366ms
[PASSED] vm-debian-10              | GATE:1:0:0:0:1     |    302ms | [vm-debian-10] (Debian GNU/Linux 10 (Buster)) 5-step gate GATE:1:0:0:0:1 passed in 302ms
[PASSED] vm-debian-9               | GATE:1:0:0:0:1     |    325ms | [vm-debian-9] (Debian GNU/Linux 9 (Stretch)) 5-step gate GATE:1:0:0:0:1 passed in 325ms
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-135150</code> (<code>EXPR-NGINX-HTTP-HARDENING</code>, verified <code>2026-12-08 21:48Z</code>)</summary>

- **Advisory:** `CVE-2026-135150` — CVE-2026-135150: Eclipse Foundation Eclipse Ditto (CWE-290: Authentication Bypass by Spoofing) (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00029938](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00029938) | **SHA-256:** `sha256:fb939a876123ae0a084cd3bb4…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-135150`](https://exultia.tech/cve/cve-2026-135150)
- **Sandbox Verdict:** `0 PASSED` · `24 FAILED` · `0 N/A`

```text
[FAILED] vm-hyperv-ubuntu-2204-ga  | GATE:1:2:1:0:1     |    560ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-debian-12-pinned       | GATE:1:2:1:0:1     |    341ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-ubuntu-2204-pinned     | GATE:1:2:1:0:1     |    365ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-almalinux-90-pinned    | GATE:1:2:1:0:1     |    414ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-alpine-321-pinned      | GATE:1:2:1:0:1     |    325ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-ubuntu                 | GATE:1:2:1:0:1     |    344ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-debian                 | GATE:1:2:1:0:1     |    334ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-rocky                  | GATE:1:2:1:0:1     |    441ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-alpine                 | GATE:1:2:1:0:1     |    291ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-suse                   | GATE:1:2:1:0:1     |    487ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-arch                   | GATE:1:2:1:0:1     |    447ms | [vm-arch] (Arch Linux Rolling) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-ubuntu-2204            | GATE:1:2:1:0:1     |    418ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
```

</details>

---

## 8. Independently Spot-Check Any Entry (Zero Trust Required)

Don't take a committed Markdown file at face value — every number above can be checked directly against live `https://exultia.tech` APIs or reproduced on your own Linux machine in under 60 seconds:

```bash
# 1. Fetch this exact live lab validation dataset directly from exultia.tech
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'

# 2. Inspect any individual Fix Bill of Materials (FBOM-1.0) proof record
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005780' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
