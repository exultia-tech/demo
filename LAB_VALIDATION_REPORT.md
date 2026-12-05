<!-- exultia-lab-fingerprint: 6d1ec2425499f79f6133d7165bca7af220899ba1f3f87baa70ca7930601c9839 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record and SHA-256 digest.

- **Report Generated (UTC):** `2026-12-05 13:44Z`  
- **Latest Lab Verification (UTC):** `2026-12-05 12:37Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **22,983** total (`+385` last 7d / `+10,130` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **17,888** verified (`+46` 24h / `+5,958` 7d / `+15,167` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **52** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **21 active Linux/BSD sandboxes** (+ 3 Windows Server descriptors) | Covers Ubuntu, Debian, Rocky/CentOS, openSUSE, Arch, Alpine, and live FreeBSD 15.1 QEMU VM across 7 package managers. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #30](https://github.com/exultia-tech/demo/actions/runs/47460414784) (`2026-12-05 01:18Z`) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

## 2. How to Read the 5-Step Lab Proof Gates

Every remediation tested by Exultia's continuous lab records a 5-stage exit-code gate string `GATE:<pre>:<apply>:<post>:<rollback>:<post_rollback>` per target OS:

| Gate Signature | Meaning in Plain English |
| :--- | :--- |
| `GATE:1:0:0:0:1` | **Reversible Runtime Guard Verified:** Target verified exposed before (`1`) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original state restored (`1`). |
| `GATE:0:0:0:0:0` | **Native Package / Policy Verified:** Shell syntax validated (`sh -n`) and native distro package manager upgrade or compliance check completed cleanly (`0`). |
| `GATE:1:0:1:0:1` or `GATE:127:0:127:0:127` | **Safe Non-Destructive Skip (`NOT_APPLICABLE`):** Target package/service is absent in that minimal OS image; remediation verified syntax-clean and refused to install unrelated software. |
| `GATE:1:2:1:0:1` | **Honest Fail-Closed Abstention:** Remediation exited `2` (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) with zero host mutation; advisory is **not** promoted to `LAB_AND_VENDOR_VERIFIED`. |

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any advisory ID to inspect its full live **FBOM-1.0** proof JSON directly from `exultia.tech`.

| Verified (UTC) | CVE / Advisory (Live FBOM) | Severity | Issue & Implemented Rule | 4 Vetted Distros | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-05 12:37Z` | [`CVE-2026-129981`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000242) | 🟠 `HIGH` (8.2) | CVE-2026-129981 - undici vulnerable to cross-user cache disclosure via mismat…<br>`EXPR-APP-DEPENDENCY-REMEDIATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:0:0:0:0:0` (5301ms) |
| `2026-12-05 12:37Z` | [`CVE-2026-132045`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002181) | 🟠 `HIGH` (8.2) | CVE-2026-132045 - undici vulnerable to Denial of Service via quadratic Cache-…<br>`EXPR-APP-DEPENDENCY-REMEDIATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:0:0:0:0:0` (5301ms) |
| `2026-12-05 04:27Z` | [`CVE-2026-143450`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002055) | 🟠 `HIGH` (8.2) | CVE-2026-143450 - wifi: ath12k: fix out-of-bounds access on TX stats arrays<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:127:0:127:0:127` (8954ms) |
| `2026-12-05 04:27Z` | [`CVE-2026-143451`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002056) | 🟠 `HIGH` (8.2) | CVE-2026-143451 - PCI/TPH: Validate the firmware Steering Tag response<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:127:0:127:0:127` (8954ms) |
| `2026-12-05 00:46Z` | [`UVI-2026-12-00001871`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001871) | 🔴 `CRITICAL` (8.9) | IPSum Multi-Blacklist Aggressor Digest (2026-12-05): 2,500 Host IPs (Max Scor…<br>`EXPR-PERIMETER-IP-BLOCKLIST` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:1:0:0:0:1` (763ms) |
| `2026-12-05 00:46Z` | [`UVI-2026-12-00001872`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001872) | 🔴 `CRITICAL` (8.9) **KEV** | OpenPhish Zero-Day Phishing Portal Digest (2026-12-05): 300 Active Portals<br>`EXPR-PERIMETER-DNS-SINKHOLE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:1:0:0:0:1` (400ms) |
| `2026-12-05 00:46Z` | [`UVI-2026-12-00000627`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000627) | 🟠 `HIGH` (8.2) **KEV** | Emerging Threats Compromised Host Digest (2026-12-05): 630 Host IPs<br>`EXPR-PERIMETER-IP-BLOCKLIST` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:1:0:0:0:1` (2188ms) |
| `2026-12-04 22:58Z` | [`CVE-2026-145314`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000299) | 🟠 `HIGH` (8.2) | CVE-2026-145314 - FFmpeg MPEG-1/2 Video Decoder Heap Out-of-Bounds Write<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:1:0:1:0:1` (10309ms) |
| `2026-12-04 16:31Z` | [`CVE-2026-144962`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000525) | 🟠 `HIGH` (8.2) | CVE-2026-144962 - Nginx UI 2.4.1 before 2.9.2 Config Directive Denylist Bypas…<br>`EXPR-NGINX-HTTP-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:1:0:1:0:1` (537ms) |
| `2026-12-04 12:44Z` | [`CVE-2026-52490`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91052490) | 🟡 `MEDIUM` (6.1) | libtiff6 (tiff) Debian security update<br>`EXPR-LIBTIFF6-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2160ms) |
| `2026-12-04 08:34Z` | [`CVE-2026-120376`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000208) | 🟠 `HIGH` (8.2) | CVE-2026-120376 - Samba: samba4: samba: nmbd host announcement reads past the…<br>`EXPR-SAMBA-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:1:0:1:0:1` (13999ms) |
| `2026-12-04 06:15Z` | [`CVE-2026-88822`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91088822) | 🟡 `MEDIUM` (6.1) | openssl (openssl) Debian security update<br>`EXPR-OPENSSL-CRYPTO-POLICY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:0:0:0:0:0` (33585ms) |
| `2026-12-04 06:13Z` | [`CVE-2026-91150`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-92091150) | 🟡 `MEDIUM` (6.1) | RLSA-2026:99602: Important: cockpit security update<br>`EXPR-COCKPIT-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:1:0:1:0:1` (9478ms) |
| `2026-12-04 06:13Z` | [`CVE-2026-91151`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-92091151) | 🟡 `MEDIUM` (6.1) | RLSA-2026:99602: Important: cockpit security update<br>`EXPR-COCKPIT-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:1:0:1:0:1` (9478ms) |
| `2026-12-04 06:11Z` | [`CVE-2026-108472`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-92108472) | 🟡 `MEDIUM` (6.1) | RLSA-2026:99661: Important: xfsprogs security update<br>`EXPR-XFSPROGS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:1:0:1:0:1` (2052ms) |
| `2026-12-04 03:17Z` | [`CVE-2026-103963`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-92103963) | 🟡 `MEDIUM` (6.1) | RLSA-2026:99695: Important: glib-networking security update<br>`EXPR-GLIB-NETWORKING-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:1:0:1:0:1` (2004ms) |
| `2026-12-04 03:17Z` | [`CVE-2026-142563`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93142563) | 🟠 `HIGH` (7.8) | xen Alpine 3.21 security fix<br>`EXPR-XEN-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:✅` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1197ms) |
| `2026-12-04 03:17Z` | [`CVE-2026-142564`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-93142564) | 🟠 `HIGH` (7.8) | xen Alpine 3.21 security fix<br>`EXPR-XEN-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:✅` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1197ms) |
| `2026-12-04 02:24Z` | [`CVE-2021-30485`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001736) | 🟠 `HIGH` (8.2) | USN-9519-1: Scilab vulnerabilities<br>`EXPR-SCILAB-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (20194ms) |
| `2026-12-04 02:24Z` | [`CVE-2021-31229`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001737) | 🟠 `HIGH` (8.2) | USN-9519-1: Scilab vulnerabilities<br>`EXPR-SCILAB-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (20194ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-05 12:37Z` | [`CVE-2026-129981`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000242) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `nodejs` | `21/21` | `sha256:5c1da37b5c0371b9…` |
| `2026-12-05 12:37Z` | [`CVE-2026-132045`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002181) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `nodejs` | `21/21` | `sha256:5965dbcc2246321a…` |
| `2026-12-05 12:37Z` | [`CVE-2026-139829`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000298) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `nodejs` | `21/21` | `sha256:83f6b60e565755a5…` |
| `2026-12-05 12:37Z` | [`CVE-2026-139823`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000297) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `nodejs` | `21/21` | `sha256:d33bd981f9feac52…` |
| `2026-12-05 12:37Z` | [`CVE-2026-139849`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000300) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `nodejs` | `21/21` | `sha256:576555acb59b5581…` |
| `2026-12-05 12:37Z` | [`CVE-2026-139839`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002184) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `nodejs` | `21/21` | `sha256:79e1e228859c82e2…` |
| `2026-12-05 12:37Z` | [`CVE-2026-141997`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000304) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `nodejs` | `21/21` | `sha256:19fcc4230459adf7…` |
| `2026-12-05 12:37Z` | [`CVE-2026-141996`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000303) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `nodejs` | `21/21` | `sha256:8d0565af86e509a4…` |
| `2026-12-05 12:37Z` | [`CVE-2026-144348`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000308) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `nodejs` | `21/21` | `sha256:a5a3a3d728a9c0d6…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143450`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002055) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:2d3da5b3ad5984f0…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143451`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002056) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:d02a59402084f531…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143452`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002057) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:63ed2b896c2c1212…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143454`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002059) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:45c2246949998ef4…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143453`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002058) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:8515dfb96a449a62…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143455`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002060) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:b8d0ed7ad3a532f4…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143457`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002062) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:7454a643b0133c48…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143456`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002061) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:9d4d113eb8c33e3a…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143458`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002063) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:db421a8bb1ec4591…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143459`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002064) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:90cded5ab37346ba…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143461`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002066) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:67e083ef4c8176d0…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143460`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002065) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:1fb5c9ba39414927…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143463`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002068) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:9a713438d7ba5e70…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143462`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002067) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:8f52d1938d26d129…` |
| `2026-12-05 04:27Z` | [`CVE-2026-143464`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002069) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:8eae2479a44225f0…` |
| `2026-12-05 03:23Z` | [`CVE-2026-143402`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000546) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:5dac8c0dabbbdd34…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-05 13:37Z` | [`CVE-2026-135150`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00029938) | 🔴 `CRITICAL` (9.1) | `EXPR-NGINX-HTTP-HARDENING` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150 |
| `2026-12-05 13:37Z` | [`CVE-2026-135133`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030174) | 🟠 `HIGH` (8.2) | `EXPR-PHP-RUNTIME-GUARD` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135133 |
| `2026-12-05 13:37Z` | [`CVE-2026-136724`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030417) | 🟠 `HIGH` (8.2) | `EXPR-PHP-RUNTIME-GUARD` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-136724 |
| `2026-12-05 13:37Z` | [`CVE-2026-112788`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030454) | 🔴 `CRITICAL` (9.8) | `EXPR-CONTAINER-RUNTIME-ISOLATION` | `GATE:1:2:1:0:1` | UNSUPPORTED: Application dependency advisory CVE-2026-112788 requires manual application-level upgrade |
| `2026-12-05 13:37Z` | [`CVE-2026-137090`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030465) | 🔴 `CRITICAL` (9.8) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-137090 |
| `2026-12-05 13:37Z` | [`CVE-2026-137056`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00030722) | 🟠 `HIGH` (8.2) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-137056 |
| `2026-12-05 13:37Z` | [`CVE-2026-81336`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00031033) | 🟠 `HIGH` (8.2) | `EXPR-GIT-PROTOCOL-LOCKDOWN` | `GATE:1:2:1:0:1` | UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-81336 |
| `2026-12-05 13:37Z` | [`UVI-2026-11-00031368`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00031368) | 🟠 `HIGH` (7.8) | `EXPR-PERIMETER-IP-BLOCKLIST` | `GATE:1:2:1:0:1` | INSUFFICIENT_EVIDENCE: No concrete IoC indicators embedded in digest UVI-2026-11-00031368 |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-05` | 44 | **44** | 52 | `███████` |
| `2026-12-04` | 6 | **38** | 0 | `███████` |
| `2026-12-03` | 111 | **134** | 0 | `█████████` |
| `2026-12-02` | 77 | **57** | 0 | `████████` |
| `2026-12-01` | 58 | **5,685** | 0 | `████████████████` |
| `2026-11-30` | 80 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |
| `2026-11-27` | 16 | **0** | 0 | `·` |
| `2026-11-26` | 62 | **0** | 0 | `·` |
| `2026-11-25` | 180 | **119** | 0 | `█████████` |
| `2026-11-24` | 903 | **901** | 0 | `█████████████` |
| `2026-11-23` | 260 | **174** | 0 | `██████████` |
| `2026-11-22` | 132 | **132** | 0 | `█████████` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **2,690** | `2026-12-05 04:27Z` |
| `EXPR-KERNEL-MEMORY-BOUNDARY` | `linux-kernel` | **2,428** | `2026-11-18` |
| `NEURAL-EXECVE_PRIVILEGE_LOCKDOWN` | `runtime-policy` | **2,179** | `2026-11-25` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **1,324** | `2026-12-01 18:17Z` |
| `EXPR-PHP-RUNTIME-GUARD` | `php` | **710** | `2026-12-01 17:50Z` |
| `NEURAL-MEMORY_BOUNDARY_GUARD` | `runtime-policy` | **318** | `2026-11-25` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **194** | `2026-12-01 17:30Z` |
| `EXPR-PYTHON-RUNTIME-POLICY` | `python` | **190** | `2026-11-25 01:00Z` |
| `EXPR-WEBKIT2GTK3-PACKAGE-UPGRADE` | `webkit2gtk3` | **180** | `2026-12-01 17:12Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **159** | `2026-12-03 13:22Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **120** | `2026-12-03 01:12Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **113** | `2026-12-04 06:15Z` |
| `EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `thunderbird` | **112** | `2026-12-01 18:11Z` |
| `NEURAL-FS_TRAVERSAL_CHROOT_GUARD` | `runtime-policy` | **104** | `2026-11-25` |
| `EXPR-XEN-PACKAGE-UPGRADE` | `xen` | **92** | `2026-12-04 03:17Z` |

---

## 6. Multi-OS Validation Lab Matrix

Pending Vantage FBOMs are tested across isolated Linux distribution sandboxes and a live FreeBSD QEMU VM (plus the 4 vetted production distributions verified independently via GitHub Actions 9-Gate CI):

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
| `vm-centos-7` | CentOS Linux 7 / RHEL 7 (Legacy EL7) | `yum` | Extended Linux Matrix (Continuous Lab) |
| `vm-suse` | SUSE Linux Enterprise / openSUSE Leap 15.6 | `zypper` | Extended Linux Matrix (Continuous Lab) |
| `vm-suse-155` | openSUSE Leap 15.5 | `zypper` | Extended Linux Matrix (Continuous Lab) |
| `vm-suse-154` | openSUSE Leap 15.4 | `zypper` | Extended Linux Matrix (Continuous Lab) |
| `vm-suse-153` | openSUSE Leap 15.3 | `zypper` | Extended Linux Matrix (Continuous Lab) |
| `vm-arch` | Arch Linux Rolling | `pacman` | Extended Linux Matrix (Continuous Lab) |
| `vm-alpine` | Alpine Linux v3.20 / Wolfi | `apk` | Vetted Linux (Continuous Lab + 9-Gate CI) |
| `vm-alpine-319` | Alpine Linux v3.19 | `apk` | Extended Linux Matrix (Continuous Lab) |
| `vm-alpine-318` | Alpine Linux v3.18 | `apk` | Extended Linux Matrix (Continuous Lab) |
| `vm-alpine-317` | Alpine Linux v3.17 | `apk` | Extended Linux Matrix (Continuous Lab) |
| `vm-freebsd` | FreeBSD 15.1-RELEASE-p6 (Sovereign) | `pkg` | BSD QEMU VM (Continuous Lab) |
| `exultia-ws2019` | Windows Server 2019 Datacenter (1809 / Build 17763) | `wua-com` | Windows Server Hyper-V (Fleet Descriptor) |
| `exultia-ws2022` | Windows Server 2022 Datacenter (21H2 / Build 20348) | `wua-com` | Windows Server Hyper-V (Fleet Descriptor) |
| `exultia-ws2025` | Windows Server 2025 Datacenter (24H2 / Build 26100) | `wua-com` | Windows Server Hyper-V (Fleet Descriptor) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>UVI-2026-12-00001871</code> (<code>EXPR-PERIMETER-IP-BLOCKLIST</code>, verified <code>2026-12-05 00:46Z</code>)</summary>

- **Advisory:** `UVI-2026-12-00001871` — IPSum Multi-Blacklist Aggressor Digest (2026-12-05): 2,500 Host IPs (Max Score: 11/30+) (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00001871](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001871) | **SHA-256:** `sha256:07c37f4ff41f3bd4c3000f706…`
- **Sandbox Verdict:** `21 PASSED` · `0 FAILED` · `3 N/A`

```text
[PASSED] vm-ubuntu        | GATE:1:0:0:0:1     |    763ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 763ms
[PASSED] vm-debian        | GATE:1:0:0:0:1     |    871ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 871ms
[PASSED] vm-rocky         | GATE:1:0:0:0:1     |   1438ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 1438ms
[PASSED] vm-alpine        | GATE:1:0:0:0:1     |   1010ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 1010ms
[PASSED] vm-suse          | GATE:1:0:0:0:1     |   1251ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 1251ms
[PASSED] vm-arch          | GATE:1:0:0:0:1     |   1459ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 1459ms
[PASSED] vm-freebsd       | GATE:1:0:0:0:1     |   4391ms | [vm-freebsd] (FreeBSD 15.1-RELEASE-p6 (Sovereign)) 5-step gate GATE:1:0:0:0:1 passed in 4391ms
[PASSED] vm-ubuntu-2204   | GATE:1:0:0:0:1     |   1102ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) 5-step gate GATE:1:0:0:0:1 passed in 1102ms
[PASSED] vm-debian-11     | GATE:1:0:0:0:1     |   1368ms | [vm-debian-11] (Debian GNU/Linux 11 (Bullseye)) 5-step gate GATE:1:0:0:0:1 passed in 1368ms
[PASSED] vm-rocky-8       | GATE:1:0:0:0:1     |   1636ms | [vm-rocky-8] (Rocky Linux 8 / RHEL 8 (Green Obsidian)) 5-step gate GATE:1:0:0:0:1 passed in 1636ms
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-88822</code> (<code>EXPR-OPENSSL-CRYPTO-POLICY</code>, verified <code>2026-12-04 06:15Z</code>)</summary>

- **Advisory:** `CVE-2026-88822` — openssl (openssl) Debian security update (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91088822](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91088822) | **SHA-256:** `sha256:af228fcd41bf4198dea17a2e6…`
- **Sandbox Verdict:** `21 PASSED` · `0 FAILED` · `3 N/A`

```text
[PASSED] vm-ubuntu        | GATE:0:0:0:0:0     |  33585ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) sh -n OK; package check/upgrade verified in 33585ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... openssl is already the newest version (3.0.13-0ubuntu3.18...
[PASSED] vm-debian        | GATE:0:0:0:0:0     |  21265ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) sh -n OK; package check/upgrade verified in 21265ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... openssl is already the newest version (3.0.22-1~deb12u2). li...
[PASSED] vm-rocky         | GATE:0:0:0:0:0     |   8850ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) sh -n OK; package check/upgrade verified in 8850ms (GATE:0:0:0:0:0); Last metadata expiration check: 3:41:35 ago on Fri Dec 4 02:32:25 2026. Dependencies resolved. Nothing to do. Complete!
[PASSED] vm-alpine        | GATE:0:0:0:0:0     |  15116ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) sh -n OK; package check/upgrade verified in 15116ms (GATE:0:0:0:0:0); fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/main/x86_64/APKINDEX.tar.gz fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/community/x86_64/A...
[PASSED] vm-suse          | GATE:0:0:0:0:0     |  72404ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) sh -n OK; package check/upgrade verified in 72404ms (GATE:0:0:0:0:0); Loading repository data... Warning: Repository 'Update repository of openSUSE Backports' metadata expired since 2026-07-10 11:19:15...
[PASSED] vm-arch          | GATE:0:0:0:0:0     |   8730ms | [vm-arch] (Arch Linux Rolling) sh -n OK; package check/upgrade verified in 8730ms (GATE:0:0:0:0:0); :: Synchronizing package databases... core downloading... extra downloading... warning: openssl-4.1.1-1 is up to date -- reinstalling resolving dependencies..
[PASSED] vm-freebsd       | GATE:1:0:1:0:1     |  16433ms | [vm-freebsd] (FreeBSD 15.1-RELEASE-p6 (Sovereign)) sh -n OK; apply=0, verify=1, repoMatches=1; NOT_APPLICABLE: target package not installed
[PASSED] vm-ubuntu-2204   | GATE:0:0:0:0:0     |  41781ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) sh -n OK; package check/upgrade verified in 41781ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... libssl3 is already the newest version (3.0.2-0ubunt...
[PASSED] vm-debian-11     | GATE:0:0:0:0:0     |  20289ms | [vm-debian-11] (Debian GNU/Linux 11 (Bullseye)) sh -n OK; package check/upgrade verified in 20289ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... openssl is already the newest version (1.1.1w-0+deb11u8)....
[PASSED] vm-rocky-8       | GATE:0:0:0:0:0     |  27247ms | [vm-rocky-8] (Rocky Linux 8 / RHEL 8 (Green Obsidian)) sh -n OK; package check/upgrade verified in 27247ms (GATE:0:0:0:0:0); Last metadata expiration check: 3:56:43 ago on Fri Dec 4 02:17:20 2026. Dependencies resolved. Nothing to do. Complete!
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-143450</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-05 04:27Z</code>)</summary>

- **Advisory:** `CVE-2026-143450` — CVE-2026-143450 - wifi: ath12k: fix out-of-bounds access on TX stats arrays (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00002055](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00002055) | **SHA-256:** `sha256:2d3da5b3ad5984f0ae5a6af71…`
- **Sandbox Verdict:** `20 PASSED` · `0 FAILED` · `4 N/A`

```text
[PASSED] vm-ubuntu        | GATE:127:0:127:0:127 |   8954ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-debian        | GATE:127:0:127:0:127 |   5561ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-rocky         | GATE:1:0:1:0:1     |   4032ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
[PASSED] vm-alpine        | GATE:127:0:127:0:127 |   1765ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) sh -n OK; apply=0, verify=127, repoMatches=0; NOT_APPLICABLE: target package not installed
[PASSED] vm-suse          | GATE:1:0:1:0:1     |  24953ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
[PASSED] vm-arch          | GATE:1:0:1:0:1     |   1402ms | [vm-arch] (Arch Linux Rolling) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
[N/A   ] vm-freebsd       | N/A                |      0ms | [vm-freebsd] (FreeBSD 15.1-RELEASE-p6 (Sovereign)) N/A — Fix (kernel) is NOT_APPLICABLE on FreeBSD.
[PASSED] vm-ubuntu-2204   | GATE:127:0:127:0:127 |  12431ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-debian-11     | GATE:127:0:127:0:127 |   8612ms | [vm-debian-11] (Debian GNU/Linux 11 (Bullseye)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-rocky-8       | GATE:1:0:1:0:1     |  11562ms | [vm-rocky-8] (Rocky Linux 8 / RHEL 8 (Green Obsidian)) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-135150</code> (<code>EXPR-NGINX-HTTP-HARDENING</code>, verified <code>2026-12-05 13:37Z</code>)</summary>

- **Advisory:** `CVE-2026-135150` — CVE-2026-135150: Eclipse Foundation Eclipse Ditto (CWE-290: Authentication Bypass by Spoofing) (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00029938](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00029938) | **SHA-256:** `sha256:78b059c6eab68dbe3679ac80f…`
- **Sandbox Verdict:** `0 PASSED` · `21 FAILED` · `3 N/A`

```text
[FAILED] vm-ubuntu        | GATE:1:2:1:0:1     |    358ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-debian        | GATE:1:2:1:0:1     |   1098ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-rocky         | GATE:1:2:1:0:1     |    304ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-alpine        | GATE:1:2:1:0:1     |    240ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-suse          | GATE:1:2:1:0:1     |    322ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-arch          | GATE:1:2:1:0:1     |    321ms | [vm-arch] (Arch Linux Rolling) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-freebsd       | GATE:1:2:1:0:1     |   1449ms | [vm-freebsd] (FreeBSD 15.1-RELEASE-p6 (Sovereign)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-ubuntu-2204   | GATE:1:2:1:0:1     |    273ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-debian-11     | GATE:1:2:1:0:1     |    304ms | [vm-debian-11] (Debian GNU/Linux 11 (Bullseye)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
[FAILED] vm-rocky-8       | GATE:1:2:1:0:1     |    358ms | [vm-rocky-8] (Rocky Linux 8 / RHEL 8 (Green Obsidian)) Gate GATE:1:2:1:0:1 failed (syn=True, apply_out='UNSUPPORTED: No verified OS package or CVE-specific mitigation for CVE-2026-135150', ver_out='')
```

</details>

---

## 8. Independently Spot-Check Any Entry (Zero Trust Required)

Don't take a committed Markdown file at face value — every number above can be checked directly against live `https://exultia.tech` APIs or reproduced on your own Linux machine in under 60 seconds:

```bash
# 1. Fetch this exact live lab validation dataset directly from exultia.tech
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'

# 2. Inspect any individual Fix Bill of Materials (FBOM-1.0) proof record
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000242' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
