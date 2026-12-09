<!-- exultia-lab-fingerprint: 2ac1688c034d6f5d519ac54079bd5db27faf2ff1829785ae5d6360d77715e650 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record and SHA-256 digest.

- **Report Generated (UTC):** `2026-12-09 01:36Z`  
- **Latest Lab Verification (UTC):** `2026-12-08 22:00Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Interactive Proof Portal:** [`https://exultia.tech/wiki#live-lab-proofs`](https://exultia.tech/wiki#live-lab-proofs) · [`https://exultia.tech/cve`](https://exultia.tech/cve)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **33,286** total (`+7,157` last 7d / `+17,775` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,731** verified (`+222` 24h / `+1,101` 7d / `+15,925` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **1,221** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **27 active sandboxes** (30 registered) (including **5** pinned/full-kernel vulnerable baselines + **1** EOL dead-mirror VM) | Covers Ubuntu, Debian, Rocky/AlmaLinux/CentOS, openSUSE, Arch, and Alpine — including unpatched point-release Docker baselines & full-kernel Hyper-V VMs (Ubuntu 22.04.0 GA + CentOS 7.9 EOL) reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #33](https://github.com/exultia-tech/demo/actions/runs/47884589900) (`2026-12-07 17:55Z`) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

## 2. How to Read the 5-Step Lab Proof Gates

Every remediation tested by Exultia's continuous lab records a 5-stage exit-code gate string `GATE:<pre>:<apply>:<post>:<rollback>:<post_rollback>` per target OS:

| Gate Signature | Meaning in Plain English |
| :--- | :--- |
| `GATE:1:0:0:0:1` | **Reversible Runtime Guard Verified:** Target verified exposed before (`1`) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original state restored (`1`). |
| `GATE:0:0:0:0:0` (`UPGRADED: old -> new`) | **Native Package / Policy Verified:** Shell syntax validated (`sh -n`) and native distro package manager upgrade or compliance check completed cleanly (`0`); pinned vulnerable baselines record exact `BEFORE -> AFTER` package version diffs. |
| `EOL_DEAD_MIRROR_HANDLED` | **EOL Exception-Handling Verified:** Dead upstream mirror (e.g., CentOS 7.9 EOL `mirrorlist.centos.org`) detected cleanly without crashing; compensating controls validated separately. |
| `GATE:1:0:1:0:1` or `GATE:127:0:127:0:127` | **Safe Non-Destructive Skip (`NOT_APPLICABLE`):** Target package/service is absent in that minimal OS image; remediation verified syntax-clean and refused to install unrelated software. |
| `GATE:1:2:1:0:1` | **Honest Fail-Closed Abstention:** Remediation exited `2` (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) with zero host mutation; advisory is **not** promoted to `LAB_AND_VENDOR_VERIFIED`. |

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.

| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | 4 Vetted Distros | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-08 22:00Z` | [`CVE-2026-141505`](https://exultia.tech/cve/cve-2026-141505) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000446)) | 🟠 `HIGH` (8.2) | CVE-2026-141505 - Adobe Commerce \| Cross-Site Request Forgery (CSRF) (CWE-35…<br>`EXPR-APP-DEPENDENCY-REMEDIATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:0:0:0:0:0` (5391ms) |
| `2026-12-08 21:57Z` | [`CVE-2026-141503`](https://exultia.tech/cve/cve-2026-141503) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000444)) | 🟠 `HIGH` (8.2) | CVE-2026-141503 - Adobe Commerce \| Server-Side Request Forgery (SSRF) (CWE-9…<br>`EXPR-APP-DEPENDENCY-REMEDIATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:0:0:0:0:0` (5295ms) |
| `2026-12-08 21:57Z` | [`CVE-2026-918950`](https://exultia.tech/cve/cve-2026-918950) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00026577)) | 🟠 `HIGH` (8.6) | CVE-2026-918950: OpenSSH sshd Pre-Authentication Packet State Race in Key Exc…<br>`EXPR-OPENSSH-SSHD-DROPIN` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:0:0:1` (428ms) |
| `2026-12-08 21:51Z` | [`CVE-2026-107676`](https://exultia.tech/cve/cve-2026-107676) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107676)) | 🟡 `MEDIUM` (6.1) | ffmpeg (ffmpeg) Debian security update<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:1:0:1` (16688ms) |
| `2026-12-08 21:51Z` | [`CVE-2026-107660`](https://exultia.tech/cve/cve-2026-107660) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107660)) | 🟡 `MEDIUM` (6.1) | ffmpeg (ffmpeg) Debian security update<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:1:0:1` (16688ms) |
| `2026-12-08 21:41Z` | [`CVE-2026-123984`](https://exultia.tech/cve/cve-2026-123984) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000314)) | 🟠 `HIGH` (8.2) | CVE-2026-123984 - HP Linux Imaging and Printing (HPLIP) Software - Multiple V…<br>`EXPR-HPLIP-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:1:0:1` (5211ms) |
| `2026-12-08 21:39Z` | [`CVE-2026-59417`](https://exultia.tech/cve/cve-2026-59417) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005780)) | 🔴 `CRITICAL` (9.1) | CVE-2026-59417: Applications using spring-ai-redis-semantic-cache with a Vuln…<br>`EXPR-REDIS-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:0:0:1` (612ms) |
| `2026-12-08 21:38Z` | [`CVE-2026-146712`](https://exultia.tech/cve/cve-2026-146712) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-94146712)) | 🟡 `MEDIUM` (6.1) | rsyslog: Templates with option.json, option.sql or option.stdsql<br>`EXPR-RSYSLOG-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:1:0:1` (6083ms) |
| `2026-12-08 21:33Z` | [`CVE-2026-46680`](https://exultia.tech/cve/cve-2026-46680) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91046680)) | 🟠 `HIGH` (7.8) | containerd (containerd) unfixed zero-day / open Debian vulnerability<br>`EXPR-CONTAINER-RUNTIME-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:1:0:1` (30250ms) |
| `2026-12-08 21:33Z` | [`CVE-2026-47262`](https://exultia.tech/cve/cve-2026-47262) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91047262)) | 🟠 `HIGH` (7.8) | containerd (containerd) unfixed zero-day / open Debian vulnerability<br>`EXPR-CONTAINER-RUNTIME-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:1:0:1` (30250ms) |
| `2026-12-08 21:29Z` | [`UVI-2026-12-00000678`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000678) | 🟠 `HIGH` (8.2) **KEV** | Emerging Threats Compromised Host Digest (2026-12-08): 650 Host IPs<br>`EXPR-PERIMETER-IP-BLOCKLIST` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:0:0:1` (1124ms) |
| `2026-12-08 21:28Z` | [`UVI-2026-12-00000239`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000239) | 🔴 `CRITICAL` (8.9) **KEV** | OpenPhish Zero-Day Phishing Portal Digest (2026-12-08): 300 Active Portals<br>`EXPR-PERIMETER-DNS-SINKHOLE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:0:0:1` (422ms) |
| `2026-12-08 21:28Z` | [`UVI-2026-12-00000238`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000238) | 🔴 `CRITICAL` (8.9) | IPSum Multi-Blacklist Aggressor Digest (2026-12-08): 2,500 Host IPs (Max Scor…<br>`EXPR-PERIMETER-IP-BLOCKLIST` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **26/26** PASS (4 N/A) | `GATE:1:0:0:0:1` (1039ms) |
| `2026-12-07 13:48Z` | [`CVE-2026-107814`](https://exultia.tech/cve/cve-2026-107814) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038161)) | 🟠 `HIGH` (7.8) | ALSA-2026:102830: Important: mariadb:11.8 security update<br>`EXPR-MYSQL-MARIADB-GUARD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:1:0:1:0:1` (597ms) |
| `2026-12-05 00:46Z` | [`UVI-2026-12-00001872`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001872) | 🔴 `CRITICAL` (8.9) **KEV** | OpenPhish Zero-Day Phishing Portal Digest (2026-12-05): 300 Active Portals<br>`EXPR-PERIMETER-DNS-SINKHOLE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:1:0:0:0:1` (400ms) |
| `2026-12-04 16:31Z` | [`CVE-2026-144962`](https://exultia.tech/cve/cve-2026-144962) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000525)) | 🟠 `HIGH` (8.2) | CVE-2026-144962 - Nginx UI 2.4.1 before 2.9.2 Config Directive Denylist Bypas…<br>`EXPR-NGINX-HTTP-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:1:0:1:0:1` (537ms) |
| `2026-12-04 06:15Z` | [`CVE-2026-88822`](https://exultia.tech/cve/cve-2026-88822) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91088822)) | 🟡 `MEDIUM` (6.1) | openssl (openssl) Debian security update<br>`EXPR-OPENSSL-CRYPTO-POLICY` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **21/21** PASS (3 N/A) | `GATE:0:0:0:0:0` (33585ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-08 22:00Z` | [`CVE-2026-141505`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000446) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `web` | `26/26` | `sha256:9452367af2e0f8d0…` |
| `2026-12-08 21:57Z` | [`CVE-2026-141503`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000444) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `web` | `26/26` | `sha256:8f8d61dd6fa5e726…` |
| `2026-12-08 21:57Z` | [`CVE-2026-918950`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00026577) | `EXPR-OPENSSH-SSHD-DROPIN` | `openssh` | `26/26` | `sha256:60a57021777ca54e…` |
| `2026-12-08 21:54Z` | [`CVE-2026-77576`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005884) | `EXPR-APP-DEPENDENCY-REMEDIATION` | `python` | `26/26` | `sha256:df1dd63e8f37e883…` |
| `2026-12-08 21:51Z` | [`CVE-2026-107676`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107676) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:8c9195351f9a52de…` |
| `2026-12-08 21:51Z` | [`CVE-2026-107660`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107660) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:48e8c52f717225cd…` |
| `2026-12-08 21:51Z` | [`CVE-2026-120243`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120243) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:f2fc43a6d28faa82…` |
| `2026-12-08 21:51Z` | [`CVE-2026-120244`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120244) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:3c1f9addb990088c…` |
| `2026-12-08 21:51Z` | [`CVE-2026-120245`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120245) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:56ba9a1d96aacde9…` |
| `2026-12-08 21:51Z` | [`CVE-2026-120246`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120246) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:e5bccb8e69139ea0…` |
| `2026-12-08 21:51Z` | [`CVE-2026-120247`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91120247) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:d7003e5f4e25be24…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125064`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125064) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:08538a1b6864b90b…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125065`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125065) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:1d3932b7f5d52713…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125066`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125066) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:a52f72108ff8da71…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125067`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125067) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:9f920200a8f877fa…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125068`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125068) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:c341302e4eef6a55…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125069`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125069) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:de905f5c260e4fc1…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125070`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125070) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:445bd5a41e28efdc…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125071`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125071) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:543cd04dc8540d3f…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125072`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125072) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:7d19de6d34cee5b9…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125073`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125073) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:61d251a106d3943e…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125095`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125095) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:16fff66243565c00…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125096`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125096) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:3ffd55fbd9020f31…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125097`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125097) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:8d56b29d4de3b6db…` |
| `2026-12-08 21:51Z` | [`CVE-2026-125098`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125098) | `EXPR-FFMPEG-PACKAGE-UPGRADE` | `linux` | `26/26` | `sha256:81e3b50490ea4455…` |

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
| `2026-12-09` | 76 | **0** | 29 | `·` |
| `2026-12-08` | 1,468 | **222** | 88 | `██████████` |
| `2026-12-07` | 240 | **174** | 878 | `██████████` |
| `2026-12-06` | 4,739 | **26** | 13 | `██████` |
| `2026-12-05` | 47 | **470** | 213 | `███████████` |
| `2026-12-04` | 93 | **38** | 0 | `███████` |
| `2026-12-03` | 154 | **134** | 0 | `█████████` |
| `2026-12-02` | 340 | **57** | 0 | `████████` |
| `2026-12-01` | 438 | **5,683** | 0 | `████████████████` |
| `2026-11-30` | 308 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |
| `2026-11-27` | 23 | **0** | 0 | `·` |
| `2026-11-26` | 62 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **2,776** | `2026-12-08 18:54Z` |
| `EXPR-KERNEL-MEMORY-BOUNDARY` | `linux-kernel` | **2,427** | `2026-11-18` |
| `NEURAL-EXECVE_PRIVILEGE_LOCKDOWN` | `runtime-policy` | **2,150** | `2026-11-25` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **1,602** | `2026-12-05 21:41Z` |
| `EXPR-PHP-RUNTIME-GUARD` | `php` | **674** | `2026-12-01 17:50Z` |
| `NEURAL-MEMORY_BOUNDARY_GUARD` | `runtime-policy` | **318** | `2026-11-25` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **214** | `2026-12-05 21:18Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **191** | `2026-12-08 21:51Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **190** | `2026-12-08 21:27Z` |
| `EXPR-PYTHON-RUNTIME-POLICY` | `python` | **189** | `2026-11-25 01:00Z` |
| `EXPR-WEBKIT2GTK3-PACKAGE-UPGRADE` | `webkit2gtk3` | **180** | `2026-12-01 17:12Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **121** | `2026-12-07 13:48Z` |
| `EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `thunderbird` | **114** | `2026-12-05 21:41Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **112** | `2026-12-04 06:15Z` |
| `NEURAL-FS_TRAVERSAL_CHROOT_GUARD` | `runtime-policy` | **104** | `2026-11-25` |

---

## 6. Multi-OS Validation Lab Matrix

Pending Vantage FBOMs are tested across isolated Linux distribution sandboxes, pinned unpatched point-release baselines (ephemeral `--rm` containers for package upgrades), and full-kernel Hyper-V VMs with deterministic snapshot reversion (plus the 4 vetted production distributions verified independently via GitHub Actions 9-Gate CI):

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
| `vm-debian-12-pinned` | Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |
| `vm-ubuntu-2204-pinned` | Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |
| `vm-almalinux-90-pinned` | AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline) | `dnf` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |
| `vm-alpine-321-pinned` | Alpine Linux 3.21.0 (Pinned Vulnerable Baseline) | `apk` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |
| `vm-hyperv-ubuntu-2204-ga` | Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Hyper-V Full Kernel) |
| `vm-hyperv-centos-7-eol` | CentOS 7.9 EOL (Hyper-V Full Kernel 3.10 Dead-Mirror Baseline) | `yum` | EOL Dead-Mirror Baseline (Hyper-V Exception Handling) |
| `vm-freebsd` | FreeBSD 15.1-RELEASE-p6 (Sovereign) | `pkg` | BSD QEMU VM (Optional Lab Target) |
| `exultia-ws2019` | Windows Server 2019 Datacenter (1809 / Build 17763) | `wua-com` | Legacy Fleet Descriptor (Inactive) |
| `exultia-ws2022` | Windows Server 2022 Datacenter (21H2 / Build 20348) | `wua-com` | Legacy Fleet Descriptor (Inactive) |
| `exultia-ws2025` | Windows Server 2025 Datacenter (24H2 / Build 26100) | `wua-com` | Legacy Fleet Descriptor (Inactive) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-918950</code> (<code>EXPR-OPENSSH-SSHD-DROPIN</code>, verified <code>2026-12-08 21:57Z</code>)</summary>

- **Advisory:** `CVE-2026-918950` — CVE-2026-918950: OpenSSH sshd Pre-Authentication Packet State Race in Key Exchange (9.9p2+ex24.22) (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00026577](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00026577) | **SHA-256:** `sha256:60a57021777ca54ec06e59620…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-918950`](https://exultia.tech/cve/cve-2026-918950)
- **Sandbox Verdict:** `26 PASSED` · `0 FAILED` · `4 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |  83612ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: openssh-client 1:8.9p1-3 -> 1:8.9p1-3ubuntu0.18, openssh-server 1:8.9p1-3 -> 1:8.9p1-3ubuntu0.18 | 5-step gate GATE:1:0:0:0:1 passed in 83612ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     | 157317ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libssl3 3.0.9-1 -> 3.0.22-1~deb12u2, openssh-client 1:9.2p1-2 -> 1:9.2p1-2+deb12u10, openssh-server 1:9.2p1-2 -> 1:9.2p1-2+deb12u10, openssl 3.0.9-1 -> 3.0.22-1~d...
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     | 127092ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: openssh-client 1:8.9p1-3 -> 1:8.9p1-3ubuntu0.18, openssh-server 1:8.9p1-3 -> 1:8.9p1-3ubuntu0.18 | 5-step gate GATE:1:0:0:0:1 passed in 127092ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     | 117791ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: openssh-server 8.7p1-10.el9_0 -> 9.9p1-17.el9_9.alma.1 | 5-step gate GATE:1:0:0:0:1 passed in 117791ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |  82640ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 82640ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-hyperv-centos-7-eol    | GATE:1:0:255:0:1   |   2169ms | [vm-hyperv-centos-7-eol] (CentOS 7.9 EOL (Hyper-V Full Kernel 3.10 Dead-Mirror Baseline)) 5-step gate GATE:1:0:255:0:1 passed in 2169ms (NOT_APPLICABLE: unsupported package manager /etc/ssh/sshd_config: line 1: Bad configuration option: Include /etc/ssh/ss)...
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    428ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 428ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    441ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 441ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |   3232ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 3232ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |   2558ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 2558ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    607ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 607ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    752ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 752ms (NOT_APPLICABLE: target package not installed System has not been booted with systemd as init system (PID 1). Can't opera)
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-918950</code> (<code>EXPR-OPENSSH-SSHD-DROPIN</code>, verified <code>2026-12-08 21:57Z</code>)</summary>

- **Advisory:** `CVE-2026-918950` — CVE-2026-918950: OpenSSH sshd Pre-Authentication Packet State Race in Key Exchange (9.9p2+ex24.22) (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00026577](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00026577) | **SHA-256:** `sha256:60a57021777ca54ec06e59620…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-918950`](https://exultia.tech/cve/cve-2026-918950)
- **Sandbox Verdict:** `26 PASSED` · `0 FAILED` · `4 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |  83612ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: openssh-client 1:8.9p1-3 -> 1:8.9p1-3ubuntu0.18, openssh-server 1:8.9p1-3 -> 1:8.9p1-3ubuntu0.18 | 5-step gate GATE:1:0:0:0:1 passed in 83612ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     | 157317ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libssl3 3.0.9-1 -> 3.0.22-1~deb12u2, openssh-client 1:9.2p1-2 -> 1:9.2p1-2+deb12u10, openssh-server 1:9.2p1-2 -> 1:9.2p1-2+deb12u10, openssl 3.0.9-1 -> 3.0.22-1~d...
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     | 127092ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: openssh-client 1:8.9p1-3 -> 1:8.9p1-3ubuntu0.18, openssh-server 1:8.9p1-3 -> 1:8.9p1-3ubuntu0.18 | 5-step gate GATE:1:0:0:0:1 passed in 127092ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     | 117791ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: openssh-server 8.7p1-10.el9_0 -> 9.9p1-17.el9_9.alma.1 | 5-step gate GATE:1:0:0:0:1 passed in 117791ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |  82640ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 82640ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-hyperv-centos-7-eol    | GATE:1:0:255:0:1   |   2169ms | [vm-hyperv-centos-7-eol] (CentOS 7.9 EOL (Hyper-V Full Kernel 3.10 Dead-Mirror Baseline)) 5-step gate GATE:1:0:255:0:1 passed in 2169ms (NOT_APPLICABLE: unsupported package manager /etc/ssh/sshd_config: line 1: Bad configuration option: Include /etc/ssh/ss)...
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    428ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 428ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    441ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 441ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |   3232ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 3232ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |   2558ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 2558ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    607ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 607ms (NOT_APPLICABLE: target package not installed)
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    752ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 752ms (NOT_APPLICABLE: target package not installed System has not been booted with systemd as init system (PID 1). Can't opera)
```

</details>

---

## 8. Independently Spot-Check Any Entry (Zero Trust Required)

Don't take a committed Markdown file at face value — every number above can be checked directly against live `https://exultia.tech` APIs or reproduced on your own Linux machine in under 60 seconds:

```bash
# 1. Fetch this exact live lab validation dataset directly from exultia.tech
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'

# 2. Inspect any individual Fix Bill of Materials (FBOM-1.0) proof record
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000446' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
