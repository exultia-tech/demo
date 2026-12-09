<!-- exultia-lab-fingerprint: 24718722f0da310466bbc8dba962f27dcb9249884f3134853fb225fb17143462 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-09 23:14Z`  
- **Latest Lab Verification (UTC):** `2026-12-09 21:30Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **33,358** total (`+7,448` last 7d / `+17,753` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **1,156** verified (`+1,156` 24h / `+1,156` 7d / `+1,156` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **17,255** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **24 active sandboxes** (24 registered) (including **5** pinned/full-kernel vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, and Alpine — including unpatched point-release Docker baselines & a full-kernel Hyper-V Ubuntu 22.04.0 GA VM reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #37](https://github.com/exultia-tech/demo/actions/runs/48317385170) (`2026-12-09 13:53Z`) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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
| `2026-12-09 21:30Z` | [`CVE-2024-3094`](https://exultia.tech/cve/cve-2024-3094) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-03-00000001)) | 🔴 `CRITICAL` (10.0) **KEV** | XZ Utils / Liblzma Upstream Supply Chain Backdoor in sshd Authentication<br>`EXPR-COMPRESSION-BROTLI-GUARD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:0:0:0:0:0` (9769ms) |
| `2026-12-09 21:28Z` | [`CVE-2023-38545`](https://exultia.tech/cve/cve-2023-38545) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2023-10-00000002)) | 🔴 `CRITICAL` (9.8) **KEV** | libcurl SOCKS5 Hostname Resolution Heap Buffer Overflow<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅` | **21/21** PASS (3 N/A) | `GATE:0:0:0:0:0` (10277ms) |
| `2026-12-09 21:27Z` | [`CVE-2026-111497`](https://exultia.tech/cve/cve-2026-111497) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000013)) | 🔴 `CRITICAL` (9.4) **KEV** | Google Brotli Compression Library Integer Overflow Heap Corruption (CVE-2026-…<br>`EXPR-COMPRESSION-BROTLI-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅` | **13/13** PASS (11 N/A) | `GATE:0:0:0:0:0` (9108ms) |
| `2026-12-09 21:26Z` | [`CVE-2015-5477`](https://exultia.tech/cve/cve-2015-5477) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000046)) | 🟠 `HIGH` (8.8) **KEV** | ISC BIND Data Processing Errors Vulnerability<br>`EXPR-BIND9-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (23 N/A) | `GATE:0:0:0:0:0` (4446ms) |
| `2026-12-09 21:23Z` | [`CVE-2026-3833`](https://exultia.tech/cve/cve-2026-3833) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000674)) | 🟠 `HIGH` (8.2) | VU#948176: Multiple TLS libraries can bypass delegation enforcement<br>`EXPR-OPENSSL-CRYPTO-POLICY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:N/A` | **15/15** PASS (9 N/A) | `GATE:0:0:0:0:0` (10190ms) |
| `2026-12-09 21:21Z` | [`CVE-2026-93479`](https://exultia.tech/cve/cve-2026-93479) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001719)) | 🟠 `HIGH` (8.2) | USN-8955-1: nginx vulnerabilities<br>`EXPR-NGINX-HTTP-HARDENING` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:2:0:0:0:2` (31668ms) |
| `2026-12-09 21:21Z` | [`CVE-2026-95101`](https://exultia.tech/cve/cve-2026-95101) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001720)) | 🟠 `HIGH` (8.2) | USN-8955-1: nginx vulnerabilities<br>`EXPR-NGINX-HTTP-HARDENING` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:2:0:0:0:2` (31668ms) |
| `2026-12-09 21:20Z` | [`CVE-2020-22217`](https://exultia.tech/cve/cve-2020-22217) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001737)) | 🟠 `HIGH` (8.2) | USN-8951-1: c-ares vulnerabilities<br>`EXPR-LIBC-ARES2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:✅` | **2/2** PASS (22 N/A) | `GATE:0:0:0:0:0` (3279ms) |
| `2026-12-09 21:20Z` | [`CVE-2022-4904`](https://exultia.tech/cve/cve-2022-4904) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001738)) | 🟠 `HIGH` (8.2) | USN-8951-1: c-ares vulnerabilities<br>`EXPR-LIBC-ARES2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:✅` | **2/2** PASS (22 N/A) | `GATE:0:0:0:0:0` (3576ms) |
| `2026-12-09 21:16Z` | [`UVI-2026-11-00000469`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000469) | 🔴 `CRITICAL` (8.9) **KEV** | OpenPhish Zero-Day Phishing Portal Digest (2026-11-14): 300 Active Portals<br>`EXPR-PERIMETER-DNS-SINKHOLE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:1:0:0:0:1` (391ms) |
| `2026-12-09 21:16Z` | [`CVE-2026-123158`](https://exultia.tech/cve/cve-2026-123158) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000483)) | 🟠 `HIGH` (8.8) **KEV** | OpenBSD OpenSSH Unexpected Status Code or Return Value Vulnerability<br>`EXPR-OPENSSH-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:0:0:0:0:0` (1924ms) |
| `2026-12-09 21:15Z` | [`CVE-2026-98130`](https://exultia.tech/cve/cve-2026-98130) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00003031)) | 🟠 `HIGH` (8.2) | ZDI-26-1001: Linux Kernel SCTP Subsystem Race Condition Local Privilege Escal…<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-SCTP` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:1:0:0:0:1` (715ms) |
| `2026-12-09 21:15Z` | [`CVE-2026-97399`](https://exultia.tech/cve/cve-2026-97399) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00004165)) | 🟠 `HIGH` (8.2) | USN-9065-1: GNU C Library vulnerabilities<br>`EXPR-GLIBC-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:0:0:0:0:0` (10379ms) |
| `2026-12-09 21:13Z` | [`CVE-2024-52303`](https://exultia.tech/cve/cve-2024-52303) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000019)) | 🟡 `MEDIUM` (5.9) | OpenSSL ChaCha20-Poly1305 Cipher State Corruption and Cryptographic Bypass<br>`EXPR-OPENSSL-CRYPTO-POLICY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:0:0:0:0:0` (9351ms) |
| `2026-12-09 21:12Z` | [`CVE-2024-6387`](https://exultia.tech/cve/cve-2024-6387) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-07-00000015)) | 🟠 `HIGH` (8.1) | OpenSSH Server RegreSSHion Pre-Authentication Remote Code Execution<br>`EXPR-OPENSSH-SSHD-DROPIN` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:1:0:0:0:1` (1728ms) |
| `2026-12-09 21:11Z` | [`CVE-2026-105437`](https://exultia.tech/cve/cve-2026-105437) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000586)) | 🟠 `HIGH` (8.2) | Git security vulnerabilities announced<br>`EXPR-GIT-PROTOCOL-LOCKDOWN` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:1:0:0:0:1` (22732ms) |
| `2026-12-09 21:11Z` | [`CVE-2026-111760`](https://exultia.tech/cve/cve-2026-111760) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000719)) | 🟠 `HIGH` (8.2) | Git security vulnerabilities announced<br>`EXPR-GIT-PROTOCOL-LOCKDOWN` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:1:0:0:0:1` (22732ms) |
| `2026-12-09 21:10Z` | [`CVE-2024-28182`](https://exultia.tech/cve/cve-2024-28182) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-04-00000012)) | 🟠 `HIGH` (7.5) **KEV** | HTTP/2 CONTINUATION Frame Flood Denial of Service across Web Servers & Proxies<br>`EXPR-NODEJS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **5/5** PASS (19 N/A) | `GATE:0:0:0:0:0` (5504ms) |
| `2026-12-09 21:09Z` | [`CVE-2023-4911`](https://exultia.tech/cve/cve-2023-4911) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2023-10-00000020)) | 🟠 `HIGH` (7.8) **KEV** | glibc Dynamic Loader Buffer Overflow via GLIBC_TUNABLES (Looney Tunables)<br>`EXPR-GLIBC-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS | `GATE:0:0:0:0:0` (9692ms) |
| `2026-12-09 21:07Z` | [`CVE-2023-4863`](https://exultia.tech/cve/cve-2023-4863) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2023-09-00000020)) | 🟠 `HIGH` (8.8) **KEV** | libwebp Lossless Image Decoding Heap Buffer Overflow Zero-Day<br>`EXPR-LIBWEBP7-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (22 N/A) | `GATE:0:0:0:0:0` (18333ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-09 21:30Z` | [`CVE-2024-3094`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-03-00000001) | `EXPR-COMPRESSION-BROTLI-GUARD` | `compression` | `20/20` | `sha256:44125f76188ee9b1…` |
| `2026-12-09 21:28Z` | [`CVE-2023-38545`](https://exultia.tech/api/fbom?id=FBOM-UVI-2023-10-00000002) | `EXPR-CURL-PROTOCOL-GUARD` | `curl` | `21/21` | `sha256:8bea81f3ba355221…` |
| `2026-12-09 21:27Z` | [`CVE-2026-111497`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000013) | `EXPR-COMPRESSION-BROTLI-GUARD` | `compression` | `13/13` | `sha256:98081d64019f8035…` |
| `2026-12-09 21:26Z` | [`CVE-2015-5477`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000046) | `EXPR-BIND9-PACKAGE-UPGRADE` | `dns` | `1/1` | `sha256:4a685fe86181b0a2…` |
| `2026-12-09 21:23Z` | [`CVE-2026-3833`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000674) | `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | `15/15` | `sha256:f09c0eb93031402c…` |
| `2026-12-09 21:21Z` | [`CVE-2026-93479`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001719) | `EXPR-NGINX-HTTP-HARDENING` | `nginx` | `4/4` | `sha256:e5790e7d94dbd656…` |
| `2026-12-09 21:21Z` | [`CVE-2026-95101`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001720) | `EXPR-NGINX-HTTP-HARDENING` | `nginx` | `4/4` | `sha256:3c7cb1cfa8152c0c…` |
| `2026-12-09 21:21Z` | [`CVE-2026-97629`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001722) | `EXPR-NGINX-HTTP-HARDENING` | `nginx` | `4/4` | `sha256:6374f13900d61014…` |
| `2026-12-09 21:20Z` | [`CVE-2020-22217`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001737) | `EXPR-LIBC-ARES2-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:7b228b51d4261cd6…` |
| `2026-12-09 21:20Z` | [`CVE-2022-4904`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001738) | `EXPR-LIBC-ARES2-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:6d8df426a3e3b860…` |
| `2026-12-09 21:20Z` | [`CVE-2026-69184`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001739) | `EXPR-LIBC-ARES2-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:b0450b3e13fa71f7…` |
| `2026-12-09 21:20Z` | [`CVE-2026-69186`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00001740) | `EXPR-LIBC-ARES2-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:32edd6112186cbca…` |
| `2026-12-09 21:16Z` | [`UVI-2026-11-00000469`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000469) | `EXPR-PERIMETER-DNS-SINKHOLE` | `dns` | `24/24` | `sha256:af007d565d8c8bd1…` |
| `2026-12-09 21:16Z` | [`CVE-2026-123158`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000483) | `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | `7/7` | `sha256:5ed3a215aab72211…` |
| `2026-12-09 21:15Z` | [`CVE-2026-98130`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00003031) | `EXPR-KERNEL-MODPROBE-BLACKLIST-SCTP` | `kernel` | `24/24` | `sha256:f95b125fae544f34…` |
| `2026-12-09 21:15Z` | [`CVE-2026-97399`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00004165) | `EXPR-GLIBC-PACKAGE-UPGRADE` | `glibc` | `24/24` | `sha256:24467ddc281976be…` |
| `2026-12-09 21:13Z` | [`CVE-2024-52303`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000019) | `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | `24/24` | `sha256:1f7f54e33d5877c6…` |
| `2026-12-09 21:12Z` | [`CVE-2024-6387`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-07-00000015) | `EXPR-OPENSSH-SSHD-DROPIN` | `openssh` | `7/7` | `sha256:c8472ef50108fba7…` |
| `2026-12-09 21:11Z` | [`CVE-2026-105437`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000586) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `git` | `20/20` | `sha256:191c960627492246…` |
| `2026-12-09 21:11Z` | [`CVE-2026-111760`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000719) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `git` | `20/20` | `sha256:cc610047d49d791a…` |
| `2026-12-09 21:11Z` | [`CVE-2026-113408`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000789) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `git` | `20/20` | `sha256:896e5883b0493242…` |
| `2026-12-09 21:11Z` | [`CVE-2026-114466`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000819) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `git` | `20/20` | `sha256:4833380001bb01e1…` |
| `2026-12-09 21:11Z` | [`CVE-2026-114467`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000820) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `git` | `20/20` | `sha256:a87fae1763fc2bbd…` |
| `2026-12-09 21:11Z` | [`CVE-2026-114469`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000821) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `git` | `20/20` | `sha256:3c8b3544c37b291e…` |
| `2026-12-09 21:11Z` | [`CVE-2025-48384`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-08-00000007) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `git` | `20/20` | `sha256:1500ed7127559128…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-09 14:32Z` | [`CVE-2026-122737`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006063) | 🟠 `HIGH` (7.0) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122733`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006062) | 🟡 `MEDIUM` (6.6) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122732`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006061) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122731`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006060) | 🟡 `MEDIUM` (6.7) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122725`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006059) | 🟠 `HIGH` (7.0) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122724`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006058) | 🟡 `MEDIUM` (6.6) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122723`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006057) | 🟡 `MEDIUM` (6.6) | `ABSTAIN-WINDOWS-WUA-MANUAL` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122722`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006056) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122717`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006055) | 🟠 `HIGH` (7.0) | `ABSTAIN-UNSUPPORTED-GENERIC` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |
| `2026-12-09 14:32Z` | [`CVE-2026-122716`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006054) | 🟠 `HIGH` (7.0) | `ABSTAIN-WINDOWS-WUA-MANUAL` | `N/A` | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-09` | 125 | **1,156** | 17,255 | `████████████████` |
| `2026-12-08` | 1,488 | **0** | 0 | `·` |
| `2026-12-07` | 257 | **0** | 0 | `·` |
| `2026-12-06` | 4,739 | **0** | 0 | `·` |
| `2026-12-05` | 47 | **0** | 0 | `·` |
| `2026-12-04` | 93 | **0** | 0 | `·` |
| `2026-12-03` | 292 | **0** | 0 | `·` |
| `2026-12-02` | 407 | **0** | 0 | `·` |
| `2026-12-01` | 438 | **0** | 0 | `·` |
| `2026-11-30` | 308 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |
| `2026-11-27` | 23 | **0** | 0 | `·` |
| `2026-11-26` | 62 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **114** | `2026-12-09 21:23Z` |
| `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `gstreamer1-0-plugins-bad` | **92** | `2026-12-09 21:04Z` |
| `EXPR-CURL-PROTOCOL-GUARD` | `curl` | **71** | `2026-12-09 21:28Z` |
| `EXPR-PERIMETER-IP-BLOCKLIST` | `network-perimeter` | **54** | `2026-12-09 14:49Z` |
| `EXPR-BIND9-PACKAGE-UPGRADE` | `bind9` | **50** | `2026-12-09 21:26Z` |
| `EXPR-NGINX-HTTP-HARDENING` | `nginx` | **47** | `2026-12-09 21:21Z` |
| `EXPR-PYTHON-PACKAGE-UPGRADE` | `python` | **40** | `2026-12-09 20:19Z` |
| `EXPR-EXPAT-PACKAGE-UPGRADE` | `expat` | **37** | `2026-12-09 20:29Z` |
| `EXPR-GLIBC-PACKAGE-UPGRADE` | `glibc` | **36** | `2026-12-09 21:15Z` |
| `EXPR-OPENSSH-PACKAGE-UPGRADE` | `openssh` | **34** | `2026-12-09 21:16Z` |
| `EXPR-PERIMETER-DNS-SINKHOLE` | `network-perimeter` | **26** | `2026-12-09 21:16Z` |
| `EXPR-LIBSSH-4-PACKAGE-UPGRADE` | `libssh-4` | **26** | `2026-12-09 20:00Z` |
| `EXPR-SQLITE-PACKAGE-UPGRADE` | `sqlite` | **23** | `2026-12-09 19:12Z` |
| `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `krb5-admin-server` | **21** | `2026-12-09 20:55Z` |
| `EXPR-LIBXML2-PACKAGE-UPGRADE` | `libxml2` | **20** | `2026-12-09 20:43Z` |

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
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>UVI-2026-11-00000469</code> (<code>EXPR-PERIMETER-DNS-SINKHOLE</code>, verified <code>2026-12-09 21:16Z</code>)</summary>

- **Advisory:** `UVI-2026-11-00000469` — OpenPhish Zero-Day Phishing Portal Digest (2026-11-14): 300 Active Portals (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00000469](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00000469) | **SHA-256:** `sha256:af007d565d8c8bd1578614301…`
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `0 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |    934ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 934ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    295ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 295ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    246ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 246ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    324ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 324ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    257ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 257ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    391ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 391ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    359ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 359ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    433ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 433ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    343ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 343ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    448ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 448ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    481ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 481ms
[PASSED] vm-ubuntu-2204            | GATE:1:0:0:0:1     |    306ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) 5-step gate GATE:1:0:0:0:1 passed in 306ms
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2024-3094</code> (<code>EXPR-COMPRESSION-BROTLI-GUARD</code>, verified <code>2026-12-09 21:30Z</code>)</summary>

- **Advisory:** `CVE-2024-3094` — XZ Utils / Liblzma Upstream Supply Chain Backdoor in sshd Authentication (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2024-03-00000001](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-03-00000001) | **SHA-256:** `sha256:44125f76188ee9b1d77e586af…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-3094`](https://exultia.tech/cve/cve-2024-3094)
- **Sandbox Verdict:** `20 PASSED` · `0 FAILED` · `4 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |   4466ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) sh -n OK; package check/upgrade verified in 4466ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... libzstd...
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |  73953ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: liblzma5 5.4.1-0.2 -> 5.4.1-1+deb12u2, libssl3 3.0.9-1 -> 3.0.22-1~deb12u2, libzstd1 1.5.4+dfsg2-5 -> 1.5.4+dfsg2-5+deb12u1, openssh-client 1:9.2p1-2 -> 1:9.2p1-2...
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  41740ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: gzip 1.10-4ubuntu4.1 -> 1.10-4ubuntu4.2, liblzma5 5.2.5-2ubuntu1 -> 5.2.5-2ubuntu1.2, xz-utils 5.2.5-2ubuntu1 -> 5.2.5-2ubuntu1.2 | sh -n OK; package check/upgrade...
[PASSED] vm-almalinux-90-pinned    | GATE:0:0:0:0:0     |  30925ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: gzip 1.10-9.el9_0 -> 1.12-2.el9_8, zlib 1.2.11-31.el9_0.1 -> 1.2.11-40.el9 | sh -n OK; package check/upgrade verified in 30925ms (GATE:0:0:0:0:0); AlmaLinux 9 - AppStream...
[PASSED] vm-alpine-321-pinned      | GATE:0:0:0:0:0     |  16231ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) UPGRADED: zlib 1.3.1-r2 -> 1.4-r0 | sh -n OK; package check/upgrade verified in 16231ms (GATE:0:0:0:0:0); fetch https://dl-cdn.alpinelinux.org/alpine/v3.21/main/x86_64/APKINDEX.tar.gz...
[PASSED] vm-ubuntu                 | GATE:0:0:0:0:0     |   9769ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) sh -n OK; package check/upgrade verified in 9769ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... liblzma5 is already the newest version (5.6.1+really5.4.5-
[PASSED] vm-debian                 | GATE:0:0:0:0:0     |   5542ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) sh -n OK; package check/upgrade verified in 5542ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... liblzma5 is already the newest version (5.4.1-1+deb12u2).
[PASSED] vm-rocky                  | GATE:0:0:0:0:0     |   2323ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) sh -n OK; package check/upgrade verified in 2323ms (GATE:0:0:0:0:0); Last metadata expiration check: 5:54:55 ago on Wed Dec 9 15:33:50 2026. Dependencies resolved. Nothing to do. Complete!
[PASSED] vm-alpine                 | GATE:0:0:0:0:0     |   4582ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) sh -n OK; package check/upgrade verified in 4582ms (GATE:0:0:0:0:0); fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/main/x86_64/APKINDEX.tar.gz fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/community/x8
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    739ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-arch                   | GATE:0:0:0:0:0     |   2024ms | [vm-arch] (Arch Linux Rolling) sh -n OK; package check/upgrade verified in 2024ms (GATE:0:0:0:0:0); :: Synchronizing package databases... core downloading... extra downloading... warning: xz-5.8.5-1 is up to date -- reinstalling warning:
[PASSED] vm-ubuntu-2204            | GATE:0:0:0:0:0     |  12258ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) sh -n OK; package check/upgrade verified in 12258ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... libzstd1 is already the newest version (1.4.8+dfsg-...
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
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-122737</code> (<code>ABSTAIN-UNSUPPORTED-GENERIC</code>, verified <code>2026-12-09 14:32Z</code>)</summary>

- **Advisory:** `CVE-2026-122737` — Windows User Manager Service Elevation of Privilege Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94006063](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006063) | **SHA-256:** `sha256:01eb5e16ddd8c639e7ac85102…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-122737`](https://exultia.tech/cve/cve-2026-122737)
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
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2024-03-00000001' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
