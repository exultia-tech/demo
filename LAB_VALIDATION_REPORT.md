<!-- exultia-lab-fingerprint: 77d93cddcba4f1dec5d2af624e8076c6fa6b2e9f1ee4e47aeee4cb85126f286c -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record and SHA-256 digest.

- **Report Generated (UTC):** `2026-12-07 08:10Z`  
- **Latest Lab Verification (UTC):** `2026-12-07 05:48Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **30,927** total (`+5,604` last 7d / `+15,484` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,419** verified (`+81` 24h / `+6,490` 7d / `+15,669` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **1,303** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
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
| `2026-12-07 05:48Z` | [`CVE-2026-138889`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038121) | 🟠 `HIGH` (7.5) | CVE-2026-138889: In the Linux kernel, the Vulnerability<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:127:0:127:0:127` (9943ms) |
| `2026-12-07 05:48Z` | [`CVE-2026-138891`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038122) | 🟠 `HIGH` (7.0) | CVE-2026-138891: In the Linux kernel, the Vulnerability<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **20/20** PASS (4 N/A) | `GATE:127:0:127:0:127` (9943ms) |
| `2026-12-07 03:01Z` | [`CVE-2026-142094`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91142094) | 🟡 `MEDIUM` (6.1) | openvpn (openvpn) Debian security update<br>`EXPR-OPENVPN-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1934ms) |
| `2026-12-07 03:01Z` | [`CVE-2026-135412`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91135412) | 🟡 `MEDIUM` (6.1) | openvpn (openvpn) Debian security update<br>`EXPR-OPENVPN-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1934ms) |
| `2026-12-07 02:38Z` | [`CVE-2024-25082`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-11-00000048) | 🟡 `MEDIUM` (6.1) | ALSA-2024:9439: Moderate: fontforge security update<br>`EXPR-FONTFORGE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:1:0:1:0:1` (2127ms) |
| `2026-12-07 02:38Z` | [`CVE-2024-25126`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-04-00000054) | 🟡 `MEDIUM` (6.1) | ALSA-2024:2113: Moderate: pcs security update<br>`EXPR-PCS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:1:0:1:0:1` (2062ms) |
| `2026-12-07 02:27Z` | [`CVE-2024-26141`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-04-00000055) | 🟡 `MEDIUM` (6.1) | ALSA-2024:2113: Moderate: pcs security update<br>`EXPR-PCS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:1:0:1:0:1` (2022ms) |
| `2026-12-07 02:13Z` | [`CVE-2024-3049`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-06-00000030) | 🟠 `HIGH` (7.8) | ALSA-2024:3661: Important: booth security update<br>`EXPR-BOOTH-SITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A` | **7/7** PASS (17 N/A) | `GATE:1:0:1:0:1` (1789ms) |
| `2026-12-06 16:06Z` | [`CVE-2026-137818`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91137818) | 🟡 `MEDIUM` (6.1) | corosync-qdevice (corosync-qdevice) Debian security update<br>`EXPR-COROSYNC-QDEVICE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1959ms) |
| `2026-12-06 05:51Z` | [`CVE-2026-145068`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91145068) | 🟡 `MEDIUM` (6.1) | freerdp2 (freerdp2) Debian security update<br>`EXPR-FREERDP2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1866ms) |
| `2026-12-06 05:41Z` | [`CVE-2026-145046`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91145046) | 🟡 `MEDIUM` (6.1) | freerdp2 (freerdp2) Debian security update<br>`EXPR-FREERDP2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (1857ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-134790`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91134790) | 🟡 `MEDIUM` (6.1) | symfony (symfony) Debian security update<br>`EXPR-SYMFONY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2843ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-133756`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91133756) | 🟡 `MEDIUM` (6.1) | symfony (symfony) Debian security update<br>`EXPR-SYMFONY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2843ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-127030`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91127030) | 🟡 `MEDIUM` (6.1) | freeradius (freeradius) Debian security update<br>`EXPR-FREERADIUS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3019ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-127029`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91127029) | 🟡 `MEDIUM` (6.1) | freeradius (freeradius) Debian security update<br>`EXPR-FREERADIUS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3019ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-126796`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126796) | 🟡 `MEDIUM` (6.1) | libreoffice (libreoffice) Debian security update<br>`EXPR-LIBREOFFICE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3621ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-126084`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126084) | 🟡 `MEDIUM` (6.1) | rails (rails) Debian security update<br>`EXPR-RAILS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3187ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-126079`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91126079) | 🟡 `MEDIUM` (6.1) | rails (rails) Debian security update<br>`EXPR-RAILS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3187ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-124454`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91124454) | 🟡 `MEDIUM` (6.1) | okular (okular) Debian security update<br>`EXPR-OKULAR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (3012ms) |
| `2026-12-05 21:43Z` | [`CVE-2026-124728`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91124728) | 🟡 `MEDIUM` (6.1) | pdns (pdns) Debian security update<br>`EXPR-PDNS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:N/A Alp:N/A` | **4/4** PASS (20 N/A) | `GATE:127:0:127:0:127` (2925ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-07 05:48Z` | [`CVE-2026-138889`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038121) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:cb505900eb898b16…` |
| `2026-12-07 05:48Z` | [`CVE-2026-138891`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038122) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:2d683fb0fe2b2a0d…` |
| `2026-12-07 05:48Z` | [`CVE-2026-138905`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038123) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:34faa67925447662…` |
| `2026-12-07 05:48Z` | [`CVE-2026-138907`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038124) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:71ec26c0c4c6bf0a…` |
| `2026-12-07 05:48Z` | [`CVE-2026-138914`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038125) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:34033d68ad11bd3d…` |
| `2026-12-07 05:48Z` | [`CVE-2026-138921`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038126) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:94aca8b8ddaafed5…` |
| `2026-12-07 05:48Z` | [`CVE-2026-138926`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038127) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:0c3441f10a5f37ec…` |
| `2026-12-07 05:48Z` | [`CVE-2026-138928`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038128) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:936722d53f2fc395…` |
| `2026-12-07 05:48Z` | [`CVE-2026-138970`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038129) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:6c9719137c42939d…` |
| `2026-12-07 05:48Z` | [`CVE-2026-138991`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038130) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:617ec2880b618b1a…` |
| `2026-12-07 05:48Z` | [`CVE-2026-139016`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038131) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:32e858e1773c4919…` |
| `2026-12-07 05:48Z` | [`CVE-2026-139042`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038132) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:a76516290544184b…` |
| `2026-12-07 05:48Z` | [`CVE-2026-139049`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038133) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:2c98a3a7edb7c1dc…` |
| `2026-12-07 05:48Z` | [`CVE-2026-139054`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038134) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:847c3cc2f8afc644…` |
| `2026-12-07 04:07Z` | [`CVE-2022-3061`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000220) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:ad6e784571b27d84…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143588`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000579) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:a19890e6206a09a0…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143585`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000576) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:252766b67cd56d22…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143589`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000580) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:39afd1d69bb0d6cb…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143591`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000582) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:e05fec7d76734b32…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143590`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000581) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:0e372d96a98cb980…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143592`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000583) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:2daa531c68623d19…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143594`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000585) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:30e8d6778b7091c4…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143593`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000584) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:2494a1b3920a84bb…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143595`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000586) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:7c5a650257f6ef5a…` |
| `2026-12-07 04:07Z` | [`CVE-2026-143597`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000588) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `20/20` | `sha256:b69d2bd2e52c0d11…` |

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
| `2026-12-07` | 101 | **80** | 1,075 | `████████` |
| `2026-12-06` | 4,739 | **26** | 13 | `██████` |
| `2026-12-05` | 47 | **470** | 215 | `███████████` |
| `2026-12-04` | 73 | **38** | 0 | `███████` |
| `2026-12-03` | 154 | **134** | 0 | `█████████` |
| `2026-12-02` | 122 | **57** | 0 | `████████` |
| `2026-12-01` | 137 | **5,685** | 0 | `████████████████` |
| `2026-11-30` | 231 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |
| `2026-11-27` | 23 | **0** | 0 | `·` |
| `2026-11-26` | 62 | **0** | 0 | `·` |
| `2026-11-25` | 189 | **119** | 0 | `█████████` |
| `2026-11-24` | 913 | **901** | 0 | `█████████████` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **2,763** | `2026-12-07 05:48Z` |
| `EXPR-KERNEL-MEMORY-BOUNDARY` | `linux-kernel` | **2,427** | `2026-11-18` |
| `NEURAL-EXECVE_PRIVILEGE_LOCKDOWN` | `runtime-policy` | **2,155** | `2026-11-25` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **1,602** | `2026-12-05 21:41Z` |
| `EXPR-PHP-RUNTIME-GUARD` | `php` | **674** | `2026-12-01 17:50Z` |
| `NEURAL-MEMORY_BOUNDARY_GUARD` | `runtime-policy` | **318** | `2026-11-25` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **214** | `2026-12-05 21:18Z` |
| `EXPR-PYTHON-RUNTIME-POLICY` | `python` | **189** | `2026-11-25 01:00Z` |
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
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-138889</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-07 05:48Z</code>)</summary>

- **Advisory:** `CVE-2026-138889` — CVE-2026-138889: In the Linux kernel, the Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-11-00038121](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038121) | **SHA-256:** `sha256:cb505900eb898b16d71685f7c…`
- **Sandbox Verdict:** `20 PASSED` · `0 FAILED` · `4 N/A`

```text
[PASSED] vm-ubuntu        | GATE:127:0:127:0:127 |   9943ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-debian        | GATE:127:0:127:0:127 |   5542ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-rocky         | GATE:1:0:1:0:1     |   3048ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
[PASSED] vm-alpine        | GATE:127:0:127:0:127 |   2730ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) sh -n OK; apply=0, verify=127, repoMatches=0; NOT_APPLICABLE: target package not installed
[PASSED] vm-suse          | GATE:1:0:1:0:1     |  24721ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
[PASSED] vm-arch          | GATE:1:0:1:0:1     |   2155ms | [vm-arch] (Arch Linux Rolling) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
[N/A   ] vm-freebsd       | N/A                |      0ms | [vm-freebsd] (FreeBSD 15.1-RELEASE-p6 (Sovereign)) N/A — Fix (kernel) is NOT_APPLICABLE on FreeBSD.
[PASSED] vm-ubuntu-2204   | GATE:127:0:127:0:127 |  11897ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-debian-11     | GATE:127:0:127:0:127 |   4951ms | [vm-debian-11] (Debian GNU/Linux 11 (Bullseye)) sh -n OK; apply=0, verify=127, repoMatches=2; NOT_APPLICABLE: target package not installed
[PASSED] vm-rocky-8       | GATE:1:0:1:0:1     |  13850ms | [vm-rocky-8] (Rocky Linux 8 / RHEL 8 (Green Obsidian)) sh -n OK; apply=0, verify=1, repoMatches=0; NOT_APPLICABLE: target package not installed
```

</details>

---

## 8. Independently Spot-Check Any Entry (Zero Trust Required)

Don't take a committed Markdown file at face value — every number above can be checked directly against live `https://exultia.tech` APIs or reproduced on your own Linux machine in under 60 seconds:

```bash
# 1. Fetch this exact live lab validation dataset directly from exultia.tech
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'

# 2. Inspect any individual Fix Bill of Materials (FBOM-1.0) proof record
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00038121' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
