<!-- exultia-lab-fingerprint: 095cfe0e1f1bb7cc50771a5ed5812caa9a4d2b614e3a9729e8d3197e188c4cbb -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-17 14:14Z`  
- **Latest Lab Verification (UTC):** `2026-12-17 13:22Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **37,205** total (`+2,048` last 7d / `+17,148` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (24,090 OS-scoped FBOMs; 13,115 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **19,907** verified across **1,228** distinct live-tested executable command signatures (455 rule families) (`+1,205` 24h / `+19,907` 7d / `+19,907` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Fail-Closed Queue / Honest Abstentions** | **4,183** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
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
| `2026-12-17 13:22Z` | [`CVE-2026-34881`](https://exultia.tech/cve/cve-2026-34881) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034881)) | 🟡 `MEDIUM` (6.1) | glance (glance) Debian security update<br>`EXPR-GLANCE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (136821ms) |
| `2026-12-17 13:20Z` | [`CVE-2026-33636`](https://exultia.tech/cve/cve-2026-33636) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033636)) | 🟡 `MEDIUM` (6.1) | libpng16-16 (libpng1.6) Debian security update<br>`EXPR-LIBPNG16-16-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **2/2** PASS (26 N/A) | `GATE:0:0:0:0:0` (5969ms) |
| `2026-12-17 13:20Z` | [`CVE-2026-32935`](https://exultia.tech/cve/cve-2026-32935) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91032935)) | 🟡 `MEDIUM` (6.1) | php-phpseclib (php-phpseclib) Debian security update<br>`EXPR-PHP-PHPSECLIB-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (10685ms) |
| `2026-12-17 13:19Z` | [`CVE-2026-34303`](https://exultia.tech/cve/cve-2026-34303) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034303)) | 🟡 `MEDIUM` (6.1) | mariadb-server (mariadb) Debian security update<br>`EXPR-MYSQL-MARIADB-GUARD` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (13744ms) |
| `2026-12-17 13:19Z` | [`CVE-2026-34080`](https://exultia.tech/cve/cve-2026-34080) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034080)) | 🟡 `MEDIUM` (6.1) | xdg-dbus-proxy (xdg-dbus-proxy) Debian security update<br>`EXPR-XDG-DBUS-PROXY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (10125ms) |
| `2026-12-17 13:19Z` | [`CVE-2026-3381`](https://exultia.tech/cve/cve-2026-3381) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91003381)) | 🟡 `MEDIUM` (6.1) | libcompress-raw-zlib-perl (libcompress-raw-zlib-perl) Debian security update<br>`EXPR-COMPRESSION-BROTLI-GUARD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **20/20** PASS (8 N/A) | `GATE:0:0:0:0:0` (13260ms) |
| `2026-12-17 13:18Z` | [`CVE-2026-33551`](https://exultia.tech/cve/cve-2026-33551) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033551)) | 🟡 `MEDIUM` (6.1) | keystone (keystone) Debian security update<br>`EXPR-KEYSTONE-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (170542ms) |
| `2026-12-17 13:15Z` | [`CVE-2026-3494`](https://exultia.tech/cve/cve-2026-3494) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91003494)) | 🟡 `MEDIUM` (6.1) | mariadb-server (mariadb) Debian security update<br>`EXPR-MYSQL-MARIADB-GUARD` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (13430ms) |
| `2026-12-17 13:14Z` | [`CVE-2026-33250`](https://exultia.tech/cve/cve-2026-33250) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033250)) | 🟡 `MEDIUM` (6.1) | freeciv (freeciv) Debian security update<br>`EXPR-FREECIV-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (32296ms) |
| `2026-12-17 13:10Z` | [`CVE-2026-33278`](https://exultia.tech/cve/cve-2026-33278) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033278)) | 🟡 `MEDIUM` (6.1) | unbound (unbound) Debian security update<br>`EXPR-UNBOUND-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **2/2** PASS (26 N/A) | `GATE:0:0:0:0:0` (14469ms) |
| `2026-12-17 13:10Z` | [`CVE-2026-32274`](https://exultia.tech/cve/cve-2026-32274) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91032274)) | 🟡 `MEDIUM` (6.1) | black (black) Debian security update<br>`EXPR-BLACK-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (12247ms) |
| `2026-12-17 13:10Z` | [`CVE-2026-33549`](https://exultia.tech/cve/cve-2026-33549) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033549)) | 🟡 `MEDIUM` (6.1) | spip (spip) Debian security update<br>`EXPR-SPIP-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (16548ms) |
| `2026-12-17 13:10Z` | [`CVE-2026-34475`](https://exultia.tech/cve/cve-2026-34475) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034475)) | 🟡 `MEDIUM` (6.1) | varnish (varnish) Debian security update<br>`EXPR-VARNISH-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (20292ms) |
| `2026-12-17 13:09Z` | [`CVE-2026-34155`](https://exultia.tech/cve/cve-2026-34155) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034155)) | 🟡 `MEDIUM` (6.1) | rauc (rauc) Debian security update<br>`EXPR-RAUC-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (14061ms) |
| `2026-12-17 13:09Z` | [`CVE-2026-34000`](https://exultia.tech/cve/cve-2026-34000) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034000)) | 🟡 `MEDIUM` (6.1) | xorg-server (xorg-server) Debian security update<br>`EXPR-XORG-SERVER-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:0:0` (22358ms) |
| `2026-12-17 13:09Z` | [`CVE-2026-34982`](https://exultia.tech/cve/cve-2026-34982) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034982)) | 🟡 `MEDIUM` (6.1) | vim-tiny (vim) Debian security update<br>`EXPR-VIM-TINY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:✅ Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (2115ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-17 13:22Z` | [`CVE-2026-34881`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034881) | `EXPR-GLANCE-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:aab1260b06b6c297…` |
| `2026-12-17 13:20Z` | [`CVE-2026-33636`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033636) | `EXPR-LIBPNG16-16-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:ff77a8e46ee29229…` |
| `2026-12-17 13:20Z` | [`CVE-2026-32935`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91032935) | `EXPR-PHP-PHPSECLIB-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:2ca4ee52fc467f3c…` |
| `2026-12-17 13:19Z` | [`CVE-2026-34303`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034303) | `EXPR-MYSQL-MARIADB-GUARD` | `mysql` | `4/4` | `sha256:ec735217f5850c46…` |
| `2026-12-17 13:19Z` | [`CVE-2026-34080`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034080) | `EXPR-XDG-DBUS-PROXY-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:e311665d4443456d…` |
| `2026-12-17 13:19Z` | [`CVE-2026-3381`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91003381) | `EXPR-COMPRESSION-BROTLI-GUARD` | `compression` | `20/20` | `sha256:675371bb43263e1a…` |
| `2026-12-17 13:18Z` | [`CVE-2026-33551`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033551) | `EXPR-KEYSTONE-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:a4f0ba267b2d9db2…` |
| `2026-12-17 13:15Z` | [`CVE-2026-3494`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91003494) | `EXPR-MYSQL-MARIADB-GUARD` | `mysql` | `4/4` | `sha256:bf61786186fee316…` |
| `2026-12-17 13:14Z` | [`CVE-2026-33250`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033250) | `EXPR-FREECIV-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:ed015bacc5b8fc4d…` |
| `2026-12-17 13:13Z` | [`CVE-2026-32710`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91032710) | `EXPR-MYSQL-MARIADB-GUARD` | `mysql` | `4/4` | `sha256:b6ab0a71a69b4db1…` |
| `2026-12-17 13:10Z` | [`CVE-2026-33278`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033278) | `EXPR-UNBOUND-PACKAGE-UPGRADE` | `dns` | `2/2` | `sha256:2a345835a6ed1d92…` |
| `2026-12-17 13:10Z` | [`CVE-2026-32274`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91032274) | `EXPR-BLACK-PACKAGE-UPGRADE` | `python` | `1/1` | `sha256:2ae76694314d06ce…` |
| `2026-12-17 13:10Z` | [`CVE-2026-33549`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033549) | `EXPR-SPIP-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:53b44f9ee77d9189…` |
| `2026-12-17 13:10Z` | [`CVE-2026-34475`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034475) | `EXPR-VARNISH-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:3ab110a25e7a8414…` |
| `2026-12-17 13:09Z` | [`CVE-2026-34155`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034155) | `EXPR-RAUC-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:07160e3dce672688…` |
| `2026-12-17 13:09Z` | [`CVE-2026-34000`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034000) | `EXPR-XORG-SERVER-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:ef0b5d8c43c41166…` |
| `2026-12-17 13:09Z` | [`CVE-2026-34982`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034982) | `EXPR-VIM-TINY-PACKAGE-UPGRADE` | `vim` | `4/4` | `sha256:54ebc94005d274af…` |
| `2026-12-17 13:09Z` | [`CVE-2026-33412`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033412) | `EXPR-VIM-TINY-PACKAGE-UPGRADE` | `vim` | `4/4` | `sha256:d3384ce45f4eaf6d…` |
| `2026-12-17 13:08Z` | [`CVE-2026-35091`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91035091) | `EXPR-COROSYNC-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:cea0adf63faf5e87…` |
| `2026-12-17 13:08Z` | [`CVE-2025-30472`](https://exultia.tech/api/fbom?id=FBOM-UVI-2025-10-00000162) | `EXPR-COROSYNC-PACKAGE-UPGRADE` | `c/c++` | `2/2` | `sha256:4ca50146a3b42e87…` |
| `2026-12-17 13:08Z` | [`CVE-2026-34079`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034079) | `EXPR-FLATPAK-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:f34a9900edff1941…` |
| `2026-12-17 13:08Z` | [`CVE-2026-34078`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034078) | `EXPR-FLATPAK-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:f6e1bf54ac73d584…` |
| `2026-12-17 13:07Z` | [`CVE-2026-33347`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033347) | `EXPR-PHP-LEAGUE-COMMONMARK-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:12910ba1c514ac07…` |
| `2026-12-17 13:07Z` | [`CVE-2026-30838`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91030838) | `EXPR-PHP-LEAGUE-COMMONMARK-PACKAGE-UPGRADE` | `php` | `1/1` | `sha256:2039e7a7088368a8…` |
| `2026-12-17 13:07Z` | [`CVE-2026-33550`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91033550) | `EXPR-SOGO-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:e5842bc23b62a62e…` |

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
| `2026-12-17` | 93 | **1,001** | 599 | `███████████` |
| `2026-12-16` | 111 | **543** | 721 | `██████████` |
| `2026-12-15` | 254 | **345** | 24 | `██████████` |
| `2026-12-14` | 39 | **78** | 1 | `███████` |
| `2026-12-13` | 22 | **17,939** | 2,818 | `████████████████` |
| `2026-12-12` | 4 | **0** | 0 | `·` |
| `2026-12-11` | 77 | **1** | 2 | `█` |
| `2026-12-10` | 1,448 | **0** | 1 | `·` |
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
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **871** | `2026-12-17 12:23Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **280** | `2026-12-16 12:26Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **261** | `2026-12-17 13:19Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **238** | `2026-12-16 13:54Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **114** | `2026-12-14 00:36Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **94** | `2026-12-14 00:34Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **81** | `2026-12-17 06:40Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **81** | `2026-12-17 13:05Z` |
| `EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `thunderbird` | **67** | `2026-12-17 11:58Z` |
| `EXPR-FIREFOX-PACKAGE-UPGRADE` | `firefox` | **64** | `2026-12-17 07:47Z` |
| `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `gstreamer1-0-plugins-bad` | **63** | `2026-12-17 12:10Z` |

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
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-34881</code> (<code>EXPR-GLANCE-PACKAGE-UPGRADE</code>, verified <code>2026-12-17 13:22Z</code>)</summary>

- **Advisory:** `CVE-2026-34881` — glance (glance) Debian security update (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-01-91034881](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91034881) | **SHA-256:** `sha256:aab1260b06b6c2972cffce279…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-34881`](https://exultia.tech/cve/cve-2026-34881)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `27 N/A`

```text
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2019            | N/A                |      0ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2016            | N/A                |      0ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on Windows.
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A                |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on ubuntu.
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     | 136821ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: glance 2:25.1.0-2 -> 2:25.1.0-2+deb12u5 | [staged historical baseline glance=2:25.1.0-2] sh -n OK; package check/upgrade verified in 136821ms (GATE:0:0:0:0:0); Re...
[N/A   ] vm-ubuntu-2204-pinned     | N/A                |      0ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-almalinux-90-pinned    | N/A                |      0ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine-321-pinned      | N/A                |      0ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) N/A — Fix (linux) is NOT_APPLICABLE on alpine.
[N/A   ] vm-ubuntu                 | N/A                |      0ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) N/A — Fix (linux) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-debian                 | N/A:PKG_ABSENT     |    344ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) N/A — NOT_APPLICABLE: target package not installed (syntax verified via sh -n; target package absent in sandbox)
[N/A   ] vm-rocky                  | N/A                |      0ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) N/A — Fix (linux) is NOT_APPLICABLE on rocky.
[N/A   ] vm-alpine                 | N/A                |      0ms | [vm-alpine] (Alpine Linux v3.20) N/A — Fix (linux) is NOT_APPLICABLE on alpine.
[N/A   ] vm-suse                   | N/A                |      0ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) N/A — Fix (linux) is NOT_APPLICABLE on suse.
[N/A   ] vm-arch                   | N/A                |      0ms | [vm-arch] (Arch Linux Rolling) N/A — Fix (linux) is NOT_APPLICABLE on arch.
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
