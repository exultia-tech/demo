<!-- exultia-lab-fingerprint: 6d7cee86ba6eea82415adc4824d4783416f83177ab69eff63d8d47e76324b021 -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-22 23:06Z`  
- **Latest Lab Verification (UTC):** `2026-12-22 18:27Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **38,862** total (`+1,268` last 7d / `+15,040` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (24,442 OS-scoped FBOMs; 14,420 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **21,881** verified across **1,693** distinct live-tested executable command signatures (682 rule families) (`+88` 24h / `+3,528` 7d / `+21,881` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **2,561** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **28 registered sandboxes** (24 always-on Linux + 4 supported Windows Server Hyper-V baselines) (including **9** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 4 supported Windows Server generations (2016, 2019, 2022 & 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #61](https://github.com/exultia-tech/demo/actions/runs/50879073011) (`2026-12-21 19:19Z`) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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
| `2026-12-22 18:27Z` | [`CVE-2026-154903`](https://exultia.tech/cve/cve-2026-154903) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000034)) | 🔴 `CRITICAL` (9.9) | CVE-2026-154903: Red Hat eBPF Manager 0.6.1 (CWE-269: Improper Privilege Mana…<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (75708ms) |
| `2026-12-22 18:25Z` | [`CVE-2026-156983`](https://exultia.tech/cve/cve-2026-156983) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156983)) | 🟡 `MEDIUM` (6.1) | lemonldap-ng (lemonldap-ng) Debian security update<br>`EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (59737ms) |
| `2026-12-22 18:25Z` | [`CVE-2026-156982`](https://exultia.tech/cve/cve-2026-156982) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156982)) | 🟡 `MEDIUM` (6.1) | lemonldap-ng (lemonldap-ng) Debian security update<br>`EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (59737ms) |
| `2026-12-22 16:23Z` | [`CVE-2026-139564`](https://exultia.tech/cve/cve-2026-139564) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001266)) | 🟠 `HIGH` (8.2) | USN-9892-1: Linux kernel (NVIDIA BaseOS) vulnerabilities<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (79187ms) |
| `2026-12-22 15:07Z` | [`CVE-2026-146274`](https://exultia.tech/cve/cve-2026-146274) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001430)) | 🟠 `HIGH` (8.2) | CVE-2026-146274 - ksmbd: fix out-of-bounds read in expired-session LOCK check<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (367ms) |
| `2026-12-22 15:07Z` | [`CVE-2026-150134`](https://exultia.tech/cve/cve-2026-150134) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011873)) | 🟡 `MEDIUM` (6.1) | USN-9890-1: libcaca vulnerabilities<br>`EXPR-CACA-UTILS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **2/2** PASS (26 N/A) | `GATE:0:0:0:0:0` (11484ms) |
| `2026-12-22 15:07Z` | [`CVE-2026-150133`](https://exultia.tech/cve/cve-2026-150133) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011874)) | 🟡 `MEDIUM` (6.1) | USN-9890-1: libcaca vulnerabilities<br>`EXPR-CACA-UTILS-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **2/2** PASS (26 N/A) | `GATE:0:0:0:0:0` (11484ms) |
| `2026-12-22 13:51Z` | [`CVE-2026-154739`](https://exultia.tech/cve/cve-2026-154739) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011818)) | 🟠 `HIGH` (7.8) | ALSA-2026:120656: Important: sqlite security update<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **9/9** PASS (19 N/A) | `GATE:0:0:0:0:0` (8285ms) |
| `2026-12-22 13:51Z` | [`CVE-2026-154741`](https://exultia.tech/cve/cve-2026-154741) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011819)) | 🟠 `HIGH` (7.8) | ALSA-2026:120656: Important: sqlite security update<br>`EXPR-SQLITE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **9/9** PASS (19 N/A) | `GATE:0:0:0:0:0` (8285ms) |
| `2026-12-22 12:37Z` | [`CVE-2019-25788`](https://exultia.tech/cve/cve-2019-25788) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000047)) | 🔴 `CRITICAL` (9.8) | CVE-2019-25788 - wiki-plugin-datalog 0.1.0 before 0.1.6 OS Command Injection…<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅`<br>`Win: 4 N/A` | **21/21** PASS (7 N/A) | `GATE:0:0:0:0:0` (10088ms) |
| `2026-12-22 12:36Z` | [`CVE-2026-157031`](https://exultia.tech/cve/cve-2026-157031) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000112)) | 🔴 `CRITICAL` (9.8) | CVE-2026-157031: joeferner redis-commander (CWE-306: Missing Authentication f…<br>`EXPR-REDIS-COMMAND-LOCKDOWN` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (7498ms) |
| `2026-12-22 12:35Z` | [`CVE-2026-137067`](https://exultia.tech/cve/cve-2026-137067) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011768)) | 🟡 `MEDIUM` (6.1) | ALSA-2026:117416: Moderate: libxml2 security update<br>`EXPR-LIBXML2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (1618ms) |
| `2026-12-22 12:35Z` | [`CVE-2026-137068`](https://exultia.tech/cve/cve-2026-137068) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011769)) | 🟡 `MEDIUM` (6.1) | ALSA-2026:117416: Moderate: libxml2 security update<br>`EXPR-LIBXML2-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (1618ms) |
| `2026-12-22 12:34Z` | [`CVE-2026-151341`](https://exultia.tech/cve/cve-2026-151341) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151341)) | 🟡 `MEDIUM` (6.1) | mediawiki (mediawiki) Debian security update<br>`EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (53891ms) |
| `2026-12-22 12:34Z` | [`CVE-2026-151333`](https://exultia.tech/cve/cve-2026-151333) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91151333)) | 🟡 `MEDIUM` (6.1) | mediawiki (mediawiki) Debian security update<br>`EXPR-MEDIAWIKI-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (53891ms) |
| `2026-12-21 11:11Z` | [`CVE-2026-156405`](https://exultia.tech/cve/cve-2026-156405) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001741)) | 🟠 `HIGH` (8.2) | CVE-2026-156405 - FFmpeg through 9.1 Heap Buffer Overflow via afir Filter Par…<br>`EXPR-FFMPEG-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **3/3** PASS (25 N/A) | `GATE:0:0:0:0:0` (11614ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-22 18:27Z` | [`CVE-2026-154903`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000034) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:0b480bb705d3b906…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156983`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156983) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:2baea3204a22b416…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156982`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156982) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:5472ee07762d67de…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156981`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156981) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:50f20d1a6e9eb982…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156980`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156980) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:2d70789c0be71194…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156979`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156979) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:2bb6d8b105583a72…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156978`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156978) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:3bae8536c38ec82e…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156977`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156977) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:88b9f828a1dcad7b…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156976`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156976) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:0882697d214f10ab…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156975`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156975) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:ad5e8eaff3b5500f…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156974`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156974) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:7c5720e1e8b84421…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156973`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156973) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:644183f2d91329a8…` |
| `2026-12-22 18:25Z` | [`CVE-2026-156971`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156971) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:cfbefcc5166744b8…` |
| `2026-12-22 18:25Z` | [`CVE-2026-135680`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91135680) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:cefd70bd4c3ee2a2…` |
| `2026-12-22 18:25Z` | [`CVE-2026-135672`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91135672) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:2e2444b657524fb4…` |
| `2026-12-22 18:25Z` | [`CVE-2026-129499`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91129499) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:d3c18ac3e759e97e…` |
| `2026-12-22 18:25Z` | [`CVE-2026-129498`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91129498) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:2523c5729ec9c87b…` |
| `2026-12-22 18:25Z` | [`CVE-2026-129497`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91129497) | `EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:6550edcbeb649340…` |
| `2026-12-22 16:23Z` | [`CVE-2026-139564`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001266) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:574c35b9344a5eee…` |
| `2026-12-22 16:23Z` | [`CVE-2026-139746`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001267) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:729692de03a44661…` |
| `2026-12-22 15:07Z` | [`CVE-2026-146274`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001430) | `EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `kernel` | `24/24` | `sha256:14bcaa387eb12545…` |
| `2026-12-22 15:07Z` | [`CVE-2026-150134`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011873) | `EXPR-CACA-UTILS-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:11f38b4313a48b2e…` |
| `2026-12-22 15:07Z` | [`CVE-2026-150133`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011874) | `EXPR-CACA-UTILS-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:d4a2f999f841d9ce…` |
| `2026-12-22 15:07Z` | [`CVE-2026-150132`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94011875) | `EXPR-CACA-UTILS-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:32fcbeb0c6184369…` |
| `2026-12-22 15:07Z` | [`CVE-2026-146275`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001431) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:10f523a4820ec500…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-21 05:22Z` | [`CVE-2026-106069`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000007) | 🔴 `CRITICAL` (9.4) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-21 05:22Z` | [`CVE-2026-105483`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000006) | 🔴 `CRITICAL` (9.4) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-21 05:22Z` | [`CVE-2026-105482`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000005) | 🔴 `CRITICAL` (9.4) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-21 05:22Z` | [`CVE-2026-156301`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001729) | 🟠 `HIGH` (8.2) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-58226`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94009285) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNSUPPORTED-GENERIC` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-150395`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91150395) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125939`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125939) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125940`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125940) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125941`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125941) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-15 17:42Z` | [`CVE-2026-125943`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125943) | 🟠 `HIGH` (7.8) | `ABSTAIN-UNFIXED-AWAITING-VENDOR-FIX` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-22` | 166 | **88** | 38 | `███████` |
| `2026-12-21` | 38 | **17** | 16 | `█████` |
| `2026-12-20` | 16 | **17** | 57 | `█████` |
| `2026-12-19` | 8 | **35** | 11 | `██████` |
| `2026-12-18` | 272 | **74** | 15 | `███████` |
| `2026-12-17` | 42 | **2,754** | 1,386 | `█████████████` |
| `2026-12-16` | 132 | **542** | 713 | `██████████` |
| `2026-12-15` | 594 | **345** | 24 | `██████████` |
| `2026-12-14` | 388 | **78** | 1 | `███████` |
| `2026-12-13` | 89 | **17,931** | 279 | `████████████████` |
| `2026-12-12` | 74 | **0** | 0 | `·` |
| `2026-12-11` | 274 | **0** | 3 | `·` |
| `2026-12-10` | 1,449 | **0** | 1 | `·` |
| `2026-12-09` | 514 | **0** | 17 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,711** | `2026-12-22 18:27Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,263** | `2026-12-20 14:22Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,134** | `2026-12-13 21:10Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **876** | `2026-12-17 23:37Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **307** | `2026-12-17 22:49Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-17 23:28Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **281** | `2026-12-21 11:11Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-17 22:58Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **127** | `2026-12-19 05:22Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **114** | `2026-12-14 00:36Z` |
| `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `gstreamer1-0-plugins-bad` | **95** | `2026-12-17 23:02Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **94** | `2026-12-14 00:34Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **89** | `2026-12-17 23:28Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **81** | `2026-12-17 06:40Z` |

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
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-146274</code> (<code>EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD</code>, verified <code>2026-12-22 15:07Z</code>)</summary>

- **Advisory:** `CVE-2026-146274` — CVE-2026-146274 - ksmbd: fix out-of-bounds read in expired-session LOCK check (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00001430](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001430) | **SHA-256:** `sha256:14bcaa387eb12545d4d4048ad…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-146274`](https://exultia.tech/cve/cve-2026-146274)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |    532ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 532ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    503ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 503ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    488ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 488ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    531ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 531ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    382ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 382ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    367ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 367ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    427ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 427ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    467ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 467ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    516ms | [vm-alpine] (Alpine Linux v3.20) 5-step gate GATE:1:0:0:0:1 passed in 516ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    707ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 707ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    640ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 640ms
```

</details>

<details>
<summary><strong>Windows Server 2016 -> 2025 Deterministic Runtime Mitigation (4/4 Supported Fleet)</strong> — <code>CVE-2024-38063</code> (<code>EXPR-WINDOWS-TCPIP-IPV6-MITIGATION</code>, verified <code>2026-12-13 21:10Z</code>)</summary>

- **Advisory:** `CVE-2024-38063` — Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2024-08-00000001](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001) | **SHA-256:** `sha256:38026af03fbff4fd16b0f507c…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-38063`](https://exultia.tech/cve/cve-2024-38063)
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
[N/A   ] vm-alpine                 | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20) N/A — Fix (windows) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse                   | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (windows) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch                   | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (windows) is NOT_APPLICABLE on arch.
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-156983</code> (<code>EXPR-LEMONLDAP-NG-PACKAGE-UPGRADE</code>, verified <code>2026-12-22 18:25Z</code>)</summary>

- **Advisory:** `CVE-2026-156983` — lemonldap-ng (lemonldap-ng) Debian security update (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91156983](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156983) | **SHA-256:** `sha256:2baea3204a22b41663b22b7ae…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-156983`](https://exultia.tech/cve/cve-2026-156983)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `27 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A                |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on ubuntu.
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |  59737ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: lemonldap-ng 2.16.1+ds-2 -> 2.16.1+ds-deb12u11 | [staged historical baseline lemonldap-ng=2.16.1+ds-2] sh -n OK; package check/upgrade verified in 59737ms (GATE:0...
[N/A   ] vm-ubuntu-2204-pinned     | N/A                |      0ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-almalinux-90-pinned    | N/A                |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine-321-pinned      | N/A                |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on alpine.
[N/A   ] vm-ubuntu                 | N/A                |      0ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (linux) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    385ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A                |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — Fix (linux) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine                 | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20) N/A — Fix (linux) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse                   | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (linux) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch                   | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (linux) is NOT_APPLICABLE on arch.
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-154903</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-22 18:27Z</code>)</summary>

- **Advisory:** `CVE-2026-154903` — CVE-2026-154903: Red Hat eBPF Manager 0.6.1 (CWE-269: Improper Privilege Management) (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000034](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000034) | **SHA-256:** `sha256:0b480bb705d3b90624950a97c…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-154903`](https://exultia.tech/cve/cve-2026-154903)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `27 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  75708ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: linux-image-generic 5.15.0.25.27 -> 5.15.0.217.182, linux-libc-dev 5.15.0-25.25 -> 5.15.0-217.227 | sh -n OK; package check/upgrade verified in 7570...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |    839ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |    793ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |    985ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    731ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    707ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    488ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1002ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   1667ms | [vm-alpine] (Alpine Linux v3.20) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |    999ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |    791ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-106069</code> (<code>ABSTAIN-UNSUPPORTED-GENERIC</code>, verified <code>2026-12-21 05:22Z</code>)</summary>

- **Advisory:** `CVE-2026-106069` — Waiting on a Node.js Upgrade? Build a Stopgap with the Controls You Own (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-10-00000007](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000007) | **SHA-256:** `sha256:e71375632bcac0ec3d8abbe37…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-106069`](https://exultia.tech/cve/cve-2026-106069)
- **Sandbox Verdict:** `0 PASSED` · `24 FAILED` · `4 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (nodejs) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (nodejs) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (nodejs) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (nodejs) is NOT_APPLICABLE on Windows.
[FAILED] vm-hyperv-ubuntu-2204-ga  | ABSTAINED          |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian-12-pinned       | ABSTAINED          |      0ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu-2204-pinned     | ABSTAINED          |      0ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-almalinux-90-pinned    | ABSTAINED          |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine-321-pinned      | ABSTAINED          |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-ubuntu                 | ABSTAINED          |      0ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-debian                 | ABSTAINED          |      0ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-rocky                  | ABSTAINED          |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
[FAILED] vm-alpine                 | ABSTAINED          |      0ms | [vm-alpine] (Alpine Linux v3.20) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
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
