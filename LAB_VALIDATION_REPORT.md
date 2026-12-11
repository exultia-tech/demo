<!-- exultia-lab-fingerprint: c954cfbc801fe8a7e7817ac7f4b4ad1fe260cd44c288d76b9128579d4b8e6f7b -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-11 16:40Z`  
- **Latest Lab Verification (UTC):** `2026-12-11 16:23Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **34,951** total (`+8,134` last 7d / `+18,451` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (23,562 OS-scoped FBOMs; 11,389 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,930** verified across **158** distinct live-tested rule families (`+13,965` 24h / `+18,930` 7d / `+18,930` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **4,632** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **30 registered sandboxes** (24 always-on Linux + 6 ephemeral Windows Server Hyper-V baselines) (including **11** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 6 genuine Windows Server generations (2008 R2 SP1 through 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #43](https://github.com/exultia-tech/demo/actions/runs/48798878274) (`2026-12-11 14:06Z`) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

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

> **Baseline History Note (2026-12-09 / 2026-12-10):** All remediation proofs were wiped and rebuilt from scratch on `2026-12-09` under the strict multi-OS gate (eliminating legacy `NOT_APPLICABLE` passes, retired CentOS 7 / FreeBSD slots, and historical synthetic rows); on `2026-12-10`, 6 genuine Windows Server Hyper-V baselines (`2008 R2 SP1` through `2025`) were added to bring the active fleet to 30 sandboxes. Any counts prior to `2026-12-09` in `lab-reports/` reflect the pre-reset corpus.

---

## 3. Recently Disclosed Issues Tested & Implemented

Below is a diverse live sample of the most recently validated advisories across runtime guards, crypto policies, kernel fixes, OS packages, and application dependencies. Click any CVE ID to inspect its formatted advisory + interactive **FBOM-1.0 Proof Matrix**, or click `FBOM` for the raw JSON.

| Verified (UTC) | CVE / Advisory (Proof & FBOM) | Severity | Issue & Implemented Rule | 4 Vetted Distros | Full Fleet | Gate Proof |
| :--- | :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 19:51Z` | [`CVE-2024-38063`](https://exultia.tech/cve/cve-2024-38063) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001)) | 🔴 `CRITICAL` (9.8) **KEV** | Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution<br>`EXPR-WINDOWS-TCPIP-IPV6-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (13828ms) |
| `2026-12-10 19:51Z` | [`CVE-2026-145290`](https://exultia.tech/cve/cve-2026-145290) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007122)) | 🟡 `MEDIUM` (4.7) | Windows SMB Information Disclosure Vulnerability<br>`EXPR-WINDOWS-SMB-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (8822ms) |
| `2026-12-10 19:37Z` | [`CVE-2026-49160`](https://exultia.tech/cve/cve-2026-49160) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94002627)) | 🟠 `HIGH` (7.5) | Microsoft HTTP.sys Denial of Service Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (7031ms) |
| `2026-12-10 19:37Z` | [`CVE-2026-145705`](https://exultia.tech/cve/cve-2026-145705) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007177)) | 🟠 `HIGH` (7.5) | Microsoft HTTP.sys Information Disclosure Vulnerability<br>`EXPR-WINDOWS-HTTPSYS-IIS2BLEED-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (7031ms) |
| `2026-12-11 16:23Z` | [`CVE-2026-11850`](https://exultia.tech/cve/cve-2026-11850) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-07-00000062)) | 🟡 `MEDIUM` (6.1) | USN-8585-1: Kerberos vulnerabilities<br>`EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:N/A Alp:N/A` | **11/11** PASS (19 N/A) | `GATE:0:0:0:0:0` (13006ms) |
| `2026-12-11 16:23Z` | [`CVE-2026-112316`](https://exultia.tech/cve/cve-2026-112316) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035264)) | 🟡 `MEDIUM` (6.1) | USN-9202-1: Kerberos vulnerabilities<br>`EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:N/A Alp:N/A` | **11/11** PASS (19 N/A) | `GATE:0:0:0:0:0` (13006ms) |
| `2026-12-11 16:21Z` | [`CVE-2025-1376`](https://exultia.tech/cve/cve-2025-1376) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035267)) | 🟡 `MEDIUM` (6.1) | USN-9200-1: elfutils vulnerabilities<br>`EXPR-DEBUGINFOD-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:0:0:0:0:0` (8076ms) |
| `2026-12-11 16:21Z` | [`CVE-2025-1352`](https://exultia.tech/cve/cve-2025-1352) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035266)) | 🟡 `MEDIUM` (6.1) | USN-9200-1: elfutils vulnerabilities<br>`EXPR-DEBUGINFOD-PACKAGE-UPGRADE` | `Ubu:✅ Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:0:0:0:0:0` (8076ms) |
| `2026-12-11 16:18Z` | [`UVI-2026-12-94000105`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000105) | 🟡 `MEDIUM` (6.1) | rsyslog: imfile: local users can crash rsyslogd through followed<br>`EXPR-RSYSLOG-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (480ms) |
| `2026-12-11 16:01Z` | [`CVE-2026-143443`](https://exultia.tech/cve/cve-2026-143443) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008403)) | 🟠 `HIGH` (8.4) | CVE-2026-143443: In the Linux kernel, the Vulnerability<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (309112ms) |
| `2026-12-11 16:01Z` | [`CVE-2026-143448`](https://exultia.tech/cve/cve-2026-143448) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008404)) | 🟠 `HIGH` (7.8) | CVE-2026-143448: In the Linux kernel, the Vulnerability<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **1/1** PASS (29 N/A) | `GATE:0:0:0:0:0` (309112ms) |
| `2026-12-11 13:46Z` | [`CVE-2026-141380`](https://exultia.tech/cve/cve-2026-141380) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91141380)) | 🟠 `HIGH` (7.8) | telnetd-ssl (netkit-telnet-ssl) unfixed zero-day / open Debian vulnerability<br>`EXPR-TELNETD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (483ms) |
| `2026-12-11 13:45Z` | [`CVE-2026-146724`](https://exultia.tech/cve/cve-2026-146724) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91146724)) | 🟠 `HIGH` (7.8) | rsyslog (rsyslog) unfixed zero-day / open Debian vulnerability<br>`EXPR-RSYSLOG-ZERO-DAY-HARDENING` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (488ms) |
| `2026-12-11 13:41Z` | [`CVE-2026-149063`](https://exultia.tech/cve/cve-2026-149063) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91149063)) | 🟠 `HIGH` (7.8) | proftpd-core (proftpd-dfsg) unfixed zero-day / open Debian vulnerability<br>`EXPR-FTPD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅` | **24/24** PASS (6 N/A) | `GATE:1:0:0:0:1` (742ms) |
| `2026-12-11 13:22Z` | [`CVE-2026-105326`](https://exultia.tech/cve/cve-2026-105326) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91105326)) | 🟡 `MEDIUM` (6.1) | cups (cups) Debian security update<br>`EXPR-CUPS-DAEMON-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (28 N/A) | `GATE:1:0:0:0:1` (17023ms) |
| `2026-12-11 13:22Z` | [`CVE-2026-107655`](https://exultia.tech/cve/cve-2026-107655) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91107655)) | 🟡 `MEDIUM` (6.1) | cups (cups) Debian security update<br>`EXPR-CUPS-DAEMON-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **2/2** PASS (28 N/A) | `GATE:1:0:0:0:1` (17023ms) |
| `2026-12-11 09:43Z` | [`CVE-2025-47907`](https://exultia.tech/cve/cve-2025-47907) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-11-00000174)) | 🟠 `HIGH` (7.8) | ALSA-2025:20909: Important: podman security update<br>`EXPR-CONTAINER-RUNTIME-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (46950ms) |
| `2026-12-11 09:41Z` | [`CVE-2024-6104`](https://exultia.tech/cve/cve-2024-6104) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-09-00000025)) | 🟠 `HIGH` (7.8) | ALSA-2024:6194: Important: podman security update<br>`EXPR-CONTAINER-RUNTIME-ISOLATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **4/4** PASS (26 N/A) | `GATE:0:0:0:0:0` (61535ms) |
| `2026-12-10 19:51Z` | [`CVE-2026-142725`](https://exultia.tech/cve/cve-2026-142725) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007033)) | 🟡 `MEDIUM` (6.5) | Windows SMB Server Information Disclosure Vulnerability<br>`EXPR-WINDOWS-SMB-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (8822ms) |
| `2026-12-10 19:36Z` | [`CVE-2026-142748`](https://exultia.tech/cve/cve-2026-142748) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94007050)) | 🔴 `CRITICAL` (9.8) | Microsoft .NET Framework Remote Code Execution Vulnerability<br>`EXPR-WINDOWS-IIS-NEMESIIS-MITIGATION` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A` | **6/6** PASS (24 N/A) | `GATE:1:0:0:0:1` (31304ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-11 16:23Z` | [`CVE-2026-11850`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-07-00000062) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:abba90a588269849…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112316`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035264) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:1cb3ee5457cd416f…` |
| `2026-12-11 16:23Z` | [`CVE-2026-107884`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035263) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:ede85e0443e382dd…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112323`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035262) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:9bda3ad58ba685c1…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112317`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035260) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:d3ceb2872ed03c55…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112320`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035259) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:fb478443b0ffff3a…` |
| `2026-12-11 16:23Z` | [`CVE-2026-71199`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035258) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:d730ae7b0d1db894…` |
| `2026-12-11 16:23Z` | [`CVE-2026-71200`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035257) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:e3d6fdca13a48205…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112319`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035255) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:9bcf5a72882b7460…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112314`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035254) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:aa51f8104717234a…` |
| `2026-12-11 16:23Z` | [`CVE-2026-107364`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035253) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:01c0d128e61b73f0…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112318`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035252) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:c42d2ad19460057f…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112321`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035251) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:af0da2b63c7718b4…` |
| `2026-12-11 16:23Z` | [`CVE-2026-118380`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035250) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:d0314549470b1e16…` |
| `2026-12-11 16:23Z` | [`CVE-2026-111423`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035249) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:95de0e5f96952da5…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112315`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035248) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:fcbbc4101a3c0c31…` |
| `2026-12-11 16:23Z` | [`CVE-2026-119079`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035247) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:93a3fd447b36d6b7…` |
| `2026-12-11 16:23Z` | [`CVE-2026-112322`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035246) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `11/11` | `sha256:6c466cccef01937a…` |
| `2026-12-11 16:21Z` | [`CVE-2025-1376`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035267) | `EXPR-DEBUGINFOD-PACKAGE-UPGRADE` | `debuginfod` | `6/6` | `sha256:0d15c32576248cbf…` |
| `2026-12-11 16:21Z` | [`CVE-2025-1352`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035266) | `EXPR-DEBUGINFOD-PACKAGE-UPGRADE` | `debuginfod` | `6/6` | `sha256:c25ff3964a4b137b…` |
| `2026-12-11 16:20Z` | [`CVE-2026-107708`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035261) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `6/6` | `sha256:f5cada6fe9564bc4…` |
| `2026-12-11 16:20Z` | [`CVE-2026-107778`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-11-00035256) | `EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE` | `kerberos` | `6/6` | `sha256:a6e2f207264ec64b…` |
| `2026-12-11 16:18Z` | [`UVI-2026-12-94000105`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000105) | `EXPR-RSYSLOG-ZERO-DAY-HARDENING` | `rsyslog` | `24/24` | `sha256:529764f1d1e90fd4…` |
| `2026-12-11 16:01Z` | [`CVE-2026-143443`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008403) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:b133289cf3da997e…` |
| `2026-12-11 16:01Z` | [`CVE-2026-143448`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008404) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:fb1dfa05ae733bed…` |

</details>

---

## 4. Live Fail-Closed Abstentions (Proof We Don't Fake Fixes)

A core difference between deterministic remediation and hype is knowing when **not** to touch a server. When a newly disclosed issue lacks a verified OS package or concrete mitigation indicators, Exultia's lab explicitly returns `UNSUPPORTED` or `INSUFFICIENT_EVIDENCE` (`exit 2`), leaves the sandbox untouched, and refuses to promote the advisory to `LAB_AND_VENDOR_VERIFIED`:

| Tested (UTC) | CVE / Advisory | Severity | Rule Checked | Gate | Fail-Closed Reason |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-10 19:25Z` | [`CVE-2015-1635`](https://exultia.tech/api/fbom?id=FBOM-UVI-2022-02-00000015) | 🟠 `HIGH` (8.8) | `ABSTAIN-WINDOWS-WUA-MANUAL` | `ABSTAINED` | INSUFFICIENT_EVIDENCE: Abstained from generic synthesis. |
| `2026-12-09 23:25Z` | [`CVE-2025-6965`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000079) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:24Z` | [`CVE-2026-11822`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000165) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:24Z` | [`CVE-2026-11824`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000166) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:24Z` | [`CVE-2026-27135`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000571) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:23Z` | [`CVE-2025-61984`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000292) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:23Z` | [`CVE-2025-61985`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000293) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:23Z` | [`CVE-2026-3497`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000672) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:22Z` | [`CVE-2026-40355`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000675) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |
| `2026-12-09 23:21Z` | [`CVE-2026-41989`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000676) | 🟠 `HIGH` (8.2) | `ABSTAIN-ICS-EMBEDDED-HARDWARE` | `ABSTAINED` | UNSUPPORTED: Industrial ICS/OT hardware firmware — outside Linux/Windows OS package-manager scope. |

---

## 5. 14-Day Continuous Validation Velocity & Rule Coverage

### Daily Activity (Last 14 UTC Days)

| Date (UTC) | Newly Disclosed Advisories | Lab-Verified Remediations | Held Back / Queued | Lab Volume |
| :--- | ---: | ---: | ---: | :--- |
| `2026-12-11` | 102 | **13,879** | 416 | `████████████████` |
| `2026-12-10` | 1,087 | **4,189** | 95 | `██████████████` |
| `2026-12-09` | 84 | **862** | 4,121 | `███████████` |
| `2026-12-08` | 1,486 | **0** | 0 | `·` |
| `2026-12-07` | 254 | **0** | 0 | `·` |
| `2026-12-06` | 4,736 | **0** | 0 | `·` |
| `2026-12-05` | 54 | **0** | 0 | `·` |
| `2026-12-04` | 331 | **0** | 0 | `·` |
| `2026-12-03` | 531 | **0** | 0 | `·` |
| `2026-12-02` | 404 | **0** | 0 | `·` |
| `2026-12-01` | 429 | **0** | 0 | `·` |
| `2026-11-30` | 305 | **0** | 0 | `·` |
| `2026-11-29` | 3 | **0** | 0 | `·` |
| `2026-11-28` | 0 | **0** | 0 | `·` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **6,595** | `2026-12-11 16:01Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,206** | `2026-12-11 05:20Z` |
| `EXPR-WINDOWS-MSRC-KB-WUA` | `windows` | **4,131** | `2026-12-10 20:15Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **874** | `2026-12-11 09:38Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **309** | `2026-12-11 05:30Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-11 09:32Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **212** | `2026-12-11 09:25Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-11 09:02Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-11 06:27Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **115** | `2026-12-11 11:36Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **114** | `2026-12-09 21:23Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **101** | `2026-12-11 09:38Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **85** | `2026-12-11 09:24Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **81** | `2026-12-11 12:41Z` |
| `EXPR-CURL-PROTOCOL-GUARD` | `curl` | **71** | `2026-12-09 21:28Z` |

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
| `exultia-ws2022` | Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2019` | Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2016` | Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2012r2` | Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2008r2` | Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>UVI-2026-12-94000105</code> (<code>EXPR-RSYSLOG-ZERO-DAY-HARDENING</code>, verified <code>2026-12-11 16:18Z</code>)</summary>

- **Advisory:** `UVI-2026-12-94000105` — rsyslog: imfile: local users can crash rsyslogd through followed (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94000105](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94000105) | **SHA-256:** `sha256:529764f1d1e90fd4fbd72ddee…`
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `6 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (rsyslog) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |   9576ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 9576ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    529ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 529ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    486ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 486ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    572ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 572ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    352ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 352ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    480ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 480ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    441ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 441ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    594ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 594ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    443ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) 5-step gate GATE:1:0:0:0:1 passed in 443ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    551ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 551ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    626ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 626ms
```

</details>

<details>
<summary><strong>Windows Server 2008 R2 -> 2025 Deterministic Runtime Mitigation (6/6 Fleet)</strong> — <code>CVE-2024-38063</code> (<code>EXPR-WINDOWS-TCPIP-IPV6-MITIGATION</code>, verified <code>2026-12-10 19:51Z</code>)</summary>

- **Advisory:** `CVE-2024-38063` — Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2024-08-00000001](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001) | **SHA-256:** `sha256:9809d5860f61186fdcd74905d…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-38063`](https://exultia.tech/cve/cve-2024-38063)
- **Sandbox Verdict:** `6 PASSED` · `0 FAILED` · `24 N/A`

```text
[PASSED] exultia-ws2025            | GATE:1:0:0:0:1     |  13828ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 13828ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2022            | GATE:1:0:0:0:1     |  15029ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 15029ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2019            | GATE:1:0:0:0:1     |  11334ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 11334ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2016            | GATE:1:0:0:0:1     |  10369ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 10369ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2012r2          | GATE:1:0:0:0:1     |  13573ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 13573ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2008r2          | GATE:1:0:0:0:1     |  14657ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 14657ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb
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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-11850</code> (<code>EXPR-KRB5-ADMIN-SERVER-PACKAGE-UPGRADE</code>, verified <code>2026-12-11 16:23Z</code>)</summary>

- **Advisory:** `CVE-2026-11850` — USN-8585-1: Kerberos vulnerabilities (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-07-00000062](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-07-00000062) | **SHA-256:** `sha256:abba90a5882698497d54b3fbe…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-11850`](https://exultia.tech/cve/cve-2026-11850)
- **Sandbox Verdict:** `11 PASSED` · `0 FAILED` · `19 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |   6079ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) sh -n OK; package check/upgrade verified in 6079ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... libgssa...
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |  97569ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libgssapi-krb5-2 1.20.1-2 -> 1.20.1-2+deb12u5 | sh -n OK; package check/upgrade verified in 97569ms (GATE:0:0:0:0:0); Reading package lists... Building dependency...
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  94379ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: libgssapi-krb5-2 1.19.2-2ubuntu0.1 -> 1.19.2-2ubuntu0.12 | sh -n OK; package check/upgrade verified in 94379ms (GATE:0:0:0:0:0); Reading package lists... Building d...
[N/A   ] vm-almalinux-90-pinned    | N/A                |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine-321-pinned      | N/A                |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on alpine.
[PASSED] vm-ubuntu                 | GATE:0:0:0:0:0     |  13006ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) sh -n OK; package check/upgrade verified in 13006ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... libgssapi-krb5-2 is already the newest version (1.20.1-6ub
[PASSED] vm-debian                 | GATE:0:0:0:0:0     |   7644ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) sh -n OK; package check/upgrade verified in 7644ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... libkrb5-3 is already the newest version (1.20.1-2+deb12u5)
[N/A   ] vm-rocky                  | N/A                |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — Fix (linux) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine                 | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — Fix (linux) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse                   | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (linux) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch                   | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (linux) is NOT_APPLICABLE on arch.
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2026-143443</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-11 16:01Z</code>)</summary>

- **Advisory:** `CVE-2026-143443` — CVE-2026-143443: In the Linux kernel, the Vulnerability (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94008403](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94008403) | **SHA-256:** `sha256:b133289cf3da997ea94849358…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-143443`](https://exultia.tech/cve/cve-2026-143443)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `29 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2012r2          | N/A                |      0ms | [exultia-ws2012r2] (Windows Server 2012 R2 Datacenter (Build 9600 EOL IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2008r2          | N/A                |      0ms | [exultia-ws2008r2] (Windows Server 2008 R2 SP1 Datacenter (Build 7601 EOL IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     | 309112ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: linux-image-generic 5.15.0.25.27 -> 5.15.0.208.180, linux-libc-dev 5.15.0-25.25 -> 5.15.0-208.218 | sh -n OK; package check/upgrade verified in 3091...
[N/A   ] vm-debian-12-pinned       | N/A:PKG_ABSENT     |    985ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu-2204-pinned     | N/A:PKG_ABSENT     |    996ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-almalinux-90-pinned    | N/A:PKG_ABSENT     |   1115ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine-321-pinned      | N/A:PKG_ABSENT     |    822ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-ubuntu                 | N/A:PKG_ABSENT     |    885ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    741ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A:PKG_ABSENT     |   1348ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-alpine                 | N/A:PKG_ABSENT     |   2162ms | [vm-alpine] (Alpine Linux v3.20 / Wolfi) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-suse                   | N/A:PKG_ABSENT     |   1118ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-arch                   | N/A:PKG_ABSENT     |   1109ms | [vm-arch] (Arch Linux Rolling) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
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
curl -fsSL 'https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001' | jq '.fbom | {fbomId, cveOrBundleId, verificationOrigin, provenance}'

# 3. Verify live Ed25519 signatures, 1-byte tamper rejection, and fail-closed abstentions (no root, no Exultia code)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# 4. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
