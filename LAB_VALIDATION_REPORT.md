<!-- exultia-lab-fingerprint: cfd1be12dbf010e1c5aaef95347da8fafca88673cad4085e39e8a538d4ef2927 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record and SHA-256 digest.

- **Report Generated (UTC):** `2026-12-06 00:04Z`  
- **Latest Lab Verification (UTC):** `2026-12-05 21:43Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **23,822** total (`+424` last 7d / `+10,131` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,314** verified (`+470` 24h / `+6,384` 7d / `+15,571` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **465** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **21 active Linux/BSD sandboxes** (+ 3 Windows Server descriptors) | Covers Ubuntu, Debian, Rocky/CentOS, openSUSE, Arch, Alpine, and live FreeBSD 15.1 QEMU VM across 7 package managers. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #32](https://github.com/exultia-tech/demo/actions/runs/47526874588) (`2026-12-05 13:47Z`) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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
| `2026-12-05 21:43Z` | [`CVE-2026-134790`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91134790) | 🟡 `MEDIUM` (6.1) | symfony (symfony) Debian security update<br>`EXPR-SYMFONY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2843ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-133756`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91133756) | 🟡 `MEDIUM` (6.1) | symfony (symfony) Debian security update<br>`EXPR-SYMFONY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2843ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-127030`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91127030) | 🟡 `MEDIUM` (6.1) | freeradius (freeradius) Debian security update<br>`EXPR-FREERADIUS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3019ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-127029`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91127029) | 🟡 `MEDIUM` (6.1) | freeradius (freeradius) Debian security update<br>`EXPR-FREERADIUS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3019ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-126796`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126796) | 🟡 `MEDIUM` (6.1) | libreoffice (libreoffice) Debian security update<br>`EXPR-LIBREOFFICE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3621ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-126084`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126084) | 🟡 `MEDIUM` (6.1) | rails (rails) Debian security update<br>`EXPR-RAILS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3187ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-126079`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126079) | 🟡 `MEDIUM` (6.1) | rails (rails) Debian security update<br>`EXPR-RAILS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3187ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-124454`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91124454) | 🟡 `MEDIUM` (6.1) | okular (okular) Debian security update<br>`EXPR-OKULAR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3012ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-124728`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91124728) | 🟡 `MEDIUM` (6.1) | pdns (pdns) Debian security update<br>`EXPR-PDNS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2925ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-124727`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91124727) | 🟡 `MEDIUM` (6.1) | pdns (pdns) Debian security update<br>`EXPR-PDNS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2925ms) |
| `2026-12-05 21:41Z` | [`CVE-2026-116799`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91116799) | 🟡 `MEDIUM` (6.1) | libapache2-mod-perl2 (libapache2-mod-perl2) Debian security update<br>`EXPR-LIBAPACHE2-MOD-PERL2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1908ms) |
| `2026-12-05 21:41Z` | [`CVE-2026-116772`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91116772) | 🟡 `MEDIUM` (6.1) | libapache2-mod-perl2 (libapache2-mod-perl2) Debian security update<br>`EXPR-LIBAPACHE2-MOD-PERL2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1908ms) |
| `2026-12-05 21:41Z` | [`CVE-2026-110249`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91110249) | 🟡 `MEDIUM` (6.1) | thunderbird (thunderbird) Debian security update<br>`EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1909ms) |
| `2026-12-05 21:41Z` | [`CVE-2026-110169`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91110169) | 🟡 `MEDIUM` (6.1) | chromium (chromium) Debian security update<br>`EXPR-CHROMIUM-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1928ms) |
| `2026-12-05 21:41Z` | [`CVE-2026-110168`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91110168) | 🟡 `MEDIUM` (6.1) | chromium (chromium) Debian security update<br>`EXPR-CHROMIUM-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1928ms) |
| `2026-12-05 21:32Z` | [`CVE-2026-109378`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91109378) | 🟡 `MEDIUM` (6.1) | spip (spip) Debian security update<br>`EXPR-SPIP-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1971ms) |
| `2026-12-05 21:32Z` | [`CVE-2026-109125`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91109125) | 🟡 `MEDIUM` (6.1) | unbound (unbound) Debian security update<br>`EXPR-UNBOUND-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2013ms) |
| `2026-12-05 21:32Z` | [`CVE-2026-108518`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91108518) | 🟡 `MEDIUM` (6.1) | libdbi-perl (libdbi-perl) Debian security update<br>`EXPR-LIBDBI-PERL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2026ms) |
| `2026-12-05 21:32Z` | [`CVE-2026-108371`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91108371) | 🟡 `MEDIUM` (6.1) | request-tracker5 (request-tracker5) Debian security update<br>`EXPR-REQUEST-TRACKER5-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1963ms) |
| `2026-12-05 21:32Z` | [`CVE-2026-108365`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91108365) | 🟡 `MEDIUM` (6.1) | request-tracker5 (request-tracker5) Debian security update<br>`EXPR-REQUEST-TRACKER5-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1963ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-05 21:43Z` | [`CVE-2026-134790`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91134790) | `EXPR-SYMFONY-PACKAGE-UPGRADE` | `php` | `4/4` | `sha256:a2be4e10a2a71f3a…` |
| `2026-12-05 21:43Z` | [`CVE-2026-133756`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91133756) | `EXPR-SYMFONY-PACKAGE-UPGRADE` | `php` | `4/4` | `sha256:375cdf0421aa0a69…` |
| `2026-12-05 21:43Z` | [`CVE-2026-133754`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91133754) | `EXPR-SYMFONY-PACKAGE-UPGRADE` | `php` | `4/4` | `sha256:e3b773493d70f1e6…` |
| `2026-12-05 21:43Z` | [`CVE-2026-133752`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91133752) | `EXPR-SYMFONY-PACKAGE-UPGRADE` | `php` | `4/4` | `sha256:369ec8a6c1edd04b…` |
| `2026-12-05 21:43Z` | [`CVE-2026-127030`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91127030) | `EXPR-FREERADIUS-PACKAGE-UPGRADE` | `network` | `4/4` | `sha256:25565c9f9514d72f…` |
| `2026-12-05 21:43Z` | [`CVE-2026-127029`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91127029) | `EXPR-FREERADIUS-PACKAGE-UPGRADE` | `network` | `4/4` | `sha256:6a976b30cc59d869…` |
| `2026-12-05 21:43Z` | [`CVE-2026-126796`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126796) | `EXPR-LIBREOFFICE-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:2a8920ddd7449b00…` |
| `2026-12-05 21:43Z` | [`CVE-2026-126084`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126084) | `EXPR-RAILS-PACKAGE-UPGRADE` | `ruby` | `4/4` | `sha256:88d48ca1b28963fd…` |
| `2026-12-05 21:43Z` | [`CVE-2026-126079`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126079) | `EXPR-RAILS-PACKAGE-UPGRADE` | `ruby` | `4/4` | `sha256:4eabc9a33bf25e84…` |
| `2026-12-05 21:43Z` | [`CVE-2026-126070`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126070) | `EXPR-RAILS-PACKAGE-UPGRADE` | `ruby` | `4/4` | `sha256:68a84e96bbed93ad…` |
| `2026-12-05 21:43Z` | [`CVE-2026-124454`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91124454) | `EXPR-OKULAR-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:db3df1a4a66fa551…` |
| `2026-12-05 21:43Z` | [`CVE-2026-124728`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91124728) | `EXPR-PDNS-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:aeea2e7bcb272955…` |
| `2026-12-05 21:43Z` | [`CVE-2026-124727`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91124727) | `EXPR-PDNS-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:9b9c7cfe8a611c0a…` |
| `2026-12-05 21:43Z` | [`CVE-2026-123764`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91123764) | `EXPR-PDNS-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:2769d47572bb91e0…` |
| `2026-12-05 21:43Z` | [`CVE-2026-123762`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91123762) | `EXPR-PDNS-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:674f6beb198c03dd…` |
| `2026-12-05 21:43Z` | [`CVE-2026-123759`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91123759) | `EXPR-PDNS-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:4b38aeedc1fc384a…` |
| `2026-12-05 21:43Z` | [`CVE-2026-123758`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91123758) | `EXPR-PDNS-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:28f4cf024adc2644…` |
| `2026-12-05 21:43Z` | [`CVE-2026-123757`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91123757) | `EXPR-PDNS-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:dccca4583e602a73…` |
| `2026-12-05 21:41Z` | [`CVE-2026-116799`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91116799) | `EXPR-LIBAPACHE2-MOD-PERL2-PACKAGE-UPGRADE` | `apache` | `4/4` | `sha256:8bca91a9a548b26e…` |
| `2026-12-05 21:41Z` | [`CVE-2026-116772`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91116772) | `EXPR-LIBAPACHE2-MOD-PERL2-PACKAGE-UPGRADE` | `apache` | `4/4` | `sha256:678d532448dcd368…` |
| `2026-12-05 21:41Z` | [`CVE-2026-116043`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91116043) | `EXPR-LIBAPACHE2-MOD-PERL2-PACKAGE-UPGRADE` | `apache` | `4/4` | `sha256:2a60effa170a20c8…` |
| `2026-12-05 21:41Z` | [`CVE-2026-116001`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91116001) | `EXPR-LIBAPACHE2-MOD-PERL2-PACKAGE-UPGRADE` | `apache` | `4/4` | `sha256:e808503e85ceb072…` |
| `2026-12-05 21:41Z` | [`CVE-2026-110249`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91110249) | `EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `dotnet` | `4/4` | `sha256:743d2270852ba1f0…` |
| `2026-12-05 21:41Z` | [`CVE-2026-110169`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91110169) | `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:d7f428ec76dbc926…` |
| `2026-12-05 21:41Z` | [`CVE-2026-110168`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91110168) | `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `nodejs` | `4/4` | `sha256:28d290ac109e7c3b…` |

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
| `2026-12-06` | 0 | **0** | 0 | `·` |
| `2026-12-05` | 76 | **470** | 465 | `███████████` |
| `2026-12-04` | 6 | **38** | 0 | `███████` |
| `2026-12-03` | 111 | **134** | 0 | `█████████` |
| `2026-12-02` | 80 | **57** | 0 | `████████` |
| `2026-12-01` | 65 | **5,685** | 0 | `████████████████` |
| `2026-11-30` | 80 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |
| `2026-11-27` | 16 | **0** | 0 | `·` |
| `2026-11-26` | 62 | **0** | 0 | `·` |
| `2026-11-25` | 180 | **119** | 0 | `█████████` |
| `2026-11-24` | 903 | **901** | 0 | `█████████████` |
| `2026-11-23` | 260 | **174** | 0 | `██████████` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **2,690** | `2026-12-05 04:27Z` |
| `EXPR-KERNEL-MEMORY-BOUNDARY` | `linux-kernel` | **2,428** | `2026-11-18` |
| `NEURAL-EXECVE_PRIVILEGE_LOCKDOWN` | `runtime-policy` | **2,176** | `2026-11-25` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **1,602** | `2026-12-05 21:41Z` |
| `EXPR-PHP-RUNTIME-GUARD` | `php` | **674** | `2026-12-01 17:50Z` |
| `NEURAL-MEMORY_BOUNDARY_GUARD` | `runtime-policy` | **318** | `2026-11-25` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **214** | `2026-12-05 21:18Z` |
| `EXPR-PYTHON-RUNTIME-POLICY` | `python` | **190** | `2026-11-25 01:00Z` |
| `EXPR-WEBKIT2GTK3-PACKAGE-UPGRADE` | `webkit2gtk3` | **180** | `2026-12-01 17:12Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **159** | `2026-12-03 13:22Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **120** | `2026-12-03 01:12Z` |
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
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-143399</code> (<code>EXPR-KERNEL-MODPROBE-BLACKLIST-UDF</code>, verified <code>2026-12-03 12:07Z</code>)</summary>

- **Advisory:** `CVE-2026-143399` — CVE-2026-143399 - udf: validate vat20->lengthHeader and VAT inode size in udf_load_vat() (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000413](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000413) | **SHA-256:** `sha256:a391c3ed66225517f232abb5c…`
- **Sandbox Verdict:** `20 PASSED` · `0 FAILED` · `4 N/A`

```text
[PASSED] vm-ubuntu        | GATE:1:0:0:0:1     |    355ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 355ms
[PASSED] vm-debian        | GATE:1:0:0:0:1     |    348ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 348ms
[PASSED] vm-rocky         | GATE:1:0:0:0:1     |    431ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 431ms
[PASSED] vm-alpine        | GATE:1:0:0:0:1     |    358ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 358ms
[PASSED] vm-suse          | GATE:1:0:0:0:1     |    463ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 463ms
[PASSED] vm-arch          | GATE:1:0:0:0:1     |    460ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 460ms
[N/A   ] vm-freebsd       | N/A                |      0ms | [vm-freebsd] (FreeBSD 15.1-RELEASE-p6 (Sovereign)) N/A — Fix (kernel) is NOT_APPLICABLE on FreeBSD.
[PASSED] vm-ubuntu-2204   | GATE:1:0:0:0:1     |    334ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) 5-step gate GATE:1:0:0:0:1 passed in 334ms
[PASSED] vm-debian-11     | GATE:1:0:0:0:1     |    366ms | [vm-debian-11] (Debian GNU/Linux 11 (Bullseye)) 5-step gate GATE:1:0:0:0:1 passed in 366ms
[PASSED] vm-rocky-8       | GATE:1:0:0:0:1     |    485ms | [vm-rocky-8] (Rocky Linux 8 / RHEL 8 (Green Obsidian)) 5-step gate GATE:1:0:0:0:1 passed in 485ms
```

</details>

---

## 8. Independently Spot-Check Any Entry (Zero Trust Required)

Don't take a committed Markdown file at face value — every number above can be checked directly against live `https://exultia.tech` APIs or reproduced on your own Linux machine in under 60 seconds:

```bash
# 1. Fetch this exact live lab validation dataset directly from exultia.tech
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'

# 2. Inspect any individual Fix Bill of Materials (FBOM-1.0) proof record
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91134790' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
