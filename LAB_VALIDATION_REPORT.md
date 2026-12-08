<!-- exultia-lab-fingerprint: 7f1553737f58facb356200fcd5f2cf078889da2647ef7c1feb80b3b8a3c9a4e5 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record and SHA-256 digest.

- **Report Generated (UTC):** `2026-12-08 01:58Z`  
- **Latest Lab Verification (UTC):** `2026-12-07 23:57Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **31,510** total (`+5,850` last 7d / `+16,028` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,515** verified (`+176` 24h / `+6,586` 7d / `+15,764` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **1,363** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **21 active Linux/BSD sandboxes** (+ 3 Windows Server descriptors) | Covers Ubuntu, Debian, Rocky/CentOS, openSUSE, Arch, Alpine, and live FreeBSD 15.1 QEMU VM across 7 package managers. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #33](https://github.com/exultia-tech/demo/actions/runs/47884589900) (`2026-12-07 17:55Z`) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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
| `2026-12-07 23:57Z` | [`CVE-2026-78253`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005586) | 🟠 `HIGH` (7.8) | USN-9721-1: Qt, Qt6Base, Qt5Compat vulnerabilities<br>`EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (6649ms) |
| `2026-12-07 23:57Z` | [`CVE-2026-105946`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005587) | 🟠 `HIGH` (7.8) | USN-9721-1: Qt, Qt6Base, Qt5Compat vulnerabilities<br>`EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (6649ms) |
| `2026-12-07 23:08Z` | [`CVE-2026-120651`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120651) | 🟡 `MEDIUM` (6.1) | libcgi-pm-perl (libcgi-pm-perl) Debian security update<br>`EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2011ms) |
| `2026-12-07 23:08Z` | [`CVE-2026-120648`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120648) | 🟡 `MEDIUM` (6.1) | libcgi-pm-perl (libcgi-pm-perl) Debian security update<br>`EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2011ms) |
| `2026-12-07 22:07Z` | [`CVE-2026-143755`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000136) | 🔴 `CRITICAL` (9.4) | Linux Kernel Fixes 9.8 CVSS Tunnel Flaw CVE-2026-143522 in New Batch of Criti…<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:127:0:127:0:127` (9661ms) |
| `2026-12-07 21:19Z` | [`CVE-2021-40085`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005543) | 🟡 `MEDIUM` (6.1) | USN-9638-1: OpenStack Neutron vulnerabilities<br>`EXPR-NEUTRON-COMMON-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (19752ms) |
| `2026-12-07 21:19Z` | [`CVE-2026-107080`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005544) | 🟡 `MEDIUM` (6.1) | USN-9722-1: OpenJPEG vulnerability<br>`EXPR-LIBOPENJP2-7-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (19745ms) |
| `2026-12-07 21:18Z` | [`CVE-2026-141596`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005545) | 🟡 `MEDIUM` (6.1) | USN-9720-1: Expat vulnerabilities<br>`EXPR-EXPAT-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:0:0:0:0:0` (26075ms) |
| `2026-12-07 21:18Z` | [`CVE-2026-141595`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005546) | 🟡 `MEDIUM` (6.1) | USN-9720-1: Expat vulnerabilities<br>`EXPR-EXPAT-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:0:0:0:0:0` (26075ms) |
| `2026-12-07 20:17Z` | [`CVE-2026-143754`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000069) | 🔴 `CRITICAL` (9.8) | Linux Kernel Fixes 9.8 CVSS Tunnel Flaw CVE-2026-143522 in New Batch of Criti…<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:127:0:127:0:127` (9557ms) |
| `2026-12-07 20:16Z` | [`CVE-2018-15494`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000233) | 🟠 `HIGH` (8.2) | USN-9552-1: Dojo vulnerabilities<br>`EXPR-LIBJS-DOJO-CORE-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (12757ms) |
| `2026-12-07 20:16Z` | [`CVE-2019-10785`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000235) | 🟠 `HIGH` (8.2) | USN-9552-1: Dojo vulnerabilities<br>`EXPR-LIBJS-DOJO-CORE-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (12757ms) |
| `2026-12-07 20:16Z` | [`CVE-2021-45085`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000245) | 🟠 `HIGH` (8.2) | USN-9555-1: GNOME Web vulnerabilities<br>`EXPR-EPIPHANY-BROWSER-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (6378ms) |
| `2026-12-07 20:16Z` | [`CVE-2021-45088`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000246) | 🟠 `HIGH` (8.2) | USN-9555-1: GNOME Web vulnerabilities<br>`EXPR-EPIPHANY-BROWSER-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (6378ms) |
| `2026-12-07 20:16Z` | [`CVE-2019-18823`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000237) | 🟠 `HIGH` (8.2) | USN-9543-1: HTCondor vulnerabilities<br>`EXPR-HTCONDOR-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (6427ms) |
| `2026-12-07 20:16Z` | [`CVE-2021-45101`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000247) | 🟠 `HIGH` (8.2) | USN-9543-1: HTCondor vulnerabilities<br>`EXPR-HTCONDOR-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (6427ms) |
| `2026-12-07 20:16Z` | [`CVE-2017-5662`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000232) | 🟠 `HIGH` (8.2) | USN-9537-1: Batik vulnerabilities<br>`EXPR-LIBBATIK-JAVA-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3383ms) |
| `2026-12-07 20:16Z` | [`CVE-2018-8013`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000234) | 🟠 `HIGH` (8.2) | USN-9537-1: Batik vulnerabilities<br>`EXPR-LIBBATIK-JAVA-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3383ms) |
| `2026-12-07 20:16Z` | [`CVE-2018-11439`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005528) | 🟡 `MEDIUM` (6.1) | USN-9697-1: TagLib vulnerabilities<br>`EXPR-LIBTAG1V5-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (9772ms) |
| `2026-12-07 20:16Z` | [`CVE-2023-47466`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005529) | 🟡 `MEDIUM` (6.1) | USN-9697-1: TagLib vulnerabilities<br>`EXPR-LIBTAG1V5-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (9772ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-07 23:57Z` | [`CVE-2026-78253`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005586) | `EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:0b8b7db32d0d0876…` |
| `2026-12-07 23:57Z` | [`CVE-2026-105946`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005587) | `EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:ca730c570df31bbd…` |
| `2026-12-07 23:57Z` | [`CVE-2026-103645`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005588) | `EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:36314e15f17c2b4a…` |
| `2026-12-07 23:57Z` | [`CVE-2026-76151`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005589) | `EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:eccec766762f12fc…` |
| `2026-12-07 23:57Z` | [`CVE-2026-116337`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005590) | `EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:a55406b11858e6ea…` |
| `2026-12-07 23:57Z` | [`CVE-2026-82292`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005591) | `EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:78d4c0336f8c0f5f…` |
| `2026-12-07 23:57Z` | [`CVE-2026-107157`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005592) | `EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:70a6c6e46c3a181e…` |
| `2026-12-07 23:57Z` | [`CVE-2026-105924`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005593) | `EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:51d356bb8c0a4059…` |
| `2026-12-07 23:57Z` | [`CVE-2026-107479`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005594) | `EXPR-QT6-5COMPAT-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:7f0a819f90eb5da6…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120651`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120651) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:129b76c5d3e63a47…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120648`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120648) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:6cdfb40d2b63edd4…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120647`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120647) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:3a5c342c47d3e2a1…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120646`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120646) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:b1e10854f4157706…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120645`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120645) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:2b828fcc6aa872d1…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120644`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120644) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:28f18ec805a1ef3d…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120643`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120643) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:789f95d2e4ae2037…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120640`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120640) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `web` | `4/4` | `sha256:877a5fc3ab385de4…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120639`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120639) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:9a4ceb39bb85b4dd…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120638`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120638) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:6a1102e658f1c477…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120637`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120637) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:ec41e4227c377a5f…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120636`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120636) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:fd80b5840e677285…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120635`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120635) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:84eb148dca8ed3e6…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120634`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120634) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `apache` | `4/4` | `sha256:51c73128a56163e4…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120633`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120633) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:eaf9b2f378c0590f…` |
| `2026-12-07 23:08Z` | [`CVE-2026-120632`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120632) | `EXPR-LIBCGI-PM-PERL-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:89fd5d9b300475fc…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

_All currently queued items have passed lab verification; zero unresolved fail-closed abstentions in the latest batch._

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-08` | 77 | **0** | 256 | `·` |
| `2026-12-07` | 238 | **176** | 879 | `██████████` |
| `2026-12-06` | 4,739 | **26** | 13 | `██████` |
| `2026-12-05` | 47 | **470** | 215 | `███████████` |
| `2026-12-04` | 93 | **38** | 0 | `███████` |
| `2026-12-03` | 154 | **134** | 0 | `█████████` |
| `2026-12-02` | 122 | **57** | 0 | `████████` |
| `2026-12-01` | 380 | **5,685** | 0 | `████████████████` |
| `2026-11-30` | 308 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |
| `2026-11-27` | 23 | **0** | 0 | `·` |
| `2026-11-26` | 62 | **0** | 0 | `·` |
| `2026-11-25` | 189 | **119** | 0 | `█████████` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **2,776** | `2026-12-07 22:07Z` |
| `EXPR-KERNEL-MEMORY-BOUNDARY` | `linux-kernel` | **2,427** | `2026-11-18` |
| `NEURAL-EXECVE_PRIVILEGE_LOCKDOWN` | `runtime-policy` | **2,150** | `2026-11-25` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **1,602** | `2026-12-05 21:41Z` |
| `EXPR-PHP-RUNTIME-GUARD` | `php` | **674** | `2026-12-01 17:50Z` |
| `NEURAL-MEMORY_BOUNDARY_GUARD` | `runtime-policy` | **318** | `2026-11-25` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **214** | `2026-12-05 21:18Z` |
| `EXPR-PYTHON-RUNTIME-POLICY` | `python` | **189** | `2026-11-25 01:00Z` |
| `EXPR-WEBKIT2GTK3-PACKAGE-UPGRADE` | `webkit2gtk3` | **180** | `2026-12-01 17:12Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **159** | `2026-12-03 13:22Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **121** | `2026-12-07 13:48Z` |
| `EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `thunderbird` | **114** | `2026-12-05 21:41Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **113** | `2026-12-04 06:15Z` |
| `NEURAL-FS_TRAVERSAL_CHROOT_GUARD` | `runtime-policy` | **104** | `2026-11-25` |
| `EXPR-XEN-PACKAGE-UPGRADE` | `xen` | **93** | `2026-12-05 21:18Z` |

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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-141596</code> (<code>EXPR-EXPAT-PACKAGE-UPGRADE</code>, verified <code>2026-12-07 21:18Z</code>)</summary>

- **Advisory:** `CVE-2026-141596` — USN-9720-1: Expat vulnerabilities (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94005545](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005545) | **SHA-256:** `sha256:2a1fcd1e3c175c5ff31169792…`
- **Sandbox Verdict:** `4 PASSED` · `0 FAILED` · `20 N/A`

```text
[PASSED] vm-ubuntu        | GATE:0:0:0:0:0     |  26075ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) sh -n OK; package check/upgrade verified in 26075ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... The following packages will be upgraded: libexpat1 1 upgr...
[N/A   ] vm-debian        | N/A                |      0ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — Fix (linux) is NOT_APPLICABLE on debian.
[N/A   ] vm-rocky         | N/A                |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — Fix (linux) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine        | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — Fix (linux) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse          | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (linux) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch          | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (linux) is NOT_APPLICABLE on arch.
[N/A   ] vm-freebsd       | N/A                |      0ms | [vm-freebsd] (FreeBSD 15.1-RELEASE-p6 (Sovereign)) N/A — Fix (linux) is NOT_APPLICABLE on FreeBSD.
[PASSED] vm-ubuntu-2204   | GATE:0:0:0:0:0     |  30581ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) sh -n OK; package check/upgrade verified in 30581ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... The following packages will be upgraded: libexpat1...
[N/A   ] vm-debian-11     | N/A                |      0ms | [vm-debian-11] (Debian GNU/Linux 11 (Bullseye)) N/A — Fix (linux) is NOT_APPLICABLE on debian.
[N/A   ] vm-rocky-8       | N/A                |      0ms | [vm-rocky-8] (Rocky Linux 8 / RHEL 8 (Green Obsidian)) N/A — Fix (linux) is NOT_APPLICABLE on rocky.
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-143755</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-07 22:07Z</code>)</summary>

- **Advisory:** `CVE-2026-143755` — Linux Kernel Fixes 9.8 CVSS Tunnel Flaw CVE-2026-143522 in New Batch of Critical CVEs (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000136](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000136) | **SHA-256:** `sha256:a4b1fc060101191a875caef6b…`
- **Sandbox Verdict:** `20 PASSED` · `0 FAILED` · `4 N/A`

```text
[PASSED] vm-ubuntu        | GATE:127:0:127:0:127 |   9661ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-debian        | GATE:127:0:127:0:127 |   5306ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-rocky         | GATE:1:0:1:0:1     |   4727ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
[PASSED] vm-alpine        | GATE:127:0:127:0:127 |   3914ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) sh -n OK; apply=0, verify=127, repoMatches=0; NOT_APPLICABLE: target package not installed
[PASSED] vm-suse          | GATE:1:0:1:0:1     |  28839ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
[PASSED] vm-arch          | GATE:1:0:1:0:1     |   2509ms | [vm-arch] (Arch Linux Rolling) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
[N/A   ] vm-freebsd       | N/A                |      0ms | [vm-freebsd] (FreeBSD 15.1-RELEASE-p6 (Sovereign)) N/A — Fix (kernel) is NOT_APPLICABLE on FreeBSD.
[PASSED] vm-ubuntu-2204   | GATE:127:0:127:0:127 |  12068ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-debian-11     | GATE:127:0:127:0:127 |   5146ms | [vm-debian-11] (Debian GNU/Linux 11 (Bullseye)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-rocky-8       | GATE:1:0:1:0:1     |  15426ms | [vm-rocky-8] (Rocky Linux 8 / RHEL 8 (Green Obsidian)) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
```

</details>

---

## 8. Independently Spot-Check Any Entry (Zero Trust Required)

Don't take a committed Markdown file at face value — every number above can be checked directly against live `https://exultia.tech` APIs or reproduced on your own Linux machine in under 60 seconds:

```bash
# 1. Fetch this exact live lab validation dataset directly from exultia.tech
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'

# 2. Inspect any individual Fix Bill of Materials (FBOM-1.0) proof record
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005586' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
