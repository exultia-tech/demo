<!-- exultia-lab-fingerprint: 9e89a238353391d20d90e0d07e66bf4012043665691d84849a649fa6058f327a -->
# Exultia Continuous Multi-OS Validation Lab Report

[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml) [![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

**Proof of continuous function — no local lab required.** This document is automatically regenerated and committed from [Exultia](https://exultia.tech)'s live multi-OS sandbox validation pipeline and independent 9-Gate CI suite. Every validated advisory links directly to its live verifiable **FBOM-1.0** (Fix Bill of Materials) JSON record, SHA-256 digest, and Ed25519 signature.

- **Report Generated (UTC):** `2026-12-27 22:15Z`  
- **Latest Lab Verification (UTC):** `2026-12-24 17:09Z`  
- **Daily Archive:** [`lab-reports/`](lab-reports/README.md) (rolling timestamped history)  
- **Tangible Signed Proof Bundles:** [`lab-reports/evidence/`](lab-reports/evidence/README.md) (`10` signed FBOM-1.0 JSON + Before/After diff transcripts · [`SHA256SUMS.txt`](lab-reports/evidence/SHA256SUMS.txt))  
- **Public CVE Proof Catalog:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · **Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)  
- **Live Public API Source:** [`https://exultia.tech/api/validation/lab-report`](https://exultia.tech/api/validation/lab-report)

---

## 1. At-a-Glance Proof Summary

| Validation Metric | Live Observed Value | What This Proves |
| :--- | :--- | :--- |
| **Disclosed Advisories Tracked (UVI Catalog)** | **41,745** total (`+1,809` last 7d / `+16,418` last 30d) | Newly disclosed CVEs & security advisories continuously ingested daily (25,608 OS-scoped FBOMs; 16,137 non-OS / informational advisories excluded). |
| **Multi-OS Lab-Verified Remediations (FBOM-1.0)** | **18,899** verified across **1,701** distinct live-tested executable command signatures (684 rule families) (`+0` 24h / `+1,257` 7d / `+18,899` 30d) | Every unique executable command signature is executed live across multi-OS sandboxes before promotion (`LAB_AND_VENDOR_VERIFIED`; attributed across CVEs sharing identical compiled commands). |
| **Verification Scope Breakdown (`individual` / `signature-cloned` / `WUA syntax+COM`)** | **927** individually executed · **17,972** rule-family signature-attributed · **4,134** Windows WUA syntax/COM checked | Explicitly separates direct single-CVE sandbox runs from `LIVE_SANDBOX_RULE_FAMILY_SIGNATURE` cloned proofs and `WUA_SYNTAX_AND_COM_VERIFIED` Windows KB syntax/COM searches (no forced reboot). |
| **Fail-Closed Queue / Honest Abstentions** | **6,709** held back at `PUBLISHED_VENDOR_METHODOLOGY` | Issues without a verified deterministic mitigation fail closed (`UNSUPPORTED` / `INSUFFICIENT_EVIDENCE`) instead of claiming a fake fix. |
| **Continuous Multi-OS Lab Fleet** | **28 registered sandboxes** (24 always-on Linux + 4 supported Windows Server Proxmox VE KVM baselines) (including **9** pinned/full-kernel Linux & Windows Server vulnerable baselines) | Covers Ubuntu, Debian, Rocky/AlmaLinux, openSUSE, Arch, Alpine, and 4 supported Windows Server generations (2016, 2019, 2022 & 2025, IIS + ASP.NET + WUA COM) — reverted deterministically between runs. |
| **Adversarial Semantic Validation Corpus** | **115/115 PASS** (`100%` precision, `0%` false remediations, `100%` abstention accuracy) | Verified against adversarial false-positive, wrong-package substitution, and cross-OS edge cases. |
| **Independent 9-Gate Black-Box CI (4 Vetted Distros)** | ✅ **SUCCESS** — [Run #75](https://github.com/exultia-tech/demo/actions/runs/52133525738) (`2026-12-27 15:54Z`) | Runs on **GitHub-hosted `ubuntu-24.04` runners**: end-to-end cryptographic provenance, install, live apply/rollback, native upgrade, drift repair & attestation across Ubuntu 24.04, Debian 12, Rocky 9 & Alpine 3.21. |

## 2. Tangible Lab Fix Artifacts (Before → After Proof Bundles)

Rather than publishing summary counts alone, every report refresh commits **10 self-contained, Root-delegated Ed25519-signed lab proof bundles** directly under [`lab-reports/evidence/`](lab-reports/evidence/README.md) (and uploads them as an immutable GitHub Actions artifact `exultia-lab-evidence`). This snapshot captures **29 live host Before → After command & config snapshots**, **45 observed `BEFORE → AFTER` OS package upgrades**, **43 verified 5-step reversible runtime guard transitions**, and **5 full unredacted canonical SHA-256 + Ed25519 proofs** — independently verifiable offline via `python3 scripts/verify-lab-evidence.py --strict`:

| CVE / Advisory | Proof Type | Concrete Observed Lab Result (`BEFORE → AFTER`) | Committed Artifacts | Cryptographic Proof |
| :--- | :--- | :--- | :--- | :--- |
| [`CVE-2026-88821`](https://exultia.tech/cve/cve-2026-88821) | `runtime-guard` | **24** sandboxes verified `GATE:1:0:0:0:1` (`Exposed → Mitigated → Rolled Back → Restored`) | [Diff Proof](lab-reports/evidence/CVE-2026-88821.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2026-88821.fbom.json) | ✅ Ed25519 Signed |
| [`CVE-2024-38063`](https://exultia.tech/cve/cve-2024-38063) | `windows-guard` | **4** sandboxes verified `GATE:1:0:0:0:1` (`Exposed → Mitigated → Rolled Back → Restored`) | [Diff Proof](lab-reports/evidence/CVE-2024-38063.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2024-38063.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| [`CVE-2026-148716`](https://exultia.tech/cve/cve-2026-148716) | `package-upgrade` | `libc-bin 2.39-0ubuntu8.13 → 2.39-0ubuntu8.14` (**13** package upgrades across **7** sandboxes) | [Diff Proof](lab-reports/evidence/CVE-2026-148716.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2026-148716.fbom.json) | ✅ Ed25519 Signed |
| [`CVE-2023-52879`](https://exultia.tech/cve/cve-2023-52879) | `kernel-remediation` | `linux-image-generic 5.15.0.25.27 → 5.15.0.217.182` (**2** package upgrades across **1** sandboxes) | [Diff Proof](lab-reports/evidence/CVE-2023-52879.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2023-52879.fbom.json) | ✅ Ed25519 Signed |
| [`CVE-2026-106069`](https://exultia.tech/cve/cve-2026-106069) | `fail-closed-abstention` | Fail-closed `ABSTAIN-UNSUPPORTED-GENERIC` (`exit 2`, 0 host mutations, not promoted) | [Diff Proof](lab-reports/evidence/CVE-2026-106069.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2026-106069.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| [`CVE-2024-6409`](https://exultia.tech/cve/cve-2024-6409) | `package-upgrade` | `libssl3 3.0.9-1 → 3.0.22-1~deb12u2` (**9** package upgrades across **3** sandboxes) | [Diff Proof](lab-reports/evidence/CVE-2024-6409.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2024-6409.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| [`CVE-2017-0144`](https://exultia.tech/cve/cve-2017-0144) | `windows-guard` | **4** sandboxes verified `GATE:1:0:0:0:1` (`Exposed → Mitigated → Rolled Back → Restored`) | [Diff Proof](lab-reports/evidence/CVE-2017-0144.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2017-0144.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| [`CVE-2024-6387`](https://exultia.tech/cve/cve-2024-6387) | `runtime-guard` | `libssl3 3.0.9-1 → 3.0.22-1~deb12u2` (**13** package upgrades across **4** sandboxes) | [Diff Proof](lab-reports/evidence/CVE-2024-6387.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2024-6387.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| [`CVE-2026-120665`](https://exultia.tech/cve/cve-2026-120665) | `package-upgrade` | `libssl3 3.0.9-1 → 3.0.22-1~deb12u2` (**8** package upgrades across **4** sandboxes) | [Diff Proof](lab-reports/evidence/CVE-2026-120665.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2026-120665.fbom.json) | ✅ Ed25519 Signed |
| [`CVE-2026-142748`](https://exultia.tech/cve/cve-2026-142748) | `windows-guard` | **4** sandboxes verified `GATE:1:0:0:0:1` (`Exposed → Mitigated → Rolled Back → Restored`) | [Diff Proof](lab-reports/evidence/CVE-2026-142748.proof.txt) · [Signed FBOM](lab-reports/evidence/CVE-2026-142748.fbom.json) | ✅ Ed25519 Signed |

### Live Host Command & Config Snippets (Before → After → Rollback)

Actual command output and configuration snippets captured directly on Exultia's Linux and Windows Server lab hosts (cryptographically bound inside each signed `.fbom.json` above):

<details open>
<summary><strong><code>CVE-2026-88821</code> — 5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> (<code>vm-ubuntu</code> · <a href="lab-reports/evidence/CVE-2026-88821.proof.txt">full multi-OS proof</a>)</summary>

- **Host Config / Target:** `nftables:inet:exultia_memcached`
- **Host Inspection Command:** `nft -nn list table inet exultia_memcached`

```diff
# --- BEFORE (vm-ubuntu) ---
- Error: No such file or directory
- list table inet exultia_memcached
-                 ^^^^^^^^^^^^^^^^^
# +++ AFTER APPLY (vm-ubuntu) +++
+ table inet exultia_memcached {
+ 	chain input {
+ 		type filter hook input priority 0; policy accept;
+ 		iifname != "lo" tcp dport 11211 drop
+ 		iifname != "lo" udp dport 11211 drop
+ 	}
+ }
# --- AFTER ROLLBACK (RESTORED) ---
  Error: No such file or directory
  list table inet exultia_memcached
                  ^^^^^^^^^^^^^^^^^
```

</details>

<details open>
<summary><strong><code>CVE-2024-38063</code> — Windows Server 2016 -> 2025 Deterministic Runtime Mitigation (4/4 Supported Fleet)</strong> (<code>exultia-ws2025</code> · <a href="lab-reports/evidence/CVE-2024-38063.proof.txt">full multi-OS proof</a>)</summary>

- **Host Config / Target:** `HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters + WindowsFirewall:Exultia-IPv6-Guard`
- **Host Inspection Command:** `Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters' -Name DisabledComponents; Get-NetFirewallRule -DisplayName 'Exultia-IPv6-Guard'`

```diff
# --- BEFORE (exultia-ws2025) ---
- Registry: HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters
- DisabledComponents = 0
- FirewallRule: Exultia-IPv6-Guard = (absent)
# +++ AFTER APPLY (exultia-ws2025) +++
+ Registry: HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters
+ DisabledComponents = 255
+ FirewallRule: DisplayName=Exultia-IPv6-Guard Enabled=True Direction=Inbound Action=Block RemoteAddress=::/1,8000::/1
# --- AFTER ROLLBACK (RESTORED) ---
  Registry: HKLM:\SYSTEM\CurrentControlSet\Services\Tcpip6\Parameters
  DisabledComponents = 0
  FirewallRule: Exultia-IPv6-Guard = (absent)
```

</details>

<details>
<summary><strong><code>CVE-2026-148716</code> — Native OS Package & Crypto Policy Verification</strong> (<code>vm-debian-12-pinned</code> · <a href="lab-reports/evidence/CVE-2026-148716.proof.txt">full multi-OS proof</a>)</summary>

- **Host Inspection Command:** `dpkg-query -W -f='${Package}\t${Version}\n' libc6 libc-bin && ldd --version | head -n 1`

```diff
# --- BEFORE (vm-debian-12-pinned) ---
- libc-bin	2.36-9
- libc6	2.36-9
- ldd (Debian GLIBC 2.36-9) 2.36
# +++ AFTER APPLY (vm-debian-12-pinned) +++
+ libc-bin	2.36-9+deb12u15
+ libc6	2.36-9+deb12u15
+ ldd (Debian GLIBC 2.36-9+deb12u15) 2.36
```

</details>

<details>
<summary><strong><code>CVE-2024-6409</code> — Linux OpenSSH Package Upgrade (Pinned Baselines)</strong> (<code>vm-debian-12-pinned</code> · <a href="lab-reports/evidence/CVE-2024-6409.proof.txt">full multi-OS proof</a>)</summary>

- **Host Inspection Command:** `dpkg-query -W -f='${Package}\t${Version}\n' openssh-server openssh-client openssl libssl3 && sshd -V`

```diff
# --- BEFORE (vm-debian-12-pinned) ---
- libssl3	3.0.9-1
- openssh-client	1:9.2p1-2
- openssh-server	1:9.2p1-2
- openssl	3.0.9-1
- OpenSSH_9.2, OpenSSL 3.0.9 30 May 2023
# +++ AFTER APPLY (vm-debian-12-pinned) +++
+ libssl3	3.0.22-1~deb12u2
+ openssh-client	1:9.2p1-2+deb12u10
+ openssh-server	1:9.2p1-2+deb12u10
+ openssl	3.0.22-1~deb12u2
+ OpenSSH_9.2, OpenSSL 3.0.22 25 Aug 2026
```

</details>

<details>
<summary><strong><code>CVE-2017-0144</code> — Windows Server 2016–2025 EternalBlue SMBv1 Guard</strong> (<code>exultia-ws2025</code> · <a href="lab-reports/evidence/CVE-2017-0144.proof.txt">full multi-OS proof</a>)</summary>

- **Host Config / Target:** `HKLM:\SYSTEM\CurrentControlSet\Services\LanmanServer\Parameters`
- **Host Inspection Command:** `Get-ItemProperty 'HKLM:\SYSTEM\CurrentControlSet\Services\LanmanServer\Parameters' | Select SMB1,RequireSecuritySignature`

```diff
# --- BEFORE (exultia-ws2025) ---
- Registry: HKLM:\SYSTEM\CurrentControlSet\Services\LanmanServer\Parameters
- SMB1 = (not set)
- RequireSecuritySignature = (not set)
# +++ AFTER APPLY (exultia-ws2025) +++
+ Registry: HKLM:\SYSTEM\CurrentControlSet\Services\LanmanServer\Parameters
+ SMB1 = 0
+ RequireSecuritySignature = 1
# --- AFTER ROLLBACK (RESTORED) ---
  Registry: HKLM:\SYSTEM\CurrentControlSet\Services\LanmanServer\Parameters
  SMB1 = (not set)
  RequireSecuritySignature = (not set)
```

</details>

<details>
<summary><strong><code>CVE-2024-6387</code> — Linux OpenSSH regreSSHion Reversible Guard</strong> (<code>vm-debian-12-pinned</code> · <a href="lab-reports/evidence/CVE-2024-6387.proof.txt">full multi-OS proof</a>)</summary>

- **Host Config / Target:** `/etc/ssh/sshd_config.d/00-exultia-cve-2024-6387.conf`
- **Host Inspection Command:** `sshd -T | grep -iE '^(logingracetime|maxauthtries)'; cat /etc/ssh/sshd_config.d/00-exultia-cve-2024-6387.conf`

```diff
# --- BEFORE (vm-debian-12-pinned) ---
- logingracetime 120
- maxauthtries 6
- # /etc/ssh/sshd_config.d/00-exultia-cve-2024-6387.conf: (not present)
# +++ AFTER APPLY (vm-debian-12-pinned) +++
+ logingracetime 0
+ maxauthtries 4
+ # /etc/ssh/sshd_config.d/00-exultia-cve-2024-6387.conf
+ # Exultia OpenSSH Guard (CVE-2024-6387)
+ LoginGraceTime 0
+ MaxAuthTries 4
+ PermitEmptyPasswords no
+ X11Forwarding no
+ AllowAgentForwarding no
# --- AFTER ROLLBACK (RESTORED) ---
  logingracetime 120
  maxauthtries 6
  # /etc/ssh/sshd_config.d/00-exultia-cve-2024-6387.conf: (not present)
```

</details>

> **Verify All Artifacts Offline (Zero Exultia Code):** Run `python3 scripts/verify-lab-evidence.py --strict` to independently check [`SHA256SUMS.txt`](lab-reports/evidence/SHA256SUMS.txt), Root Ed25519 key delegation, operational Ed25519 signatures, unredacted canonical payload digests, live host Before/After snippets, and real `BEFORE != AFTER` fix diffs across all committed bundles.

## 2B. How to Read the 5-Step Lab Proof Gates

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
| `2026-12-24 17:09Z` | [`CVE-2023-52879`](https://exultia.tech/cve/cve-2023-52879) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000496)) | 🟠 `HIGH` (8.2) | USN-9905-1: Linux kernel (Xilinx) vulnerabilities<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:2:0` (75399ms) |
| `2026-12-24 17:09Z` | [`CVE-2023-53305`](https://exultia.tech/cve/cve-2023-53305) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000497)) | 🟠 `HIGH` (8.2) | USN-9918-1: Linux kernel (AWS FIPS) vulnerabilities<br>`EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:2:0` (75399ms) |
| `2026-12-24 13:19Z` | [`CVE-2026-159220`](https://exultia.tech/cve/cve-2026-159220) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91159220)) | 🟡 `MEDIUM` (6.1) | ntfs-3g (ntfs-3g) Debian security update<br>`EXPR-NTFS-3G-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:2:0` (15455ms) |
| `2026-12-24 09:48Z` | [`CVE-2026-158573`](https://exultia.tech/cve/cve-2026-158573) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91158573)) | 🟡 `MEDIUM` (6.1) | haproxy (haproxy) Debian security update<br>`EXPR-HAPROXY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:2:0` (9370ms) |
| `2026-12-24 09:48Z` | [`CVE-2026-158572`](https://exultia.tech/cve/cve-2026-158572) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91158572)) | 🟡 `MEDIUM` (6.1) | haproxy (haproxy) Debian security update<br>`EXPR-HAPROXY-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:2:0` (9370ms) |
| `2026-12-24 07:16Z` | [`CVE-2026-125111`](https://exultia.tech/cve/cve-2026-125111) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125111)) | 🟡 `MEDIUM` (6.1) | ruby-rack (ruby-rack) Debian security update<br>`EXPR-RUBY-RACK-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:2:0` (13965ms) |
| `2026-12-24 07:16Z` | [`CVE-2026-125110`](https://exultia.tech/cve/cve-2026-125110) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125110)) | 🟡 `MEDIUM` (6.1) | ruby-rack (ruby-rack) Debian security update<br>`EXPR-RUBY-RACK-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:2:0` (13965ms) |
| `2026-12-24 04:14Z` | [`CVE-2024-25269`](https://exultia.tech/cve/cve-2024-25269) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001107)) | 🟠 `HIGH` (8.2) | USN-9916-1: libheif regression<br>`EXPR-HEIF-GDK-PIXBUF-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **1/1** PASS (27 N/A) | `GATE:0:0:0:2:0` (19004ms) |
| `2026-12-24 01:57Z` | [`CVE-2025-68431`](https://exultia.tech/cve/cve-2025-68431) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012664)) | 🟠 `HIGH` (7.8) | USN-9916-1: libheif regression<br>`EXPR-LIBHEIF1-PACKAGE-UPGRADE` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **2/2** PASS (26 N/A) | `GATE:0:0:0:2:0` (12176ms) |
| `2026-12-24 01:13Z` | [`CVE-2026-148716`](https://exultia.tech/cve/cve-2026-148716) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012663)) | 🟡 `MEDIUM` (6.1) | USN-9923-1: GNU C Library vulnerabilities<br>`EXPR-GLIBC-PACKAGE-UPGRADE` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:0:0:0:0:0` (16397ms) |
| `2026-12-23 16:22Z` | [`CVE-2026-158892`](https://exultia.tech/cve/cve-2026-158892) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003536)) | 🟠 `HIGH` (8.2) | CVE-2026-158892 - Presenton 0.4.7-beta before 0.8.7-beta Path Traversal via n…<br>`EXPR-NGINX-HTTP-HARDENING` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:2:0:0:0:2` (7897ms) |
| `2026-12-23 11:56Z` | [`CVE-2026-88821`](https://exultia.tech/cve/cve-2026-88821) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012152)) | 🔴 `CRITICAL` (9.2) | CVE-2026-88821: In Eclipse Grizzly Memcached versions Vulnerability<br>`EXPR-MEMCACHED-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (750ms) |
| `2026-12-22 15:07Z` | [`CVE-2026-146274`](https://exultia.tech/cve/cve-2026-146274) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001430)) | 🟠 `HIGH` (8.2) | CVE-2026-146274 - ksmbd: fix out-of-bounds read in expired-session LOCK check<br>`EXPR-KERNEL-MODPROBE-BLACKLIST-KSMBD` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (367ms) |
| `2026-12-22 12:37Z` | [`CVE-2019-25788`](https://exultia.tech/cve/cve-2019-25788) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000047)) | 🔴 `CRITICAL` (9.8) | CVE-2019-25788 - wiki-plugin-datalog 0.1.0 before 0.1.6 OS Command Injection…<br>`EXPR-CURL-PROTOCOL-GUARD` | `Ubu:✅ Deb:✅ Rky:N/A Alp:✅`<br>`Win: 4 N/A` | **21/21** PASS (7 N/A) | `GATE:0:0:0:0:0` (10088ms) |
| `2026-12-22 12:36Z` | [`CVE-2026-157031`](https://exultia.tech/cve/cve-2026-157031) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000112)) | 🔴 `CRITICAL` (9.8) | CVE-2026-157031: joeferner redis-commander (CWE-306: Missing Authentication f…<br>`EXPR-REDIS-COMMAND-LOCKDOWN` | `Ubu:N/A Deb:N/A Rky:N/A Alp:N/A`<br>`Win: 4 N/A` | **4/4** PASS (24 N/A) | `GATE:0:0:0:0:0` (7498ms) |
| `2026-12-21 04:10Z` | [`CVE-2026-156314`](https://exultia.tech/cve/cve-2026-156314) ([FBOM](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91156314)) | 🟠 `HIGH` (7.8) | proftpd-core (proftpd-dfsg) unfixed zero-day / open Debian vulnerability<br>`EXPR-FTPD-ZERO-DAY-ISOLATION` | `Ubu:✅ Deb:✅ Rky:✅ Alp:✅`<br>`Win: 4 N/A` | **24/24** PASS (4 N/A) | `GATE:1:0:0:0:1` (1182ms) |

<details>
<summary><strong>Expand Raw Chronological Latest 25 Lab Verifications (with FBOM SHA-256 Digests)</strong></summary>

| Verified (UTC) | Advisory | Rule Family | Tech | Passed / Applicable | FBOM SHA-256 Digest |
| :--- | :--- | :--- | :--- | :--- | :--- |
| `2026-12-24 17:09Z` | [`CVE-2023-52879`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000496) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:7b2fb01a944720da…` |
| `2026-12-24 17:09Z` | [`CVE-2023-53305`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000497) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:9f6d97af6563c5a1…` |
| `2026-12-24 13:19Z` | [`CVE-2026-159220`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91159220) | `EXPR-NTFS-3G-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:80405edcc5ca71da…` |
| `2026-12-24 09:48Z` | [`CVE-2026-158573`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91158573) | `EXPR-HAPROXY-PACKAGE-UPGRADE` | `network` | `4/4` | `sha256:33b015194bf0355c…` |
| `2026-12-24 09:48Z` | [`CVE-2026-158572`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91158572) | `EXPR-HAPROXY-PACKAGE-UPGRADE` | `network` | `4/4` | `sha256:ece646ee175e2248…` |
| `2026-12-24 07:16Z` | [`CVE-2026-125111`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125111) | `EXPR-RUBY-RACK-PACKAGE-UPGRADE` | `ruby` | `1/1` | `sha256:8773b00bb5a636fb…` |
| `2026-12-24 07:16Z` | [`CVE-2026-125110`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125110) | `EXPR-RUBY-RACK-PACKAGE-UPGRADE` | `ruby` | `1/1` | `sha256:872625bc39c95414…` |
| `2026-12-24 07:16Z` | [`CVE-2026-125108`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-01-91125108) | `EXPR-RUBY-RACK-PACKAGE-UPGRADE` | `ruby` | `1/1` | `sha256:d9b9839647f89e01…` |
| `2026-12-24 04:14Z` | [`CVE-2024-25269`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001107) | `EXPR-HEIF-GDK-PIXBUF-PACKAGE-UPGRADE` | `linux` | `1/1` | `sha256:43b36d190bb5bc19…` |
| `2026-12-24 01:57Z` | [`CVE-2025-68431`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012664) | `EXPR-LIBHEIF1-PACKAGE-UPGRADE` | `linux` | `2/2` | `sha256:6c9aabfba606993e…` |
| `2026-12-24 01:13Z` | [`CVE-2026-148716`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012663) | `EXPR-GLIBC-PACKAGE-UPGRADE` | `glibc` | `24/24` | `sha256:faa38ffd095d7a18…` |
| `2026-12-24 00:12Z` | [`CVE-2023-53231`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001099) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:59fafc4fbe41c33f…` |
| `2026-12-24 00:12Z` | [`CVE-2024-46742`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00001124) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:5e9fd02a1ea8a760…` |
| `2026-12-23 23:57Z` | [`CVE-2026-52908`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012626) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:2216785bc6addd11…` |
| `2026-12-23 23:57Z` | [`CVE-2026-53230`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012627) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:105b8cb98b34aca9…` |
| `2026-12-23 23:57Z` | [`CVE-2026-46203`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012628) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:0d39747458d777ee…` |
| `2026-12-23 23:57Z` | [`CVE-2026-52913`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012629) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:4de7e795a596a79a…` |
| `2026-12-23 23:57Z` | [`CVE-2026-52927`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012630) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:0f6f823fbac5956a…` |
| `2026-12-23 23:57Z` | [`CVE-2026-53354`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012631) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6f11fa668c420bdd…` |
| `2026-12-23 23:57Z` | [`CVE-2026-52939`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012632) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:72623f54f9d7cb70…` |
| `2026-12-23 23:57Z` | [`CVE-2026-53345`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012633) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:3a97e2097380ba76…` |
| `2026-12-23 23:57Z` | [`CVE-2026-53347`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012634) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:9173633a217a72f5…` |
| `2026-12-23 23:11Z` | [`CVE-2026-53132`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003063) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:d1a17f1c88e5f0e9…` |
| `2026-12-23 23:11Z` | [`CVE-2026-53133`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003064) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:6d924d784505a142…` |
| `2026-12-23 23:11Z` | [`CVE-2026-53135`](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00003066) | `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `kernel` | `1/1` | `sha256:34dc230517f96821…` |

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
| `2026-12-27` | 107 | **0** | 0 | `·` |
| `2026-12-26` | 30 | **0** | 0 | `·` |
| `2026-12-25` | 6 | **0** | 0 | `·` |
| `2026-12-24` | 20 | **13** | 0 | `█████` |
| `2026-12-23` | 1,118 | **1,138** | 16 | `██████████████` |
| `2026-12-22` | 140 | **89** | 36 | `█████████` |
| `2026-12-21` | 184 | **17** | 16 | `██████` |
| `2026-12-20` | 204 | **17** | 57 | `██████` |
| `2026-12-19` | 18 | **35** | 11 | `███████` |
| `2026-12-18` | 581 | **74** | 15 | `█████████` |
| `2026-12-17` | 459 | **2,754** | 1,386 | `████████████████` |
| `2026-12-16` | 584 | **542** | 713 | `█████████████` |
| `2026-12-15` | 623 | **345** | 24 | `████████████` |
| `2026-12-14` | 390 | **78** | 1 | `█████████` |

### Top Implemented Remediation Rule Families (Last 30 Days)

| Remediation Rule Family | Technology | Lab-Verified (30d) | Latest Verification (UTC) |
| :--- | :--- | ---: | :--- |
| `EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE` | `linux-kernel` | **7,846** | `2026-12-24 17:09Z` |
| `EXPR-CHROMIUM-PACKAGE-UPGRADE` | `chromium` | **4,263** | `2026-12-20 14:22Z` |
| `EXPR-FIREFOX-ESR-PACKAGE-UPGRADE` | `firefox-esr` | **876** | `2026-12-17 23:37Z` |
| `EXPR-MYSQL-MARIADB-GUARD` | `mysql / mariadb` | **307** | `2026-12-17 22:49Z` |
| `EXPR-IMAGEMAGICK-PACKAGE-UPGRADE` | `imagemagick` | **281** | `2026-12-17 23:28Z` |
| `EXPR-FFMPEG-PACKAGE-UPGRADE` | `ffmpeg` | **281** | `2026-12-21 11:11Z` |
| `EXPR-OPENJDK-PACKAGE-UPGRADE` | `openjdk` | **132** | `2026-12-17 22:58Z` |
| `EXPR-NODEJS-PACKAGE-UPGRADE` | `nodejs` | **127** | `2026-12-19 05:22Z` |
| `EXPR-WIRESHARK-PACKAGE-UPGRADE` | `wireshark` | **117** | `2026-12-13 21:25Z` |
| `EXPR-POSTGRESQL-PACKAGE-UPGRADE` | `postgresql` | **115** | `2026-12-23 05:37Z` |
| `EXPR-GSTREAMER1-0-PLUGINS-BAD-PACKAGE-UPGRADE` | `gstreamer1-0-plugins-bad` | **95** | `2026-12-17 23:02Z` |
| `EXPR-APACHE-HTTPD-HARDENING` | `apache-httpd` | **94** | `2026-12-14 00:34Z` |
| `EXPR-OPENSSL-CRYPTO-POLICY` | `openssl` | **89** | `2026-12-17 23:28Z` |
| `EXPR-WEBKIT2GTK-PACKAGE-UPGRADE` | `webkit2gtk` | **81** | `2026-12-17 06:40Z` |
| `EXPR-THUNDERBIRD-PACKAGE-UPGRADE` | `thunderbird` | **77** | `2026-12-17 22:04Z` |

---

## 6. Multi-OS Validation Lab Matrix

Pending Vantage FBOMs are tested across isolated Linux distribution sandboxes, pinned unpatched point-release baselines (ephemeral `--rm` containers for package upgrades), a full-kernel Ubuntu 22.04.0 GA VM, and 4 supported Microsoft Windows Server Proxmox VE KVM VMs (2016, 2019, 2022, and 2025 — IIS + ASP.NET + WUA COM) with deterministic snapshot reversion (plus the 4 vetted Linux distributions verified independently via GitHub Actions 9-Gate CI):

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
| `vm-hyperv-ubuntu-2204-ga` | Ubuntu 22.04.0 GA (Proxmox VE KVM Full Kernel 5.15.0-25 Vulnerable Baseline) | `apt` | Vulnerable Baseline (Pinned Point-Release / Full-Kernel Linux VM) |
| `exultia-ws2025` | Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2022` | Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2019` | Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |
| `exultia-ws2016` | Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline) | `wua-com` | Windows Server Vulnerable Baseline (IIS + ASP.NET + WUA COM) |

---

## 7. Live Sanitized Lab Execution Log Excerpts

Real, redacted execution logs captured directly from Exultia's continuous multi-OS lab. Internal network addresses and host paths are stripped automatically before publication.

<details open>
<summary><strong>5-Step Reversible Runtime Guard (Exposed -> Mitigated -> Rolled Back)</strong> — <code>CVE-2026-88821</code> (<code>EXPR-MEMCACHED-ZERO-DAY-ISOLATION</code>, verified <code>2026-12-23 11:56Z</code>)</summary>

- **Advisory:** `CVE-2026-88821` — CVE-2026-88821: In Eclipse Grizzly Memcached versions Vulnerability (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94012152](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012152) | **SHA-256:** `sha256:409feffe05065ff84f4bea750…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-88821`](https://exultia.tech/cve/cve-2026-88821)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `4 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:1:0:0:0:1     |   1347ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 1347ms
[PASSED] vm-debian-12-pinned       | GATE:1:0:0:0:1     |    715ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 715ms
[PASSED] vm-ubuntu-2204-pinned     | GATE:1:0:0:0:1     |    609ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 609ms
[PASSED] vm-almalinux-90-pinned    | GATE:1:0:0:0:1     |    726ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 726ms
[PASSED] vm-alpine-321-pinned      | GATE:1:0:0:0:1     |    600ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) 5-step gate GATE:1:0:0:0:1 passed in 600ms
[PASSED] vm-ubuntu                 | GATE:1:0:0:0:1     |    750ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) 5-step gate GATE:1:0:0:0:1 passed in 750ms
[PASSED] vm-debian                 | GATE:1:0:0:0:1     |    796ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) 5-step gate GATE:1:0:0:0:1 passed in 796ms
[PASSED] vm-rocky                  | GATE:1:0:0:0:1     |    867ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) 5-step gate GATE:1:0:0:0:1 passed in 867ms
[PASSED] vm-alpine                 | GATE:1:0:0:0:1     |    661ms | [vm-alpine] (Alpine Linux v3.20) 5-step gate GATE:1:0:0:0:1 passed in 661ms
[PASSED] vm-suse                   | GATE:1:0:0:0:1     |    877ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) 5-step gate GATE:1:0:0:0:1 passed in 877ms
[PASSED] vm-arch                   | GATE:1:0:0:0:1     |    784ms | [vm-arch] (Arch Linux Rolling) 5-step gate GATE:1:0:0:0:1 passed in 784ms
[PASSED] vm-ubuntu-2204            | GATE:1:0:0:0:1     |    675ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) 5-step gate GATE:1:0:0:0:1 passed in 675ms
```

</details>

<details>
<summary><strong>Windows Server 2016 -> 2025 Deterministic Runtime Mitigation (4/4 Supported Fleet)</strong> — <code>CVE-2024-38063</code> (<code>EXPR-WINDOWS-TCPIP-IPV6-MITIGATION</code>, verified <code>2026-12-13 21:10Z</code>)</summary>

- **Advisory:** `CVE-2024-38063` — Windows TCP/IP Stack IPv6 Packet Processing Remote Code Execution (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2024-08-00000001](https://exultia.tech/api/fbom?id=FBOM-UVI-2024-08-00000001) | **SHA-256:** `sha256:8c9c39552e2df2540ed45403d…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2024-38063`](https://exultia.tech/cve/cve-2024-38063)
- **Sandbox Verdict:** `4 PASSED` · `0 FAILED` · `24 N/A`

```text
[PASSED] exultia-ws2025            | GATE:1:0:0:0:1     |  16356ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 16356ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2022            | GATE:1:0:0:0:1     |  12426ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 12426ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2019            | GATE:1:0:0:0:1     |   9893ms | [exultia-ws2019] (Windows Server 2019 Datacenter (Build 17763 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 9893ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[PASSED] exultia-ws2016            | GATE:1:0:0:0:1     |  10674ms | [exultia-ws2016] (Windows Server 2016 Datacenter (Build 14393 IIS + ASP.NET 4.5 Baseline)) PS-AST OK; 5-step Windows gate GATE:1:0:0:0:1 passed in 10674ms; APPLIED_WINDOWS_IPV6_GUARD | verify=VERIFIED_WINDOWS_IPV6_GUARD | rb=ROLLED_BACK_WINDOWS_IPV6_GUARD
[N/A   ] vm-hyperv-ubuntu-2204-ga  | N/A                |      0ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on ubuntu.
[N/A   ] vm-debian-12-pinned       | N/A                |      0ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) N/A — Fix (windows) is NOT_APPLICABLE on debian.
```

</details>

<details>
<summary><strong>Native OS Package & Crypto Policy Verification</strong> — <code>CVE-2026-148716</code> (<code>EXPR-GLIBC-PACKAGE-UPGRADE</code>, verified <code>2026-12-24 01:13Z</code>)</summary>

- **Advisory:** `CVE-2026-148716` — USN-9923-1: GNU C Library vulnerabilities (`MEDIUM`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-94012663](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-94012663) | **SHA-256:** `sha256:faa38ffd095d7a189316797c0…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-148716`](https://exultia.tech/cve/cve-2026-148716)
- **Sandbox Verdict:** `24 PASSED` · `0 FAILED` · `4 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:0:0     |  33822ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: libc-bin 2.35-0ubuntu3 -> 2.35-0ubuntu3.20, libc6 2.35-0ubuntu3 -> 2.35-0ubuntu3.20 | sh -n OK; package check/upgrade verified in 33822ms (GATE:0:0:...
[PASSED] vm-debian-12-pinned       | GATE:0:0:0:0:0     |  19650ms | [vm-debian-12-pinned] (Debian 12.0 Bookworm (Pinned 2023-06-12 Vulnerable Baseline)) UPGRADED: libc-bin 2.36-9 -> 2.36-9+deb12u15, libc6 2.36-9 -> 2.36-9+deb12u15 | sh -n OK; package check/upgrade verified in 19650ms (GATE:0:0:0:0:0); Reading package lists....
[PASSED] vm-ubuntu-2204-pinned     | GATE:0:0:0:0:0     |  19999ms | [vm-ubuntu-2204-pinned] (Ubuntu 22.04.1 LTS Jammy (Pinned GA Vulnerable Baseline)) UPGRADED: libc-bin 2.35-0ubuntu3.1 -> 2.35-0ubuntu3.20, libc6 2.35-0ubuntu3.1 -> 2.35-0ubuntu3.20 | sh -n OK; package check/upgrade verified in 19999ms (GATE:0:0:0:0:0); Read...
[PASSED] vm-almalinux-90-pinned    | GATE:0:0:0:0:0     |  19710ms | [vm-almalinux-90-pinned] (AlmaLinux 9.0 EL9 (Pinned GA Vulnerable Baseline)) UPGRADED: glibc 2.34-28.el9_0.2 -> 2.34-290.el9_9.3, glibc-common 2.34-28.el9_0.2 -> 2.34-290.el9_9.3 | sh -n OK; package check/upgrade verified in 19710ms (GATE:0:0:0:0:0); AlmaLi...
[PASSED] vm-alpine-321-pinned      | GATE:0:0:0:0:0     |   5337ms | [vm-alpine-321-pinned] (Alpine Linux 3.21.0 (Pinned Vulnerable Baseline)) UPGRADED: musl 1.2.5-r8 -> 1.2.5-r12 | sh -n OK; package check/upgrade verified in 5337ms (GATE:0:0:0:0:0); fetch https://dl-cdn.alpinelinux.org/alpine/v3.21/main/x86_64/APKINDEX.tar....
[PASSED] vm-ubuntu                 | GATE:0:0:0:0:0     |  16397ms | [vm-ubuntu] (Ubuntu 24.04.5 LTS (Noble Numbat)) UPGRADED: libc-bin 2.39-0ubuntu8.13 -> 2.39-0ubuntu8.14, libc6 2.39-0ubuntu8.13 -> 2.39-0ubuntu8.14 | sh -n OK; package check/upgrade verified in 16397ms (GATE:0:0:0:0:0); Reading package lists... Building dep...
[PASSED] vm-debian                 | GATE:0:0:0:0:0     |   5510ms | [vm-debian] (Debian GNU/Linux 12 (Bookworm)) sh -n OK; package check/upgrade verified in 5510ms (GATE:0:0:0:0:0); Reading package lists... Building dependency tree... Reading state information... libc6 is already the newest version (2.36-9+deb12u15). lib
[PASSED] vm-rocky                  | GATE:0:0:0:0:0     |  19516ms | [vm-rocky] (Rocky Linux 9.4 / RHEL 9 (Blue Onyx)) sh -n OK; package check/upgrade verified in 19516ms (GATE:0:0:0:0:0); Rocky Linux 9 - BaseOS 11 kB/s | 4.3 kB 00:00 Rocky Linux 9 - BaseOS 13 MB/s |
[PASSED] vm-alpine                 | GATE:0:0:0:0:0     |   7758ms | [vm-alpine] (Alpine Linux v3.20) sh -n OK; package check/upgrade verified in 7758ms (GATE:0:0:0:0:0); fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/main/x86_64/APKINDEX.tar.gz fetch https://dl-cdn.alpinelinux.org/alpine/v3.20/community/x8
[PASSED] vm-suse                   | GATE:0:0:0:0:0     |  18213ms | [vm-suse] (SUSE Linux Enterprise / openSUSE Leap 15.6) sh -n OK; package check/upgrade verified in 18213ms (GATE:0:0:0:0:0); Loading repository data... Warning: Repository 'Update repository of openSUSE Backports' metadata expired since 2026-07-10 11:19:15...
[PASSED] vm-arch                   | GATE:0:0:0:0:0     |   4129ms | [vm-arch] (Arch Linux Rolling) sh -n OK; package check/upgrade verified in 4129ms (GATE:0:0:0:0:0); :: Synchronizing package databases... core downloading... extra downloading... warning: glibc-2.44+r95+ga19add984c22-1 is up to date -- re
[PASSED] vm-ubuntu-2204            | GATE:0:0:0:0:0     |  21211ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) UPGRADED: libc-bin 2.35-0ubuntu3.19 -> 2.35-0ubuntu3.20, libc6 2.35-0ubuntu3.19 -> 2.35-0ubuntu3.20 | sh -n OK; package check/upgrade verified in 21211ms (GATE:0:0:0:0:0); Reading package lists... Buildi...
```

</details>

<details>
<summary><strong>Linux Kernel Remediation Verification Across Distro Fleet</strong> — <code>CVE-2023-52879</code> (<code>EXPR-KERNEL-VENDOR-PACKAGE-UPGRADE</code>, verified <code>2026-12-24 17:09Z</code>)</summary>

- **Advisory:** `CVE-2023-52879` — USN-9905-1: Linux kernel (Xilinx) vulnerabilities (`HIGH`)
- **Live Proof JSON:** [FBOM-UVI-2026-12-00000496](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-12-00000496) | **SHA-256:** `sha256:7b2fb01a944720da0cd1c8bca…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2023-52879`](https://exultia.tech/cve/cve-2023-52879)
- **Sandbox Verdict:** `1 PASSED` · `0 FAILED` · `27 N/A`

```text
[PASSED] vm-hyperv-ubuntu-2204-ga  | GATE:0:0:0:2:0     |  75399ms | [vm-hyperv-ubuntu-2204-ga] (Ubuntu 22.04.0 GA (Hyper-V Full Kernel 5.15.0-25 Vulnerable Baseline)) UPGRADED: linux-image-generic 5.15.0.25.27 -> 5.15.0.217.182, linux-libc-dev 5.15.0-25.25 -> 5.15.0-217.227 | sh -n OK; package check/upgrade verified in 7539...
[N/A   ] exultia-ws2025            | N/A                |      0ms | [exultia-ws2025] (Windows Server 2025 Datacenter (Build 26100 IIS + ASP.NET Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
[N/A   ] exultia-ws2022            | N/A                |      0ms | [exultia-ws2022] (Windows Server 2022 Datacenter (Build 20348 IIS + ASP.NET 4.8 Baseline)) N/A — Fix (kernel) is NOT_APPLICABLE on Windows.
```

</details>

<details>
<summary><strong>Fail-Closed Abstention (Refused to Mutate Without Verified Mitigation)</strong> — <code>CVE-2026-106069</code> (<code>ABSTAIN-UNSUPPORTED-GENERIC</code>, verified <code>2026-12-21 05:22Z</code>)</summary>

- **Advisory:** `CVE-2026-106069` — Waiting on a Node.js Upgrade? Build a Stopgap with the Controls You Own (`CRITICAL`)
- **Live Proof JSON:** [FBOM-UVI-2026-10-00000007](https://exultia.tech/api/fbom?id=FBOM-UVI-2026-10-00000007) | **SHA-256:** `sha256:e71375632bcac0ec3d8abbe37…` | **Interactive Proof Matrix:** [`exultia.tech/cve/cve-2026-106069`](https://exultia.tech/cve/cve-2026-106069)
- **Sandbox Verdict:** `0 PASSED` · `24 FAILED` · `4 N/A`

```text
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
[FAILED] vm-ubuntu-2204            | ABSTAINED          |      0ms | [vm-ubuntu-2204] (Ubuntu 22.04 LTS (Jammy Jellyfish)) INSUFFICIENT_EVIDENCE: Abstained from generic synthesis.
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

# 4. Independently verify all committed signed lab proof artifacts offline (Ed25519 + SHA-256 + Before/After diffs)
python3 scripts/verify-lab-evidence.py --strict

# 5. Check the 115-scenario adversarial semantic validation corpus
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios, metrics}'
```

Want to run the full 9-Gate verification yourself on a disposable VM, container, or forked GitHub Actions workflow? See [`README.md`](README.md), [`EVALUATION.md`](EVALUATION.md), [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md), or [`MICROVM_LAB.md`](MICROVM_LAB.md).
