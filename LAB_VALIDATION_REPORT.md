<!-- exultia-lab-fingerprint: fa994e43c25e71b87f4f573aeca82f75e7280bbda3ab5a16061f67aa6c078f16 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-11 13:26Z`  
- **Latest Lab Verification (UTC):** `2026-12-11 13:22Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **35,033** total (`+8,146` last 7d / `+18,526` last 30d) | Newly disclosed CVEs & security advisories are continuously ingested daily. |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **19,214** verified (`+13,928` 24h / `+19,214` 7d / `+19,214` 30d) | Remediations are executed and verified across live multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`). |
| **Fail-Closed Queue / Honest Abstentions** | **4,441** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **30 active sandboxes** (30 registered) (including **11** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 6 genuine Windows Server generations (2008 R2 SP1 through 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ⚠️ **FAILURE** — [Run #42](https://github.com/exultia-tech/demo/actions/runs/48653886656) (`2026-12-10 21:39Z`) (last pass: [#39](https://github.com/exultia-tech/demo/actions/runs/48475493197)) | End-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation on Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

## 2. How to Read the 5-Step Lab Proof Gates

Every remediation tested by Exultia's continuous lab records a 5-stage exit-code gate string `GATE:<pre>:<apply>:<post>:<rollback>:<post_rollback>` per target OS:

| Gate Signature | Meaning in Plain English |
| :--- | :--- |
| `GATE:1:0:0:0:1` | **Reversible Runtime Guard Verified:** Target verified exposed before (`1`) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original state restored (`1`). |
| `GATE:2:0:0:0:2` | **Reversible Guard Verified (Non-Zero Pre-Probe Exit `2`):** Pre-fix probe returned exit code `2` (config/file absent before apply) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original absent state restored (`2`). |
| `GATE:0:0:0:0:0` (`UPGRADED: old -> new`) | **Native Package / Policy Verified:** Shell syntax validated (`sh -n`) and native distro package manager upgrade or compliance check completed cleanly (`0`); pinned vulnerable baselines record exact `BEFORE -> AFTER` package version diffs. |
| `N/A:PKG_ABSENT` | **Safe Non-Destructive Skip (`N/A`):** Target package/service is absent in that minimal OS image; remediation verified syntax-clean (`sh -n`) and recorded `N/A` (never `PASSED`) without installing unrelated software. |
| `GATE:1:2:1:0:1` | **Honest Fail-Closed Abstention:** Remediation exited `2` (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) with zero host mutation; advisory is **not** promoted to `LAB_AND_VENDOR_VERIFIED`. |

> **Baseline History Note (2026-12-09 / 2026-12-10):** All remediation proofs were wiped and rebuilt from scratch on `2026-12-09` under the strict multi-OS gate (eliminating legacy `NOT_APPLICABLE` passes, retired CentOS 7 / FreeBSD slots, and historical synthetic rows); on `2026-12-10`, 6 genuine Windows Server Hyper-V baselines (`2008 R2 SP1` through `2025`) were added to bring the active fleet to 30 sandboxes. Any counts prior to `2026-12-09` in `lab-reports/` reflect the pre-reset corpus.

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.

| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | 4 Vetted Distros | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-11 13:22Z` | [`CVE-2026-105326`](https://exultia.tech/cve/cve-2026-105326) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91105326)) | 🟡 `MEDIUM` (6.1) | cups (cups) Debian security update<br>`EXPR-CUPS-DAEMON-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (28 N/A) | `GATE:1:0:0:0:1` (17023ms) |
| `2026-12-11 13:22Z` | [`CVE-2026-107655`](https://exultia.tech/cve/cve-2026-107655) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107655)) | 🟡 `MEDIUM` (6.1) | cups (cups) Debian security update<br>`EXPR-CUPS-DAEMON-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (28 N/A) | `GATE:1:0:0:0:1` (17023ms) |
| `2026-12-11 13:17Z` | [`CVE-2026-112261`](https://exultia.tech/cve/cve-2026-112261) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00037946)) | 🟠 `HIGH` (7.8) | ALSA-2026:93975: Important: gimp security update<br>`EXPR-GIMP-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (156416ms) |
| `2026-12-11 13:17Z` | [`CVE-2026-112260`](https://exultia.tech/cve/cve-2026-112260) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00037945)) | 🟠 `HIGH` (7.8) | ALSA-2026:93975: Important: gimp security update<br>`EXPR-GIMP-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (156416ms) |
| `2026-12-11 13:14Z` | [`CVE-2025-3030`](https://exultia.tech/cve/cve-2025-3030) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-04-00000020)) | 🟠 `HIGH` (7.8) | ALSA-2025:3556: Important: firefox security update<br>`EXPR-FIREFOX-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (199526ms) |
| `2026-12-11 13:14Z` | [`CVE-2025-3029`](https://exultia.tech/cve/cve-2025-3029) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-04-00000019)) | 🟠 `HIGH` (7.8) | ALSA-2025:3556: Important: firefox security update<br>`EXPR-FIREFOX-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (199526ms) |
| `2026-12-11 12:55Z` | [`CVE-2024-52532`](https://exultia.tech/cve/cve-2024-52532) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000053)) | 🟡 `MEDIUM` (6.1) | RLSA-2024:9559: Important: libsoup security update<br>`EXPR-LIBSOUP-3-0-0-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **3/3** PASS (27 N/A) | `GATE:0:0:0:0:0` (155820ms) |
| `2026-12-11 12:55Z` | [`CVE-2024-52530`](https://exultia.tech/cve/cve-2024-52530) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000052)) | 🟡 `MEDIUM` (6.1) | RLSA-2024:9559: Important: libsoup security update<br>`EXPR-LIBSOUP-3-0-0-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **3/3** PASS (27 N/A) | `GATE:0:0:0:0:0` (155820ms) |
| `2026-12-11 12:53Z` | [`CVE-2024-7409`](https://exultia.tech/cve/cve-2024-7409) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000034)) | 🟡 `MEDIUM` (6.1) | RLSA-2024:9136: Moderate: qemu-kvm security update<br>`EXPR-QEMU-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (39678ms) |
| `2026-12-11 12:53Z` | [`CVE-2024-3446`](https://exultia.tech/cve/cve-2024-3446) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000033)) | 🟡 `MEDIUM` (6.1) | RLSA-2024:9136: Moderate: qemu-kvm security update<br>`EXPR-QEMU-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (39678ms) |
| `2026-12-11 12:52Z` | [`CVE-2025-3523`](https://exultia.tech/cve/cve-2025-3523) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000047)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:7435: Important: thunderbird security update<br>`EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (28 N/A) | `GATE:0:0:0:0:0` (274576ms) |
| `2026-12-11 12:52Z` | [`CVE-2025-3522`](https://exultia.tech/cve/cve-2025-3522) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000046)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:7435: Important: thunderbird security update<br>`EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (28 N/A) | `GATE:0:0:0:0:0` (274576ms) |
| `2026-12-11 12:41Z` | [`CVE-2025-30427`](https://exultia.tech/cve/cve-2025-30427) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000033)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:3713: Important: webkit2gtk3 security update<br>`EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (140340ms) |
| `2026-12-11 12:41Z` | [`CVE-2025-24216`](https://exultia.tech/cve/cve-2025-24216) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-07-00000032)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:3713: Important: webkit2gtk3 security update<br>`EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (140340ms) |
| `2026-12-11 09:43Z` | [`CVE-2025-47907`](https://exultia.tech/cve/cve-2025-47907) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-11-00000174)) | 🟠 `HIGH` (7.8) | ALSA-2025:20909: Important: podman security update<br>`EXPR-CONTAINER-RUNTIME-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (46950ms) |
| `2026-12-11 09:41Z` | [`CVE-2024-6104`](https://exultia.tech/cve/cve-2024-6104) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-09-00000025)) | 🟠 `HIGH` (7.8) | ALSA-2024:6194: Important: podman security update<br>`EXPR-CONTAINER-RUNTIME-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (61535ms) |
| `2026-12-11 09:24Z` | [`CVE-2023-38709`](https://exultia.tech/cve/cve-2023-38709) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-03-00000046)) | 🟡 `MEDIUM` (6.1) | RLSA-2024:9306: Moderate: httpd security update<br>`EXPR-APACHE-HTTPD-HARDENING` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (194043ms) |
| `2026-12-11 09:24Z` | [`CVE-2024-47252`](https://exultia.tech/cve/cve-2024-47252) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93047252)) | 🟠 `HIGH` (7.8) | apache2 Alpine 3.21 security fix<br>`EXPR-APACHE-HTTPD-HARDENING` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (194043ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-11 13:22Z` | [`CVE-2026-105326`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91105326) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:ae47795583b02b3f…` |
| `2026-12-11 13:22Z` | [`CVE-2026-107655`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107655) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:fcc53abab0285747…` |
| `2026-12-11 13:22Z` | [`CVE-2026-107885`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107885) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:41fe4b1195e08552…` |
| `2026-12-11 13:22Z` | [`CVE-2026-107886`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107886) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:73b612107f0cdd7b…` |
| `2026-12-11 13:22Z` | [`CVE-2026-107888`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107888) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:8da8ea587a8a6c44…` |
| `2026-12-11 13:22Z` | [`CVE-2026-107890`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107890) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:87d42387c4703f1e…` |
| `2026-12-11 13:22Z` | [`CVE-2026-41079`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91041079) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:a583b4c62322f46d…` |
| `2026-12-11 13:22Z` | [`CVE-2026-55453`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91055453) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:e38e0867e4d03cc9…` |
| `2026-12-11 13:22Z` | [`CVE-2026-55480`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91055480) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:b6f2b4c2dbf6cd46…` |
| `2026-12-11 13:22Z` | [`CVE-2026-61702`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91061702) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:845c7ea3ded97a50…` |
| `2026-12-11 13:22Z` | [`CVE-2026-87875`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91087875) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:f28f6590c8cde64f…` |
| `2026-12-11 13:22Z` | [`CVE-2024-35235`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93035235) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:277a28f4836246fa…` |
| `2026-12-11 13:22Z` | [`CVE-2024-47175`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93047175) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:bb23e92d536f9fa0…` |
| `2026-12-11 13:21Z` | [`CVE-2025-58364`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-01-93058364) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:e46f5820fe0595a7…` |
| `2026-12-11 13:21Z` | [`CVE-2025-58060`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-01-93058060) | `EXPR-CUPS-DAEMON-ISOLATION` | `cups` | `2/2` | `sha256:4913688b1d935c71…` |
| `2026-12-11 13:17Z` | [`CVE-2026-112261`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00037946) | `EXPR-GIMP-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:0164465d26b9487d…` |
| `2026-12-11 13:17Z` | [`CVE-2026-112260`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00037945) | `EXPR-GIMP-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:d10477c8694416e5…` |
| `2026-12-11 13:17Z` | [`CVE-2026-112258`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00037944) | `EXPR-GIMP-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:fa66180be2297ad3…` |
| `2026-12-11 13:17Z` | [`CVE-2026-112257`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00037943) | `EXPR-GIMP-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:522f0c91659926d1…` |
| `2026-12-11 13:17Z` | [`CVE-2026-106062`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00037942) | `EXPR-GIMP-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:2b5c50a413feee97…` |
| `2026-12-11 13:17Z` | [`CVE-2026-97185`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00002525) | `EXPR-GIMP-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:ed77486f79de4a0d…` |
| `2026-12-11 13:17Z` | [`CVE-2026-136328`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00037924) | `EXPR-GIMP-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6d13b19a4f4bf070…` |
| `2026-12-11 13:14Z` | [`CVE-2025-3030`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-04-00000020) | `EXPR-FIREFOX-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:945a71245e8ff785…` |
| `2026-12-11 13:14Z` | [`CVE-2025-3029`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-04-00000019) | `EXPR-FIREFOX-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:0f83de1bbd2e37ab…` |
| `2026-12-11 13:14Z` | [`CVE-2025-3028`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-04-00000018) | `EXPR-FIREFOX-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:0b16739d4b59c7e3…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 19:25Z` | [`CVE-2015-1635`](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | 🟠 `HIGH` (8.8) | `ABSTAIN-WINDOWS-WUA-MANUAL` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-09 14:32Z` | [`CVE-2026-122732`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006061) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122637`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006029) | 🟡 `MEDIUM` (6.5) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122618`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006016) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122617`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006015) | 🟡 `MEDIUM` (6.3) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122613`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006011) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122599`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94006008) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122562`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005988) | 🟢 `LOW` (3.5) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122553`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005984) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |
| `2026-12-09 14:32Z` | [`CVE-2026-122195`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94005911) | 🟠 `HIGH` (7.2) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Fail-closed abstention — no deterministic remediation rule matched. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-11` | 103 | **13,835** | 423 | `████████████████` |
| `2026-12-10` | 1,089 | **4,192** | 105 | `██████████████` |
| `2026-12-09` | 87 | **1,187** | 3,913 | `████████████` |
| `2026-12-08` | 1,489 | **0** | 0 | `·` |
| `2026-12-07` | 257 | **0** | 0 | `·` |
| `2026-12-06` | 4,739 | **0** | 0 | `·` |
| `2026-12-05` | 48 | **0** | 0 | `·` |
| `2026-12-04` | 334 | **0** | 0 | `·` |
| `2026-12-03` | 534 | **0** | 0 | `·` |
| `2026-12-02` | 407 | **0** | 0 | `·` |
| `2026-12-01` | 438 | **0** | 0 | `·` |
| `2026-11-30` | 308 | **0** | 0 | `·` |
| `2026-11-29` | 6 | **0** | 0 | `·` |
| `2026-11-28` | 3 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,590** | `2026-12-11 03:56Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,206** | `2026-12-11 05:20Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,131** | `2026-12-10 20:15Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **874** | `2026-12-11 09:38Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **309** | `2026-12-11 05:30Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-11 09:32Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **212** | `2026-12-11 09:25Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-11 09:02Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-11 06:27Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **115** | `2026-12-11 11:36Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **115** | `2026-12-09 23:21Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **101** | `2026-12-11 09:38Z` |
| `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `gstreamer1-0-plugins-bad` | **92** | `2026-12-09 21:04Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **85** | `2026-12-11 09:24Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **81** | `2026-12-11 12:41Z` |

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
| `exultia-ws2025` | Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2022` | Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baselin… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2019` | Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baselin… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2016` | Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baselin… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2012r2` | Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Basel… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2008r2` | Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET B… | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-105326</code> (<code>EXPR-CUPS-DAEMON-ISOLATION</code>, verified <code>2026-12-11 13:22Z</code>)</summary>

- **Advisory:** `CVE-2026-105326` — cups (cups) Debian security update (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91105326](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91105326) | **SHA-256:** `sha256:ae47795583b02b3fb2a93ced7…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-105326`](https://exultia.tech/cve/cve-2026-105326)
- **Sandbox Verdict:** `2 PASSED` · `0 FAILED` · `28 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A:PKG_ABSENT     |    657ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |  17023ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libcups2 2.4.2-3 -> 2.4.2-3+deb12u11 | 5-step gate GATE:1:0:0:0:1 passed in 17023ms
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |   6839ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |  69062ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: cups 2.3.3op2-13.el9_0.1 -> 2.3.3op2-42.el9_9, cups-filters 1.28.7-10.el9 -> 1.28.7-27.el9_8 | [staged historical baseline cups=2.3.3op2-13.el9_0.1] 5-step gate GATE:1:0:...
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    186ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    357ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    497ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    562ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1388ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    543ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    622ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-107655</code> (<code>EXPR-CUPS-DAEMON-ISOLATION</code>, verified <code>2026-12-11 13:22Z</code>)</summary>

- **Advisory:** `CVE-2026-107655` — cups (cups) Debian security update (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91107655](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107655) | **SHA-256:** `sha256:fcc53abab02857470444a897d…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-107655`](https://exultia.tech/cve/cve-2026-107655)
- **Sandbox Verdict:** `2 PASSED` · `0 FAILED` · `28 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (cups) is NOT_APPLICABLE on Windows.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A:PKG_ABSENT     |    657ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |  17023ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libcups2 2.4.2-3 -> 2.4.2-3+deb12u11 | 5-step gate GATE:1:0:0:0:1 passed in 17023ms
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |   6839ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |  69062ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: cups 2.3.3op2-13.el9_0.1 -> 2.3.3op2-42.el9_9, cups-filters 1.28.7-10.el9 -> 1.28.7-27.el9_8 | [staged historical baseline cups=2.3.3op2-13.el9_0.1] 5-step gate GATE:1:0:...
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    186ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    357ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    497ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    562ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1388ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    543ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    622ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2015-1635</code> (<code>ABSTAIN-WINDOWS-WUA-MANUAL</code>, verified <code>2026-12-10 19:25Z</code>)</summary>

- **Advisory:** `CVE-2015-1635` — Microsoft HTTP.sys Remote Code Execution Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2022-02-00000015](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | **SHA-256:** `sha256:4b2ef21e4928ae2053e676182…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2015-1635`](https://exultia.tech/cve/cve-2015-1635)
- **Sandbox Verdict:** `0 PASSED` · `6 FAILED` · `24 N/A`

```text
[FAILED] exultia-ws2025            | ABSTAINED          |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2022            | ABSTAINED          |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2019            | ABSTAINED          |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2016            | ABSTAINED          |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2012r2          | ABSTAINED          |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] exultia-ws2008r2          | ABSTAINED          |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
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
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91105326' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
