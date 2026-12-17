<!-- exultia-lab-fingerprint: d4bbadee2382b0b063dfc198e6d1e453ba0e48ef8421a0ac47e1603e8b565c6d -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-17 08:40Z`  
- **Latest Lab Verification (UTC):** `2026-12-17 08:32Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **37,113** total (`+1,971` last 7d / `+17,071` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (24,075 OS-scoped FBOMs; 13,038 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **19,283** verified across **1,023** distinct live-tested executable command signatures (367 rule families) (`+901` 24h / `+19,283` 7d / `+19,283` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **4,792** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **28 registered sandboxes** (24 always-on Linux + 4 supported Windows Server Hyper-V baselines) (including **9** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 4 supported Windows Server generations (2016, 2019, 2022 & 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #57](https://github.com/exultia-tech/demo/actions/runs/49835404448) (`2026-12-16 15:38Z`) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

## 2. How to Read the 5-Step Lab Proof Gates

Every remediation tested by Exultia's continuous lab records a 5-stage exit-code gate string `GATE:<pre>:<apply>:<post>:<rollback>:<post_rollback>` per target OS:

| Gate Signature | Meaning in Plain English |
| :--- | :--- |
| `GATE:1:0:0:0:1` | **Reversible Runtime Guard Verified:** Target verified exposed before (`1`) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original state restored (`1`). |
| `GATE:2:0:0:0:2` | **Reversible Guard Verified (Non-Zero Pre-Probe Exit `2`):** Pre-fix probe returned exit code `2` (config/file absent before apply) → fix applied cleanly (`0`) → verified mitigated (`0`) → rolled back cleanly (`0`) → original absent state restored (`2`). |
| `GATE:0:0:0:0:0` (`UPGRADED: old -> new`) | **Native Package / Policy Verified:** Shell syntax validated (`sh -n`) and native distro package manager upgrade completed cleanly (`0`) with exact `BEFORE -> AFTER` package version diffs recorded on pinned vulnerable baselines. |
| `WUA_SYNTAX_AND_COM_VERIFIED` | **Windows Server MSRC KB Validation:** PowerShell AST syntax parsed cleanly, `Get-HotFix` queried, and `Microsoft.Update.Session` WUA COM search executed on Windows Server (stages KB for maintenance-window install without forcing an unscheduled reboot). |
| `N/A:PKG_ABSENT` | **Safe Non-Destructive Skip (`N/A`):** Target package/service is absent in that minimal OS image; remediation verified syntax-clean (`sh -n`) and recorded `N/A` (never `PASSED`) without installing unrelated software. |
| `GATE:1:2:1:0:1` | **Honest Fail-Closed Abstention:** Remediation exited `2` (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) with zero host mutation; advisory is **not** promoted to `LAB_AND_VENDOR_VERIFIED`. |

> **Signature-Group Attribution (`LIVE_SANDBOX_RULE_FAMILY_SIGNATURE`):** To avoid redundantly burning thousands of sandbox hours running byte-identical commands (e.g., multiple kernel CVEs fixed by the same distro `linux-image-generic` upgrade command), the validation orchestrator deduplicates pending FBOMs by normalized executable command signature, executes each unique signature live across the multi-OS fleet, and attributes the resulting sandbox proof (including `signatureGroupSize` and `representativeTargetId` inside each FBOM's `verificationScope`) to all advisories sharing that exact command payload.

> **Baseline History Note (2026-12-09 / 2026-12-14):** All remediation proofs were wiped and rebuilt from scratch on `2026-12-09` under the strict multi-OS gate (eliminating legacy `NOT_APPLICABLE` passes, retired CentOS 7 / FreeBSD slots, and historical synthetic rows); EOL Windows Server 2008 R2 / 2012 R2 baselines were retired on `2026-12-14`, focusing the continuous fleet on 28 active sandboxes (24 Linux + 4 supported Windows Server generations: 2016, 2019, 2022, and 2025). Any counts prior to `2026-12-09` in `lab-reports/` reflect the pre-reset corpus.

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.  
_Vetted Linux: `Ubu` (Ubuntu 24.04), `Deb` (Debian 12), `Rky` (Rocky 9), `Alp` (Alpine) · Windows Server Lab VMs: `WS25` (2025), `WS22` (2022), `WS19` (2019), `WS16` (2016)._

| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | Vetted Linux & Windows VMs | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-13 21:10Z` | [`CVE-2024-38063`](https://exultia.tech/cve/cve-2024-38063) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution<br>`EXPR-WINDOWS-TCPIP-IPV6-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (16356ms) |
| `2026-12-13 20:43Z` | [`CVE-2026-49160`](https://exultia.tech/cve/cve-2026-49160) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94002627)) | 🟠 `HIGH` (7.5) | Microsoft HTTP.sys Denial of Service Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (5201ms) |
| `2026-12-13 20:34Z` | [`CVE-2017-0144`](https://exultia.tech/cve/cve-2017-0144) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2017-03-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | Microsoft Windows SMBv1 Server Remote Code Execution (EternalBlue / WannaCry)<br>`EXPR-WINDOWS-SMB-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (5218ms) |
| `2026-12-13 20:34Z` | [`CVE-2017-0147`](https://exultia.tech/cve/cve-2017-0147) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-05-00000010)) | 🔴 `CRITICAL` (9.8) **KEV** | Microsoft Windows SMBv1 Information Disclosure Vulnerability<br>`EXPR-WINDOWS-SMB-MITIGATION` | `WS25:✅ WS22:✅ WS19:✅ WS16:✅`<br>`Linux: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:1:0:0:0:1` (5218ms) |
| `2026-12-17 08:32Z` | [`CVE-2025-2784`](https://exultia.tech/cve/cve-2025-2784) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000191)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:8126: Important: libsoup security update<br>`EXPR-LIBSOUP-3-0-0-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (17815ms) |
| `2026-12-17 08:29Z` | [`CVE-2024-39844`](https://exultia.tech/cve/cve-2024-39844) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93039844)) | 🟠 `HIGH` (7.8) | znc Alpine 3.21 security fix<br>`EXPR-ZNC-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (16397ms) |
| `2026-12-17 08:29Z` | [`CVE-2026-42859`](https://exultia.tech/cve/cve-2026-42859) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001751)) | 🟠 `HIGH` (8.2) | USN-9853-1: Neat VNC vulnerabilities<br>`EXPR-LIBNEATVNC0-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (79484ms) |
| `2026-12-17 08:28Z` | [`CVE-2025-12801`](https://exultia.tech/cve/cve-2025-12801) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-03-00000055)) | 🟡 `MEDIUM` (6.1) | RLSA-2026:3940: Moderate: nfs-utils security update<br>`EXPR-NFS-UTILS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (83323ms) |
| `2026-12-17 08:26Z` | [`CVE-2025-40909`](https://exultia.tech/cve/cve-2025-40909) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000228)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:11804: Moderate: perl security update<br>`EXPR-PERL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:✅ Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **12/12** PASS (16 N/A) | `GATE:0:0:0:0:0` (5533ms) |
| `2026-12-17 08:26Z` | [`CVE-2024-5642`](https://exultia.tech/cve/cve-2024-5642) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000043)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:23342: Moderate: python3.9 security update<br>`EXPR-PYTHON-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **6/6** PASS (22 N/A) | `GATE:0:0:0:0:0` (2138ms) |
| `2026-12-17 08:25Z` | [`CVE-2025-9900`](https://exultia.tech/cve/cve-2025-9900) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-05-00000090)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:20956: Important: libtiff security update<br>`EXPR-LIBTIFF6-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **2/2** PASS (26 N/A) | `GATE:0:0:0:0:0` (5894ms) |
| `2026-12-17 08:25Z` | [`CVE-2023-0286`](https://exultia.tech/cve/cve-2023-0286) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000190)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:7937: Important: compat-openssl11 security update<br>`EXPR-COMPAT-OPENSSL11-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (21189ms) |
| `2026-12-17 08:24Z` | [`CVE-2024-0444`](https://exultia.tech/cve/cve-2024-0444) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93000444)) | 🟠 `HIGH` (7.8) | gst-plugins-bad Alpine 3.21 security fix<br>`EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (39472ms) |
| `2026-12-17 08:23Z` | [`CVE-2025-54349`](https://exultia.tech/cve/cve-2025-54349) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-02-00000087)) | 🟡 `MEDIUM` (6.1) | RLSA-2026:1595: Moderate: iperf3 security update<br>`EXPR-IPERF3-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **2/2** PASS (26 N/A) | `GATE:0:0:0:0:0` (15333ms) |
| `2026-12-17 08:23Z` | [`CVE-2024-4140`](https://exultia.tech/cve/cve-2024-4140) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93004140)) | 🟠 `HIGH` (7.8) | perl-email-mime Alpine 3.21 security fix<br>`EXPR-LIBEMAIL-MIME-PERL-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (25434ms) |
| `2026-12-17 08:22Z` | [`CVE-2024-20932`](https://exultia.tech/cve/cve-2024-20932) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93020932)) | 🟠 `HIGH` (7.8) | openjdk17 Alpine 3.21 security fix<br>`EXPR-OPENJDK-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (13410ms) |
| `2026-12-17 08:20Z` | [`CVE-2025-49133`](https://exultia.tech/cve/cve-2025-49133) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000229)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:12100: Moderate: libtpms security update<br>`EXPR-LIBTPMS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (21524ms) |
| `2026-12-17 08:20Z` | [`CVE-2024-11235`](https://exultia.tech/cve/cve-2024-11235) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93011235)) | 🟠 `HIGH` (7.8) | php83 Alpine 3.21 security fix<br>`EXPR-PHP8-4-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (15453ms) |
| `2026-12-17 08:20Z` | [`CVE-2024-10306`](https://exultia.tech/cve/cve-2024-10306) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000216)) | 🟡 `MEDIUM` (6.1) | RLSA-2025:9434: Moderate: mod_proxy_cluster security update<br>`EXPR-MOD-PROXY-CLUSTER-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (52082ms) |
| `2026-12-17 08:18Z` | [`CVE-2025-11234`](https://exultia.tech/cve/cve-2025-11234) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-05-00000061)) | 🟡 `MEDIUM` (6.1) | RLSA-2026:18772: Moderate: qemu-kvm security update<br>`EXPR-QEMU-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (23144ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-17 08:32Z` | [`CVE-2025-2784`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000191) | `EXPR-LIBSOUP-3-0-0-PACKAGE-UPGRADE` | `linux` | `3/3` | `sha256:cdd1891db9605c73…` |
| `2026-12-17 08:29Z` | [`CVE-2024-39844`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93039844) | `EXPR-ZNC-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:9ae150df73588f60…` |
| `2026-12-17 08:29Z` | [`CVE-2026-42859`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001751) | `EXPR-LIBNEATVNC0-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:1aa62883388e396e…` |
| `2026-12-17 08:28Z` | [`CVE-2025-12801`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-03-00000055) | `EXPR-NFS-UTILS-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:9a2edc53a9fa1044…` |
| `2026-12-17 08:26Z` | [`CVE-2025-40909`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000228) | `EXPR-PERL-PACKAGE-UPGRADE` | `linux` | `12/12` | `sha256:5710b3742328c090…` |
| `2026-12-17 08:26Z` | [`CVE-2024-5642`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-12-00000043) | `EXPR-PYTHON-PACKAGE-UPGRADE` | `python` | `6/6` | `sha256:dc3bb3a7d096076b…` |
| `2026-12-17 08:25Z` | [`CVE-2025-9900`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-05-00000090) | `EXPR-LIBTIFF6-PACKAGE-UPGRADE` | `c/c++` | `2/2` | `sha256:7c5d3366d84979be…` |
| `2026-12-17 08:25Z` | [`CVE-2023-0286`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000190) | `EXPR-COMPAT-OPENSSL11-PACKAGE-UPGRADE` | `openssl` | `1/1` | `sha256:6805e5f696069fee…` |
| `2026-12-17 08:24Z` | [`CVE-2024-0444`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93000444) | `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:ca87cad0e811d534…` |
| `2026-12-17 08:23Z` | [`CVE-2025-54349`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-02-00000087) | `EXPR-IPERF3-PACKAGE-UPGRADE` | `c/c++` | `2/2` | `sha256:3bb5a8b2a3387bcc…` |
| `2026-12-17 08:23Z` | [`CVE-2024-4140`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93004140) | `EXPR-LIBEMAIL-MIME-PERL-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:26bdea446e4def97…` |
| `2026-12-17 08:22Z` | [`CVE-2024-20932`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93020932) | `EXPR-OPENJDK-PACKAGE-UPGRADE` | `java` | `4/4` | `sha256:2820bc9a30556a65…` |
| `2026-12-17 08:20Z` | [`CVE-2025-49133`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000229) | `EXPR-LIBTPMS-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:6f7a03fdf9457778…` |
| `2026-12-17 08:20Z` | [`CVE-2024-11235`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93011235) | `EXPR-PHP8-4-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:41a840e07d9f2950…` |
| `2026-12-17 08:20Z` | [`CVE-2024-10306`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000216) | `EXPR-MOD-PROXY-CLUSTER-PACKAGE-UPGRADE` | `apache` | `1/1` | `sha256:6accb7ac7ae6eac0…` |
| `2026-12-17 08:18Z` | [`CVE-2025-11234`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-05-00000061) | `EXPR-QEMU-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:80dea8d98695ccb8…` |
| `2026-12-17 08:18Z` | [`CVE-2023-4752`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000188) | `EXPR-VIM-COMMON-PACKAGE-UPGRADE` | `vim` | `3/3` | `sha256:c2b0f3aee1eb9f45…` |
| `2026-12-17 08:18Z` | [`CVE-2025-8067`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000050) | `EXPR-UDISKS2-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:ecc5527b39199d65…` |
| `2026-12-17 08:17Z` | [`CVE-2025-47273`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000082) | `EXPR-SETUPTOOLS-PACKAGE-UPGRADE` | `python` | `3/3` | `sha256:4fb847a4578720e6…` |
| `2026-12-17 08:14Z` | [`CVE-2025-27144`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000179) | `EXPR-CONTAINER-RUNTIME-ISOLATION` | `docker` | `4/4` | `sha256:6821eed84b766b83…` |
| `2026-12-17 08:13Z` | [`CVE-2024-45310`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93045310) | `EXPR-CONTAINER-RUNTIME-ISOLATION` | `docker` | `4/4` | `sha256:8afbc16413c0c5d9…` |
| `2026-12-17 08:12Z` | [`CVE-2025-4435`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000221) | `EXPR-PYTHON-PACKAGE-UPGRADE` | `python` | `6/6` | `sha256:4f649089f2113e1b…` |
| `2026-12-17 08:10Z` | [`CVE-2024-21892`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93021892) | `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | `1/1` | `sha256:474940ea6716a258…` |
| `2026-12-17 08:10Z` | [`CVE-2024-3044`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93003044) | `EXPR-LIBREOFFICE-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:8ecd056863312a1b…` |
| `2026-12-17 08:08Z` | [`CVE-2024-47606`](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93047606) | `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `linux` | `4/4` | `sha256:54e502e5c4b51e56…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-15 17:42Z` | [`CVE-2026-58226`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009285) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-150395`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91150395) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125939`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125939) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125940`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125940) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125941`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125941) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125943`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125943) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125945`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125945) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125946`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125946) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125947`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125947) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125944`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009170) | 🟠 `HIGH` (8.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-17` | 87 | **377** | 143 | `██████████` |
| `2026-12-16` | 112 | **543** | 723 | `██████████` |
| `2026-12-15` | 254 | **345** | 24 | `██████████` |
| `2026-12-14` | 44 | **78** | 1 | `███████` |
| `2026-12-13` | 22 | **17,939** | 3,881 | `████████████████` |
| `2026-12-12` | 4 | **0** | 0 | `·` |
| `2026-12-11` | 68 | **1** | 2 | `█` |
| `2026-12-10` | 1,380 | **0** | 1 | `·` |
| `2026-12-09` | 514 | **0** | 17 | `·` |
| `2026-12-08` | 1,928 | **0** | 0 | `·` |
| `2026-12-07` | 478 | **0** | 0 | `·` |
| `2026-12-06` | 4,848 | **0** | 0 | `·` |
| `2026-12-05` | 214 | **0** | 0 | `·` |
| `2026-12-04` | 331 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,649** | `2026-12-16 18:41Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,254** | `2026-12-14 00:34Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,134** | `2026-12-13 21:10Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **868** | `2026-12-17 08:02Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **280** | `2026-12-16 12:26Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **255** | `2026-12-17 07:35Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **238** | `2026-12-16 13:54Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **114** | `2026-12-14 00:36Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **94** | `2026-12-14 00:34Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **81** | `2026-12-17 06:40Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **75** | `2026-12-17 08:22Z` |
| `EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `thunderbird` | **64** | `2026-12-17 07:21Z` |
| `EXPR-FIREFOX-PACKAGE-UPGRADE` | `firefox` | **64** | `2026-12-17 07:47Z` |
| `EXPR-ROUNDCUBE-PACKAGE-UPGRADE` | `roundcube` | **61** | `2026-12-13 21:28Z` |

---

## 6. Multi-OS Validation Lab Matrix

Pending Vantage FBOMs are tested across isolated Linux distribution sandboxes, pinned unpatched point-release baselines (ephemeral `--rm` containers for package upgrades), a full-kernel Ubuntu 22.04.0 GA VM, and 4 supported Microsoft Windows Server Hyper-V VMs (2016, 2019, 2022, and 2025 — IIS + ASP.NET + WUA COM) with deterministic snapshot reversion (plus the 4 vetted Linux distributions verified independently via GitHub Actions 9-Gate CI):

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
| `vm-alpine` | Alpine Linux v3.20 | `apk` | Vetted Linux (Continuous Lab + 9-Gate CI) |
| `vm-alpine-319` | Alpine Linux v3.19 | `apk` | Extended Linux Matrix (Continuous Lab) |
| `vm-alpine-318` | Alpine Linux v3.18 | `apk` | Extended Linux Matrix (Continuous Lab) |
| `vm-alpine-317` | Alpine Linux v3.17 | `apk` | Extended Linux Matrix (Continuous Lab) |
| `vm-debian-12-pinned` | Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `vm-ubuntu-2204-pinned` | Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `vm-almalinux-90-pinned` | AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline) | `dnf` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `vm-alpine-321-pinned` | Alpine Linux 3.21.0 (Pinned Vulnerable Baseline) | `apk` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `vm-hyperv-ubuntu-2204-ga` | Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `exultia-ws2025` | Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2022` | Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2019` | Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2016` | Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2024-24788</code> (<code>EXPR-GIT-PROTOCOL-LOCKDOWN</code>, verified <code>2026-12-17 08:05Z</code>)</summary>

- **Advisory:** `CVE-2024-24788` — forgejo Alpine 3.21 security fix (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2024-01-93024788](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-01-93024788) | **SHA-256:** `sha256:682df910c7c303ba4fc7a17e6…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-24788`](https://exultia.tech/cve/cve-2024-24788)
- **Sandbox Verdict:** `23 PASSED` · `0 FAILED` · `5 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (git) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (git) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (git) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (git) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |   4843ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 4843ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |  16463ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: git 1:2.39.2-1.1 -> 1:2.39.5-0+deb12u3, git-man 1:2.39.2-1.1 -> 1:2.39.5-0+deb12u3 | 5-step gate GATE:1:0:0:0:1 passed in 16463ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |  15341ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: git 1:2.34.1-1ubuntu1 -> 1:2.34.1-1ubuntu1.20, git-man 1:2.34.1-1ubuntu1 -> 1:2.34.1-1ubuntu1.20 | 5-step gate GATE:1:0:0:0:1 passed in 15341ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |  22802ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: git 2.31.1-2.el9.2 -> 2.52.1-1.el9_9, git-core 2.31.1-2.el9.2 -> 2.52.1-1.el9_9 | 5-step gate GATE:1:0:0:0:1 passed in 22802ms
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    391ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |  14295ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 14295ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |   6953ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 6953ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |   2111ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 2111ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |   8289ms | [vm-alpine] (Alpine Linux v3.20) 5-step gate GATE:1:0:0:0:1 passed in 8289ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |  17160ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 17160ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |   5012ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 5012ms
```

</details>

<details>
<summary><strong>Windows Server 2016 -> 2025 Deterministic Runtime Mitigation (4/4 Supported Fleet)</strong> — <code>CVE-2024-38063</code> (<code>EXPR-WINDOWS-TCPIP-IPV6-MITIGATION</code>, verified <code>2026-12-13 21:10Z</code>)</summary>

- **Advisory:** `CVE-2024-38063` — Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2024-08-00000001](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001) | **SHA-256:** `sha256:f073874581f297021fd6382fa…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-38063`](https://exultia.tech/cve/cve-2024-38063)
- **Sandbox Verdict:** `4 PASSED` · `0 FAILED` · `24 N/A`

```text
[PASSED] exultia-ws2025            | GATE:1:0:0:0:1     |  16356ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 16356ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2022            | GATE:1:0:0:0:1     |  12426ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 12426ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2019            | GATE:1:0:0:0:1     |   9893ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 9893ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2016            | GATE:1:0:0:0:1     |  10674ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 10674ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2025-2784</code> (<code>EXPR-LIBSOUP-3-0-0-PACKAGE-UPGRADE</code>, verified <code>2026-12-17 08:32Z</code>)</summary>

- **Advisory:** `CVE-2025-2784` — RLSA-2025:8126: Important: libsoup security update (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2025-10-00000191](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000191) | **SHA-256:** `sha256:cdd1891db9605c73867392df1…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2025-2784`](https://exultia.tech/cve/cve-2025-2784)
- **Sandbox Verdict:** `3 PASSED` · `0 FAILED` · `25 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A:PKG_ABSENT     |   1265ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |  17815ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libsoup-3.0-0 3.2.2-2 -> 3.2.3-0+deb12u2 | [staged historical baseline libsoup-3.0-0=3.2.2-2] sh -n OK; package check/upgrade verified in 17815ms (GATE:0:0:0:0:0)...
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     | 168447ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: libsoup-3.0-0 3.0.5-1 -> 3.0.7-0ubuntu1 | [staged historical baseline libsoup-3.0-0=3.0.5-1] sh -n OK; package check/upgrade verified in 168447ms (GATE:0:0:0:0:0);...
[PASSED] vm-almalinux-90-pinned    | GATE:0:0:0:0:0     |  24822ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: libsoup 2.72.0-8.el9 -> 2.72.0-17.el9_9.6 | [staged historical baseline libsoup=2.72.0-8.el9] sh -n OK; package check/upgrade verified in 24822ms (GATE:0:0:0:0:0); AlmaLi...
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    727ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    425ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |   1057ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |    831ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1879ms | [vm-alpine] (Alpine Linux v3.20) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    944ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    981ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-58226</code> (<code>ABSTAIN-UNSUPPORTED-GENERIC</code>, verified <code>2026-12-15 17:42Z</code>)</summary>

- **Advisory:** `CVE-2026-58226` — hpax: Unbounded HPACK integer decoding can cause CPU denial of service (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94009285](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009285) | **SHA-256:** `sha256:0239cf1fd4e46aa4ac44795a1…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-58226`](https://exultia.tech/cve/cve-2026-58226)
- **Sandbox Verdict:** `0 PASSED` · `24 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[FAILED] vm-hyperv-ubuntu-2204-ga  | ABSTAINED          |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian-12-pinned       | ABSTAINED          |      0ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu-2204-pinned     | ABSTAINED          |      0ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-almalinux-90-pinned    | ABSTAINED          |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine-321-pinned      | ABSTAINED          |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu                 | ABSTAINED          |      0ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian                 | ABSTAINED          |      0ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-rocky                  | ABSTAINED          |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine                 | ABSTAINED          |      0ms | [vm-alpine] (Alpine Linux v3.21) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-suse                   | ABSTAINED          |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-arch                   | ABSTAINED          |      0ms | [vm-arch] (Arch Linux Rolling) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
```

</details>

---

## 8. Independently Spot-Check Any Entry (Zero Trust Required)

Don't take a committed Markdown file at face value — every number above can be checked directly against live `https://exultia.tech` APIs or reproduced on your own Linux machine in under 60 seconds:

```bash
# 1. Fetch this exact live lab validation dataset directly from exultia.tech
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'

# 2. Inspect any individual Fix Bill of Materials (FBOM-1.0) proof record
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
