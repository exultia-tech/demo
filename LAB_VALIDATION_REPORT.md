<!-- exultia-lab-fingerprint: 8b6b54e72e6621cdb5da9dc1ff5535dbc752ddc5e5512af5449696d0687cd750 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-10 02:58Z`  
- **Latest Lab Verification (UTC):** `2026-12-10 02:51Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **33,423** total (`+7,106` last 7d / `+17,720` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **1,190** verified (`+1,190` 24h / `+1,190` 7d / `+1,190` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **21,280** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **25 active sandboxes** (25 registered) (including **5** pinned/full-kernel vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, and Alpine — including unpatched point-release Docker baselines & a full-kernel Hyper-V Ubuntu 22.04.0 GA VM reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #38](https://github.com/exultia-tech/demo/actions/runs/48428533262) (`2026-12-09 23:14Z`) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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
| `2026-12-10 02:51Z` | [`CVE-2026-145705`](https://exultia.tech/cve/cve-2026-145705) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007177)) | 🟠 `HIGH` (7.5) | Microsoft HTTP.sys Information Disclosure Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (24 N/A) | `GATE:1:0:0:0:1` (17931ms) |
| `2026-12-10 00:11Z` | [`UVI-2026-12-00001116`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001116) | 🟠 `HIGH` (8.2) **KEV** | Emerging Threats Compromised Host Digest (2026-12-10): 650 Host IPs<br>`EXPR-PERIMETER-IP-BLOCKLIST` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:1:0:0:0:1` (1481ms) |
| `2026-12-09 23:25Z` | [`CVE-2025-6965`](https://exultia.tech/cve/cve-2025-6965) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000079)) | 🟠 `HIGH` (8.2) | Siemens RUGGEDCOM CROSSBOW Station Access Controller<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **9/9** PASS (15 N/A) | `GATE:0:0:0:0:0` (9006ms) |
| `2026-12-09 23:24Z` | [`CVE-2026-11822`](https://exultia.tech/cve/cve-2026-11822) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000165)) | 🟠 `HIGH` (8.2) | Siemens RUGGEDCOM CROSSBOW Station Access Controller<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **9/9** PASS (15 N/A) | `GATE:0:0:0:0:0` (8856ms) |
| `2026-12-09 23:24Z` | [`CVE-2026-27135`](https://exultia.tech/cve/cve-2026-27135) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000571)) | 🟠 `HIGH` (8.2) | Siemens SIMATIC S7-1500 CPU 1518(F)-4 PN/DP MFP<br>`EXPR-LIBNGHTTP2-14-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:✅ Alp:N/A` | **8/8** PASS (16 N/A) | `GATE:0:0:0:0:0` (5924ms) |
| `2026-12-09 23:23Z` | [`CVE-2025-61984`](https://exultia.tech/cve/cve-2025-61984) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000292)) | 🟠 `HIGH` (8.2) | Siemens SIMATIC S7-1500 CPU 1518(F)-4 PN/DP MFP<br>`EXPR-OPENSSH-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:0:0:0:0:0` (2363ms) |
| `2026-12-09 23:23Z` | [`CVE-2025-61985`](https://exultia.tech/cve/cve-2025-61985) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000293)) | 🟠 `HIGH` (8.2) | Siemens SIMATIC S7-1500 CPU 1518(F)-4 PN/DP MFP<br>`EXPR-OPENSSH-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:0:0:0:0:0` (2363ms) |
| `2026-12-09 23:22Z` | [`CVE-2026-40355`](https://exultia.tech/cve/cve-2026-40355) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000675)) | 🟠 `HIGH` (8.2) | Siemens SIMATIC S7-1500 CPU 1518(F)-4 PN/DP MFP<br>`EXPR-LIBKRB5-3-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:✅ Alp:N/A` | **8/8** PASS (16 N/A) | `GATE:0:0:0:0:0` (6035ms) |
| `2026-12-09 23:21Z` | [`CVE-2026-41989`](https://exultia.tech/cve/cve-2026-41989) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000676)) | 🟠 `HIGH` (8.2) | Siemens SIMATIC S7-1500 CPU 1518(F)-4 PN/DP MFP<br>`EXPR-LIBGCRYPT20-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:✅ Alp:N/A` | **8/8** PASS (16 N/A) | `GATE:0:0:0:0:0` (5564ms) |
| `2026-12-09 23:21Z` | [`CVE-2026-28388`](https://exultia.tech/cve/cve-2026-28388) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002286)) | 🟠 `HIGH` (8.2) | Hitachi Energy RTU500 Product<br>`EXPR-OPENSSL-CRYPTO-POLICY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:0:0:0:0:0` (10324ms) |
| `2026-12-09 23:19Z` | [`CVE-2026-6653`](https://exultia.tech/cve/cve-2026-6653) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002288)) | 🟠 `HIGH` (8.2) | Hitachi Energy RTU500 Product<br>`EXPR-LIBXML2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **3/3** PASS (21 N/A) | `GATE:0:0:0:0:0` (1695ms) |
| `2026-12-09 23:19Z` | [`CVE-2026-6276`](https://exultia.tech/cve/cve-2026-6276) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002289)) | 🟠 `HIGH` (8.2) | Hitachi Energy RTU500 Product<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅` | **21/21** PASS (3 N/A) | `GATE:0:0:0:0:0` (11346ms) |
| `2026-12-09 23:18Z` | [`CVE-2026-8927`](https://exultia.tech/cve/cve-2026-8927) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002292)) | 🟠 `HIGH` (8.2) | Hitachi Energy RTU500 Product<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **23/23** PASS (1 N/A) | `GATE:0:0:0:0:0` (11911ms) |
| `2026-12-09 23:14Z` | [`CVE-2026-97876`](https://exultia.tech/cve/cve-2026-97876) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91097876)) | 🟡 `MEDIUM` (6.1) | grub2 (grub2) Debian security update<br>`EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (23 N/A) | `GATE:0:0:0:0:0` (4344ms) |
| `2026-12-09 23:14Z` | [`CVE-2024-45777`](https://exultia.tech/cve/cve-2024-45777) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-05-00000082)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:20532: Moderate: grub2 security update<br>`EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (23 N/A) | `GATE:0:0:0:0:0` (4248ms) |
| `2026-12-09 21:30Z` | [`CVE-2024-3094`](https://exultia.tech/cve/cve-2024-3094) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-03-00000001)) | 🔴 `CRITICAL` (10.0) **KEV** | XZ Utils / Liblzma Upstream Supply Chain Backdoor in sshd Authentication<br>`EXPR-COMPRESSION-BROTLI-GUARD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:0:0:0:0:0` (9769ms) |
| `2026-12-09 21:27Z` | [`CVE-2026-111497`](https://exultia.tech/cve/cve-2026-111497) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000013)) | 🔴 `CRITICAL` (9.4) **KEV** | Google Brotli Compression Library Integer Overflow Heap Corruption (CVE-2026-…<br>`EXPR-COMPRESSION-BROTLI-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅` | **13/13** PASS (11 N/A) | `GATE:0:0:0:0:0` (9108ms) |
| `2026-12-09 21:26Z` | [`CVE-2015-5477`](https://exultia.tech/cve/cve-2015-5477) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000046)) | 🟠 `HIGH` (8.8) **KEV** | ISC BIND Data Processing Errors Vulnerability<br>`EXPR-BIND9-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (23 N/A) | `GATE:0:0:0:0:0` (4446ms) |
| `2026-12-09 21:23Z` | [`CVE-2026-3833`](https://exultia.tech/cve/cve-2026-3833) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000674)) | 🟠 `HIGH` (8.2) | VU#948176: Multiple TLS libraries can bypass delegation enforcement<br>`EXPR-OPENSSL-CRYPTO-POLICY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:N/A` | **15/15** PASS (9 N/A) | `GATE:0:0:0:0:0` (10190ms) |
| `2026-12-09 21:21Z` | [`CVE-2026-93479`](https://exultia.tech/cve/cve-2026-93479) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001719)) | 🟠 `HIGH` (8.2) | USN-8955-1: nginx vulnerabilities<br>`EXPR-NGINX-HTTP-HARDENING` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:2:0:0:0:2` (31668ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 02:51Z` | [`CVE-2026-145705`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007177) | `EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `windows` | `1/1` | `sha256:cac8ea7054548012…` |
| `2026-12-10 00:11Z` | [`UVI-2026-12-00001116`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001116) | `EXPR-PERIMETER-IP-BLOCKLIST` | `network` | `24/24` | `sha256:f55ec7be9c47477a…` |
| `2026-12-09 23:25Z` | [`CVE-2025-6965`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000079) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `9/9` | `sha256:b81fff59c3295a50…` |
| `2026-12-09 23:24Z` | [`CVE-2026-11822`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000165) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `9/9` | `sha256:307b805b3e2fc56b…` |
| `2026-12-09 23:24Z` | [`CVE-2026-11824`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000166) | `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | `9/9` | `sha256:3e6e8b19cafb63fa…` |
| `2026-12-09 23:24Z` | [`CVE-2026-27135`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000571) | `EXPR-LIBNGHTTP2-14-PACKAGE-UPGRADE` | `linux` | `8/8` | `sha256:91b1a6b7d288509b…` |
| `2026-12-09 23:23Z` | [`CVE-2025-61984`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000292) | `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | `7/7` | `sha256:e28273b25f209009…` |
| `2026-12-09 23:23Z` | [`CVE-2025-61985`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000293) | `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | `7/7` | `sha256:4cc15a9109d15fa3…` |
| `2026-12-09 23:23Z` | [`CVE-2026-3497`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000672) | `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | `7/7` | `sha256:90b205dd64eba2be…` |
| `2026-12-09 23:22Z` | [`CVE-2026-40355`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000675) | `EXPR-LIBKRB5-3-PACKAGE-UPGRADE` | `linux` | `8/8` | `sha256:3f9292fe79cda2ba…` |
| `2026-12-09 23:21Z` | [`CVE-2026-41989`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000676) | `EXPR-LIBGCRYPT20-PACKAGE-UPGRADE` | `linux` | `8/8` | `sha256:8ca96841a389be50…` |
| `2026-12-09 23:21Z` | [`CVE-2026-28388`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002286) | `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | `24/24` | `sha256:5691ec3fbf3c15c8…` |
| `2026-12-09 23:19Z` | [`CVE-2026-6653`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002288) | `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | `3/3` | `sha256:7a407336785fe704…` |
| `2026-12-09 23:19Z` | [`CVE-2026-6276`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002289) | `EXPR-CURL-PROTOCOL-GUARD` | `curl` | `21/21` | `sha256:9b6cd64d107b2b4f…` |
| `2026-12-09 23:18Z` | [`CVE-2026-8927`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002292) | `EXPR-CURL-PROTOCOL-GUARD` | `curl` | `23/23` | `sha256:30be2e1620e094c8…` |
| `2026-12-09 23:17Z` | [`CVE-2026-11856`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002291) | `EXPR-CURL-PROTOCOL-GUARD` | `curl` | `23/23` | `sha256:641f79bd2f49471c…` |
| `2026-12-09 23:17Z` | [`CVE-2026-8932`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002293) | `EXPR-CURL-PROTOCOL-GUARD` | `curl` | `23/23` | `sha256:54a6d82abbd7246a…` |
| `2026-12-09 23:14Z` | [`CVE-2026-97876`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91097876) | `EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:83cc5c6873ac01ba…` |
| `2026-12-09 23:14Z` | [`CVE-2024-45777`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-05-00000082) | `EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:5d53aa008b4fe891…` |
| `2026-12-09 23:14Z` | [`CVE-2025-61662`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-05-00000083) | `EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `c/c++` | `1/1` | `sha256:7be71c3de1a858ac…` |
| `2026-12-09 23:14Z` | [`CVE-2024-45774`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000087) | `EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:e436bf811dd06e57…` |
| `2026-12-09 23:14Z` | [`CVE-2024-45775`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000088) | `EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:d2a4f900a6944203…` |
| `2026-12-09 23:14Z` | [`CVE-2024-45776`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000089) | `EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:5472c53069161cdc…` |
| `2026-12-09 23:14Z` | [`CVE-2024-45781`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000090) | `EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:d07a5bbef0983d1c…` |
| `2026-12-09 23:14Z` | [`CVE-2024-45783`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000091) | `EXPR-GRUB-COMMON-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:1602e89c708d6867…` |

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
| `2026-12-10` | 95 | **2** | 4,310 | `██` |
| `2026-12-09` | 79 | **1,188** | 16,970 | `████████████████` |
| `2026-12-08` | 1,488 | **0** | 0 | `·` |
| `2026-12-07` | 257 | **0** | 0 | `·` |
| `2026-12-06` | 4,739 | **0** | 0 | `·` |
| `2026-12-05` | 47 | **0** | 0 | `·` |
| `2026-12-04` | 93 | **0** | 0 | `·` |
| `2026-12-03` | 308 | **0** | 0 | `·` |
| `2026-12-02` | 407 | **0** | 0 | `·` |
| `2026-12-01` | 438 | **0** | 0 | `·` |
| `2026-11-30` | 308 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |
| `2026-11-27` | 23 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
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
| `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | **26** | `2026-12-09 23:25Z` |
| `EXPR-PERIMETER-DNS-SINKHOLE` | `network-perimeter` | **26** | `2026-12-09 21:16Z` |
| `EXPR-LIBSSH-4-PACKAGE-UPGRADE` | `libssh-4` | **26** | `2026-12-09 20:00Z` |
| `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | **21** | `2026-12-09 23:19Z` |
| `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `krb5-admin-server` | **21** | `2026-12-09 20:55Z` |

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
| `exultia-ws2022` | Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baselin… | `wua-com` | Legacy Fleet Descriptor (Inactive) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-145705</code> (<code>EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION</code>, verified <code>2026-12-10 02:51Z</code>)</summary>

- **Advisory:** `CVE-2026-145705` — Microsoft HTTP.sys Information Disclosure Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94007177](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007177) | **SHA-256:** `sha256:cac8ea705454801290c7d9132…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-145705`](https://exultia.tech/cve/cve-2026-145705)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `24 N/A`

```text
[PASSED] exultia-ws2022            | GATE:1:0:0:0:1     |  17931ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 17931ms; APPLIED_HTTPSYS_HTTP2_HTTP3_DISABLE_GUARD | verify=VERIFIED_HTTPSYS_GUARD | rb=ROLLED_BACK_HTTPSYS_GUARD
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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2025-6965</code> (<code>EXPR-SQLITE-PACKAGE-UPGRADE</code>, verified <code>2026-12-09 23:25Z</code>)</summary>

- **Advisory:** `CVE-2025-6965` — Siemens RUGGEDCOM CROSSBOW Station Access Controller (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-10-00000079](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000079) | **SHA-256:** `sha256:b81fff59c3295a50a8b53084f…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2025-6965`](https://exultia.tech/cve/cve-2025-6965)
- **Sandbox Verdict:** `9 PASSED` · `0 FAILED` · `15 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |   4402ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) sh -n OK; package check/upgrade verified in 4402ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... libsqli...
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |  21431ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libsqlite3-0 3.40.1-2 -> 3.40.1-2+deb12u2 | sh -n OK; package check/upgrade verified in 21431ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tre...
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  27020ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: libsqlite3-0 3.37.2-2 -> 3.37.2-2ubuntu0.10 | sh -n OK; package check/upgrade verified in 27020ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tre...
[PASSED] vm-almalinux-90-pinned    | GATE:0:0:0:0:0     |  29946ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) sh -n OK; package check/upgrade verified in 29946ms (GATE:0:0:0:0:0); AlmaLinux 9 - AppStream 6.9 MB/s | 17 MB 00:02 AlmaLinux 9 - BaseOS 3.2 MB/s |
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    283ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    612ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    558ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-rocky                  | GATE:0:0:0:0:0     |   2137ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) sh -n OK; package check/upgrade verified in 2137ms (GATE:0:0:0:0:0); Last metadata expiration check: 0:09:21 ago on Wed Dec 9 23:15:34 2026. Dependencies resolved. Nothing to do. Complete!
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1126ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    624ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-arch                   | GATE:0:0:0:0:0     |   1969ms | [vm-arch] (Arch Linux Rolling) sh -n OK; package check/upgrade verified in 1969ms (GATE:0:0:0:0:0); :: Synchronizing package databases... core downloading... extra downloading... warning: sqlite-3.55.0-1 is up to date -- reinstalling reso
[PASSED] vm-ubuntu-2004            | GATE:0:0:0:0:0     |   9006ms | [vm-ubuntu-2004] (Ubuntu 20.04 LTS (Focal Fossa)) sh -n OK; package check/upgrade verified in 9006ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... libsqlite3-0 is already the newest version (3.31.1-4ubuntu
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-98130</code> (<code>EXPR-KERNEL-MODPROBE-BLACKLIST-SCTP</code>, verified <code>2026-12-09 21:15Z</code>)</summary>

- **Advisory:** `CVE-2026-98130` — ZDI-26-1001: Linux Kernel SCTP Subsystem Race Condition Local Privilege Escalation Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00003031](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00003031) | **SHA-256:** `sha256:f95b125fae544f346a36b2965…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-98130`](https://exultia.tech/cve/cve-2026-98130)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `0 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |   1211ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 1211ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    549ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 549ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    469ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 469ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    577ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 577ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    490ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 490ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    715ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 715ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    530ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 530ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    893ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 893ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    745ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 745ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    870ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 870ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    788ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 788ms
[PASSED] vm-ubuntu-2204            | GATE:1:0:0:0:1     |    624ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) 5-step gate GATE:1:0:0:0:1 passed in 624ms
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
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007177' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
