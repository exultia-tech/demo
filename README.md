# Exultia — Independent Zero-Trust Verification Suite

[![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)
[![Update Validation Lab Report](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/update-lab-report.yml)

An auditable, self-contained evaluation and verification harness for skeptical security and infrastructure engineers testing [Exultia](https://exultia.tech) across **4 vetted Linux distributions** (**Ubuntu 24.04**, **Debian 12**, **Rocky Linux 9 / RHEL**, **Alpine Linux 3.21**) plus **Windows Server (2016 / 2019 / 2022 / 2025 via native PE32+ `exultia.exe` & `install.ps1`)**.

Rather than asking you to trust a vendor dashboard or canned output, every check runs against live `https://exultia.tech` feeds and verifies results using independent OS tools (`python3-cryptography`, `sha256sum`, `sshd -T`, `nft`, `dpkg-query` / `rpm` / `apk`, `sysctl`, and on Windows Server: `WebAdministration`, `Get-HotFix`, and `Microsoft.Update.Session` COM).

> **Unified GitHub Actions Proof Hub (All Live CI Proofs in One Repository):** Every automated proof across the Exultia source-available ecosystem runs here in [**`exultia-tech/demo/actions`**](https://github.com/exultia-tech/demo/actions) rather than splitting CI workflows across repositories:
> 1. **SLSA Build Level 2 DSSE Release Attestations:** Zero-Exultia verification (`scripts/verify-release-attestation.py --platform all`) of live Root-delegated Ed25519 signatures and `SHA256SUMS.txt` for both Linux (`exultia`) and Windows Server (`exultia.exe`).
> 2. **Reproducible From-Source Build & Behavioral Proofs:** Clones the public `Elastic-2.0` (Elastic License 2.0) daemon repositories ([`exultia-tech/linux`](https://github.com/exultia-tech/linux) and [`exultia-tech/windows`](https://github.com/exultia-tech/windows)) on Ubuntu 24.04 and Windows Server 2022 runners, compiles twice deterministically to verify identical SHA-256 outputs, and runs behavioral self-tests (`test --behavioral --json`).
> 3. **4-Distro 9-Gate Black-Box Verification:** Live end-to-end exploit guard, native package upgrade, 78-control Linux drift (Windows is audit-only / manual GPO), abstention, and SHA-256 rollback verification across **Ubuntu 24.04**, **Debian 12**, **Rocky Linux 9**, and **Alpine Linux 3.21**.
> 4. **Continuous Multi-OS Validation Lab Report & Tangible Proof Artifacts:** Auto-updated [**`LAB_VALIDATION_REPORT.md`**](LAB_VALIDATION_REPORT.md), [**`lab-reports/evidence/`**](lab-reports/evidence/README.md) (committed Root-delegated Ed25519-signed `FBOM-1.0` JSON bundles + `BEFORE → AFTER` package & runtime state diff transcripts, verifiable offline via `python3 scripts/verify-lab-evidence.py --strict`), and [**`lab-reports/`**](lab-reports/README.md) archive refreshed every 6 hours from our **28-sandbox Linux & Windows Server lab** (24 Linux + 4 supported Windows Server generations `2016–2025`), alongside the [**Public CVE Catalog & FBOM-1.0 Proof Matrix**](https://exultia.tech/cve).
>
> **How Vantage Connects to the Exultia Daemon:** The [Vantage Intelligence Feed](https://exultia.tech/vantage) tracks **28 active primary sources** (incl. upstream ThreatFeed snapshot, **40,000+ advisories**) with an **`All OS` / `Linux` / `Windows`** filter toggle (`?os=all|linux|windows` on `/api/threat-feed`), hides unsupported clutter in the web feed while keeping fail-closed abstentions inspectable via API/CLI, verifies every executable fix across our 28-sandbox Linux & Windows Server fleet into a signed **FBOM-1.0** record, and serves signed guidance to the local `exultia` / `exultia.exe` daemon — which applies only what matches your host's installed packages/roles inside rollback-safe health checks. Live vulnerable-baseline proof examples: [`CVE-2026-142748`](https://exultia.tech/cve/cve-2026-142748) (NemesIIS / Windows IIS + ASP.NET), [`CVE-2026-145705`](https://exultia.tech/cve/cve-2026-145705) (iis2bleed / Windows HTTP.sys), [`CVE-2019-0708`](https://exultia.tech/cve/cve-2019-0708) (BlueKeep / Windows RDP), [`CVE-2017-0144`](https://exultia.tech/cve/cve-2017-0144) (EternalBlue / Windows SMBv1), [`CVE-2024-38063`](https://exultia.tech/cve/cve-2024-38063) (Windows TCP/IP IPv6), [`CVE-2026-120665`](https://exultia.tech/cve/cve-2026-120665) (OpenSSL), [`CVE-2024-6409`](https://exultia.tech/cve/cve-2024-6409) (OpenSSH), [`CVE-2026-3783`](https://exultia.tech/cve/cve-2026-3783) (curl), and [`CVE-2026-141596`](https://exultia.tech/cve/cve-2026-141596) (Expat).
>
> **Full Exultia Platform Suite:** Alongside the Linux & Windows Server daemon and Vantage feed, Exultia includes [**PureIDE**](https://exultia.tech/products/pure-ide) (governed VS Code / VSCodium builds restricting marketplace extension deployment with live Vantage CVE vetting) and [**Exultia Coach**](https://exultia.tech/app/coach) (2,000 server-graded cybersecurity & live-CVE practice exam questions across 13 tracks).
>
> **Ready to test it yourself?** Start with **Stage 0** or **Stage 1** below, read the detailed walkthrough in [**`EVALUATION.md`**](EVALUATION.md), or use the copy-pasteable AI setup prompt in [**`AI_VALIDATION_GUIDE.md`**](AI_VALIDATION_GUIDE.md) along with the [**Exultia Wiki Evaluation Roadmap**](https://exultia.tech/wiki).
>
> **Demo Scope vs. Securing Real Systems:** Unauthenticated demo runs use `/api/demo/patches/feed` (a 30-day lagged historical feed that returns a **totally random limited subset** of up to 25 advisories per request, with Gate 9 remediating at most 10 randomly chosen items and always restoring the host afterward). The privileged host daemon itself is **source-available (`Elastic-2.0` / Elastic License 2.0)** and reproducibly built at [`exultia-tech/linux`](https://github.com/exultia-tech/linux) and [`exultia-tech/windows`](https://github.com/exultia-tech/windows). To protect systems with live advisories, sign up at [**exultia.tech/register**](https://exultia.tech/register) (**$0 Community** across unlimited hosts within **500 shared API calls/month**, **14-day free trial**, or **$100/mo flat Enterprise** [`$80/mo` billed annually at `$960/yr`] with unlimited hosts and burst-limited API syncs) and onboard your Personal Access Token (`exultia_pat_*`) via `sudo xul status --set operator_token="<YOUR_PAT>"` (or `EXULTIA_OPERATOR_KEY` for licensed CI verification).

---

## Choose Your Evaluation Stage (Stages 0 → 4)

| Stage | Time | Host Impact | Best For | Entrypoint |
| :--- | :--- | :--- | :--- | :--- |
| **Stage 0: Zero-Install Signature Audit** | ~30s | **None** (no root, no binary) | Auditing Ed25519 feed signatures, 1-byte tamper rejection & abstentions | `python3 verify-provenance.py` |
| **Stage 1: 60s Non-Destructive Host Check** | ~60s | Read-only dry-runs + optional `--cleanup` | Checking binary provenance, service, drift audit & attestation on a Linux host | `verify.sh --quick --cleanup` |
| **Stage 2: Independent 9-Gate Proof** | 2–5m | GitHub Actions, local container, or disposable VM (auto-restores) | Black-box proof across a random demo subset (up to 10 items) or full licensed catalog on all 4 distros | `./verify.sh --container all` / `sudo ./verify.sh --full` |
| **Stage 3: Corporate Network Pilot** | ~15m | Staging host behind egress proxy / custom CA | Testing `--proxy`, `--no-proxy`, `--ca-cert`, internal LLMs & telemetry boundaries | `verify.sh --proxy ... --ca-cert ...` |
| **Stage 4: Reading Results & Fleet Rollout** | Ongoing | Rings `0 → 1 → 2` + maintenance windows | Interpreting `VERIFICATION_SUMMARY.md` / `evidence/` & staging rollout | [`EVALUATION.md`](EVALUATION.md) |

---

## Stage 0 — Zero-Install Cryptographic & API Audit (~30s, No Root)

Inspect live feed cryptography and fail-closed safety guarantees from any workstation without installing any Exultia binary or requiring root:

```bash
# Run standalone zero-Exultia-code Ed25519 feed + 1-byte tamper + abstention check
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# Verify live Root-delegated Ed25519 SLSA Build Level 2 DSSE binary release attestations (Linux & Windows)
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-release-attestation.py
python3 verify-release-attestation.py --platform all

# Inspect Exultia's Ed25519 provenance public key, signed static mirror, 115-scenario corpus, live 28-sandbox lab report & 78-control drift baseline
curl -fsSL https://exultia.tech/api/provenance/key | jq .
curl -fsSL https://mirror.exultia.tech/manifest.json | jq '{generatedAt, snapshotSeq, verificationPolicy, feeds: (.feeds | keys), signed: (.signature != null)}'
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios}'
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'
curl -fsSL "https://exultia.tech/api/threat-feed?os=windows&limit=3" | jq '{os: .queryParameters.os, matched: .matchedAdvisoriesCount, sample: [.advisories[] | {uviId, cve: .cveList[0]}]}'
curl -fsSL "https://exultia.tech/api/fbom?id=CVE-2026-142748" | jq '.fbom | {fbomId, verificationOrigin, testedVms: (.labFleetResults | length)}'
curl -fsSL "https://exultia.tech/api/fbom?id=CVE-2026-120665" | jq '.fbom | {fbomId, verificationOrigin, testedVms: (.labFleetResults | length)}'
curl -fsSL https://exultia.tech/api/compliance/drift-baseline | jq '.summary'
```

**What this proves:**
- Every live Vantage feed item passes canonical SHA-256 + Ed25519 verification via OS `python3-cryptography`.
- Mutating a single byte of any feed digest fails verification immediately.
- Retired `/api/argent/feed` returns HTTP `410 Gone`.
- `CVE-2026-136158` (Valkey JSON) returns `ABSTAIN-*` fail-closed metadata instead of substituting an unrelated OS package such as `redis-server`.

---

## Stage 1 — 60-Second Non-Destructive Host Check (`verify.sh --quick`)

Runs safely on any fresh **Ubuntu 24.04**, **Debian 12**, **Rocky Linux 9 / RHEL**, or **Alpine Linux 3.21** host using only `curl` and `ca-certificates`:

```bash
# Install, run 7 safe checks (provenance + Vantage search + dry-runs + attestation):
curl -fsSL https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | sudo sh

# Same 7 checks, then automatically uninstall Exultia binary, config, state & service:
curl -fsSL https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | sudo sh -s -- --cleanup

# Remove Exultia later without running checks:
curl -fsSL https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | sudo sh -s -- --uninstall
```

**The 7 non-destructive checks in `--quick`:**
1. Fail-closed binary install (`0700 root:root` `/usr/local/bin/exultia` + `xul` symlink) with release SHA-256 and Ed25519 SLSA Build Level 2 DSSE provenance verification.
2. Daemon service (`systemd` or `OpenRC`) and `0600` `/etc/exultia/exultia.conf` validation.
3. Live Vantage feed query (`exultia search openssl`) including `[UNSUPPORTED]` / `[INSUFFICIENT_EVIDENCE]` abstentions.
4. Read-only SOX/PCI & 78-control Industry-Standard (`STD-001`..`STD-078`) configuration drift audits (`exultia drift audit --json` & `--compliance-mode industry_standard --full-report`).
5. Vendor-native OS update dry-run (`exultia patch --vendor --dry-run`).
6. Live daemon sync & single-cycle dry-run (`exultia sync --dry-run` & `exultia run --once --dry-run`).
7. Hash-chained `remediation_eventlog.jsonl` & Ed25519 host attestation verification (`exultia attest --json`).

<details>
<summary>Prefer not to pipe a script to <code>sh</code>? Expand for the manual copy-paste commands</summary>

```bash
# 1. Install from live exultia.tech (verifies tarball SHA-256 + Ed25519 SLSA L2 provenance)
curl -fsSL https://exultia.tech/install.sh | sudo sh

# 2. Check binary permissions, version, config, and active daemon/service
sudo ls -la /usr/local/bin/exultia /usr/local/bin/xul /etc/exultia/exultia.conf
sudo exultia --version
sudo exultia status --json
systemctl status exultia --no-pager 2>/dev/null || rc-service exultia status 2>/dev/null || pgrep -af exultia

# 3. Query the live Vantage feed and inspect [UNSUPPORTED] / [INSUFFICIENT_EVIDENCE] abstentions
sudo exultia search openssl | head -n 30

# 4. (Optional, requires openssh-server) Test live CVE-2024-6387 mitigation & atomic rollback
sudo sshd -T 2>/dev/null | grep -i logingracetime
sudo exultia patch --cve CVE-2024-6387
sudo sshd -T 2>/dev/null | grep -i logingracetime
sudo exultia rollback CVE-2024-6387

# 5. Read-only configuration drift audits (SOX/PCI + 78-control Industry-Standard baseline)
sudo exultia drift audit --json
sudo exultia drift audit --compliance-mode industry_standard --full-report --json | jq 'length'

# 6. Live vendor-native dry-run, daemon sync dry-run, and single-cycle dry-run
sudo exultia patch --vendor --dry-run
sudo exultia sync --dry-run
sudo exultia run --once --dry-run

# 7. Verify hash-chained event log & Ed25519 host attestation
sudo exultia attest --json

# 8. Optional clean uninstall
sudo systemctl disable --now exultia 2>/dev/null || sudo rc-service exultia stop 2>/dev/null || true
sudo pkill -f "/usr/local/bin/exultia" 2>/dev/null || true
sudo rm -rf /usr/local/bin/exultia /usr/local/bin/xul /etc/exultia /var/lib/exultia /var/log/exultia /etc/systemd/system/exultia.service /etc/init.d/exultia
sudo systemctl daemon-reload 2>/dev/null || true
```

</details>

---

### Windows Server Quick Start (`exultia.exe` + External Ed25519 `install.ps1`)

On **Windows Server 2016, 2019, 2022, or 2025** (Administrator PowerShell), `install.ps1` downloads the native PE32+ `exultia.exe` binary, verifies its SHA-256 and **Ed25519 DSSE provenance** via pure managed C# *before executing the binary*, locks ACLs to `SYSTEM` + `Administrators`, and registers a 4-hour (`PT240M`) `ExultiaPatchDaemon` Scheduled Task:

```powershell
# 1. Install native exultia.exe (external Ed25519 DSSE verification pre-execution)
irm https://exultia.tech/install.ps1 | iex

# 2. Verify host inventory & preview/apply NemesIIS (CVE-2026-142748) or iis2bleed (CVE-2026-145705)
exultia status --json
exultia patch --cve CVE-2026-142748 --os windows-server --dry-run
exultia patch --cve CVE-2026-142748 --os windows-server
exultia rollback CVE-2026-142748
```

---

## Stage 2 — Independent 9-Gate Black-Box Proof (All 4 Distros)

### Path 2A: Zero-Server Cloud Proof (GitHub Actions — All 4 Distros)

Test Exultia on GitHub-hosted runners with zero local infrastructure:

1. Click **Fork** on [`exultia-tech/demo`](https://github.com/exultia-tech/demo).
2. Open your fork's **Actions** tab and enable workflows if prompted.
3. Select **Independent Exultia Verification Suite** → **Run workflow**.

The workflow tests **Ubuntu 24.04**, **Debian 12**, **Rocky Linux 9**, and **Alpine Linux 3.21** across all **9 gates** and uploads plain-English summaries (`VERIFICATION_SUMMARY.md`) alongside raw JSON/CLI evidence artifacts (`exultia-verification-evidence` and `exultia-verification-evidence-<distro>`).

> *(Optional)* Leave `EXULTIA_OPERATOR_KEY` unset to verify public Vantage endpoints, or add a scoped Personal Access Token (`exultia_pat_...` from `https://exultia.tech/account?tab=tokens`) as an Actions repository secret named `EXULTIA_OPERATOR_KEY`.

### Path 2B: Local Docker/Podman Containers (Zero Host OS Changes)

```bash
git clone --depth=1 https://github.com/exultia-tech/demo.git && cd demo

# Pick a single distro (ubuntu, debian, rocky, alpine) or run all 4:
./verify.sh --container ubuntu
./verify.sh --container all
```

### Path 2C: Full 9-Gate Stress Test on a Disposable Linux VM

> **Safety Note:** Gates 3, 4, 7, and 9 intentionally inject and restore live `sshd`, kernel `nftables`, and `/proc/sys` `sysctl` misconfigurations plus package downgrades to prove real remediation. Run `--full` only on a disposable test VM (SSH key access is preserved and backups restore automatically on exit). Need to spin up a multi-distro disposable fleet with offline baseline snapshots and soak telemetry? See the [**Ephemeral MicroVM Testing & Soak Lab Appendix (`MICROVM_LAB.md`)**](MICROVM_LAB.md).

```bash
git clone --depth=1 https://github.com/exultia-tech/demo.git && cd demo
sudo ./verify.sh --full

# Run a single gate (e.g. Gate 1 read-only or Gate 9 with reproducible seed/count — requires EXULTIA_OPERATOR_KEY for >10 / --seed):
sudo ./verify.sh --full --gate 1
sudo EXULTIA_OPERATOR_KEY="exultia_pat_..." COMPROMISE_SAMPLE_COUNT=50 COMPROMISE_SEED=42 bash scripts/verify-exultia.sh --gate 9

# Interactive Compromise Mode (break disposable VM first, inspect EXPOSED scorecard, fix manually):
# (Unauthenticated runs automatically cap at 10 random items; set EXULTIA_OPERATOR_KEY for up to 250)
sudo EXULTIA_OPERATOR_KEY="exultia_pat_..." python3 scripts/verify-compromise-250.py --count 250 --confirm-test-host --keep-compromised
sudo exultia drift fix && sudo exultia patch --all --force --feed-url file:///tmp/exultia-compromise-250-feed.json --os all
```

---

## Stage 3 — Corporate Proxy, Custom Root CA & Privacy-Safe Pilot

For proxied corporate egress or TLS-inspecting internal CAs, pass `--proxy`, `--no-proxy`, and `--ca-cert` (PEM, DER, or cert directory — merged atop system CAs while keeping TLS verification and hostname checking active):

```bash
# Quick check or full install behind a corporate proxy and custom root CA:
curl -fsSL --proxy http://proxy.corp.internal:3128 --cacert /etc/ssl/certs/corp-root.pem \
  https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | \
  sudo sh -s -- --proxy http://proxy.corp.internal:3128 \
    --no-proxy "localhost,127.0.0.1,.corp.internal" \
    --ca-cert /etc/ssl/certs/corp-root.pem
```

- **Linux Persistence:** `install.sh` writes settings automatically to `/etc/exultia/exultia.conf` (`[network]`: `proxy`, `no_proxy`, `ca_bundle`) and `/etc/exultia/env` (`0600`, loaded via `EnvironmentFile=-/etc/exultia/env` in `systemd` and sourced in OpenRC).
- **CLI Overrides:** Every `exultia` / `xul` invocation supports `--proxy`, `--no-proxy`, and `--ca-cert` (`--ca-bundle` / `--cacert`).
- **Self-Healing Governance & Privacy:** `[neural_self_heal]` supports `ai_self_heal_mode = off | manual | auto` and internal OpenAI-compatible/Ollama/vLLM/LiteLLM endpoints (`ai_endpoint_url`). Local `/var/lib/exultia/audit.jsonl` (`0600`) records every outcome (`SKIPPED_OFF`, `SKIPPED_MANUAL`, `DECLINED`, `FAILED`, repaired); hosted relay telemetry retains only narrow allowlisted structural fields (30-day retention; zero IPs, user IDs, paths, raw commands, or stderr). See [`EVALUATION.md`](EVALUATION.md#stage-3--corporate-network-pilot) for full details.

---

## Stage 4 — Interpreting Your Evidence Bundle & Moving to Production

After any 9-gate run, inspect:
- `evidence/VERIFICATION_SUMMARY.md` — Plain-English summary of each gate, host counts, and abstentions.
- `evidence/gate1_provenance.json` through `evidence/gate9_compromise_250.json` — Raw per-gate JSON and before/after OS probe outputs.

**Key honest evaluation guarantees:**
- **Host-Relevant Pre-Filtering in Gate 9 (No `N/A` Padding):** Gate 9 pre-filters the Vantage feed to controls and packages actually present on that host, then samples up to `COMPROMISE_SAMPLE_COUNT` items (`<= 10` unauthenticated demo items; up to `250` with `EXULTIA_OPERATOR_KEY`), verifies **100% of sampled Ed25519 signatures**, and **fails the gate** if any sampled item produces `NOT_APPLICABLE`, `UNSUPPORTED`, `PENDING_REBOOT`, or `unpinnedFalseVerified` (abstentions and kernel reboots are verified explicitly in Gates 1, 6, and 8).
- **Attestation Scope:** Software SHA-256 hash-chained `remediation_eventlog.jsonl` + Ed25519 host key works across all Linux hosts and containers; hardware TPM 2.0 PCR 16 extension (`tpm_pcr_extend = true`) is opt-in where hardware TPM 2.0 exists.

When ready for **Stage 4 (Rings 0 → 1 → 2 Fleet Rollout)**, see [`EVALUATION.md`](EVALUATION.md#stage-4--interpreting-evidence--moving-to-production) and the [Exultia User Guide](https://exultia.tech/wiki).

---

## What the Full 9-Gate Suite Independently Proves

| Gate | Claim Under Test | Exultia Action | Independent Proof (Non-Exultia Check) |
| :--- | :--- | :--- | :--- |
| **1** | Vantage feed is Ed25519-signed, resists fallback & retired `/api/argent/*` returns 410 | *(Pure zero-Exultia Python)* | Fetches `/api/provenance/key` & `/api/demo/patches/feed` (or `/api/patches/feed` with `EXULTIA_OPERATOR_KEY`), recomputes canonical SHA-256 + Ed25519 via OS `python3-cryptography`, rejects a 1-byte mutated digest, confirms retired `/api/argent/*` returns HTTP 410, and verifies `CVE-2026-136158` (Valkey JSON) carries `ABSTAIN-*` without `redis-server`. |
| **2** | Binary delivery verifies SHA-256 + SLSA L2 DSSE provenance | `install.sh` (`EXULTIA_REQUIRE_CHECKSUM=1`, `EXULTIA_REQUIRE_PROVENANCE=1`) | Asserts `/usr/local/bin/exultia` is `700 root:root` and its `sha256sum` matches `https://exultia.tech/downloads/exultia/SHA256SUMS.txt`. |
| **3** | Live Vantage hotfix remediation & deterministic rollback work across runtime guards | `exultia patch --cve <RANDOM_ID> --force` & `rollback` | Randomly samples a live reversible Vantage CVE runtime-guard advisory (`sshd`, `sysctl`, `nftables`, `modprobe` kernel-module guard) and verifies `EXPOSED -> FIXED -> RESTORED` via independent OS probes. |
| **4** | Live Vantage kernel network guard mitigates safely without breaking traffic | `exultia patch --cve CVE-2026-98432` & `rollback` | Inspects live `nft list table ip exultia_cve_2026_98432`, verifies normal TCP loopback handshake passes, and confirms table removal after rollback. |
| **5** | Daemon native OS vendor-update engine upgrades a real vulnerable package | `exultia patch --vendor` | Downgrades/prepares a real host package across distro package managers (`apt`/`dpkg-query`, `dnf`/`rpm`, `apk`) and proves vendor upgrade succeeds via native package queries. |
| **6** | Semantic gate fails closed instead of substituting wrong OS packages | `exultia patch --cve CVE-2026-136158` | Asserts non-zero exit code and confirms `redis-server` is **not** installed via `dpkg-query` / `rpm` / `apk`. |
| **7** | SOX/PCI & 78-control Industry-Standard drift detection & reconciliation (`AUTO`/`GATED`/`REVIEW`) | `exultia drift audit --json`, `drift fix`, & `--compliance-mode industry_standard` | Injects `PermitRootLogin yes`, `net.ipv4.tcp_syncookies = 0`, world-writable files (`STD-045` `AUTO`), gated SSH (`STD-034` `GATED` block vs `--approve-gated`), and broad sudo rules (`STD-031` `REVIEW_REQUIRED` non-mutation); audits all 78 `STD-001`..`STD-078` controls and verifies `sshd -T`/`sysctl`/`stat`. |
| **8** | Autonomous daemon dry-run, exploit/non-breakage gates & signed log | `exultia sync --dry-run`, `test --behavioral --json`, `attest --json` | Asserts all behavioral gates pass, hash-chained `remediation_eventlog` is intact, and host attestation carries an Ed25519 signature. |
| **9** | 250-item random live Vantage feed compromise, autonomous fix & clean restore | `exultia drift fix` & `patch --all --force` over 250 sampled items | Samples 250 live Vantage items (verifying Ed25519 on every item), injects real OS misconfigurations, proves every check is `EXPOSED` before and `FIXED` afterward via independent OS probes, confirms `unpinnedFalseVerified == []`, reconciles `audit.jsonl`, and restores baseline. |

---

## Repository Contents

- [`LAB_VALIDATION_REPORT.md`](LAB_VALIDATION_REPORT.md) — **Auto-updated Continuous Multi-OS Validation Lab Report** (live scorecard, recently disclosed CVEs tested & implemented, fail-closed abstentions, 14-day velocity, sanitized multi-OS lab execution logs, and independent spot-check commands) + daily rolling archive in [`lab-reports/`](lab-reports/README.md)
- [`EVALUATION.md`](EVALUATION.md) — Detailed evaluator walkthrough (Stages 0–4), Gate 9 honesty guide, corporate proxy/CA troubleshooting & Ring 0→1→2 rollout checklist
- [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md) — Copy-pasteable prompt for handing isolated validation container/VM setup to your AI assistant of choice
- [`MICROVM_LAB.md`](MICROVM_LAB.md) — Appendix guide for standing up an ephemeral multi-distro KVM/libvirt microVM lab with offline `baseline` snapshots, determinism fingerprinting, soak testing, and automated daily telemetry digests
- [`verify.sh`](verify.sh) — Single POSIX entrypoint supporting `--quick` (non-destructive 60s check), `--cleanup`, `--uninstall`, `--proxy`, `--no-proxy`, `--ca-cert`, `--full` (9-gate VM run), and `--container <ubuntu|debian|rocky|alpine|all>`
- [`scripts/verify-exultia.sh`](scripts/verify-exultia.sh) — Auditable 9-gate Bash verification runner across Ubuntu, Debian, Rocky/RHEL, and Alpine
- [`scripts/verify-provenance.py`](scripts/verify-provenance.py) — Standalone zero-Exultia-code Python 3 Ed25519 + canonical SHA-256 + tamper + abstention verifier (Gate 1)
- [`scripts/verify-release-attestation.py`](scripts/verify-release-attestation.py) — Standalone zero-Exultia-code verifier for Root-delegated Ed25519 SLSA Build Level 2 DSSE binary release attestations (`exultia` & `exultia.exe`)
- [`scripts/verify-gate3-vantage.py`](scripts/verify-gate3-vantage.py) — Random Vantage runtime-guard selector & `EXPOSED -> FIXED -> RESTORED` rollback verifier (Gate 3)
- [`scripts/verify-compromise-250.py`](scripts/verify-compromise-250.py) — 250-item random live-feed compromise injector, Exultia auto-fix trigger & before/after OS verifier (Gate 9)
- [`scripts/generate-plain-english-summary.py`](scripts/generate-plain-english-summary.py) — Generates human-readable verification summaries (`VERIFICATION_SUMMARY.md`) and GitHub step summaries
- [`scripts/generate-lab-report.py`](scripts/generate-lab-report.py) — Fetches strictly public, sanitized validation proofs from `exultia.tech/api/validation/lab-report` and renders `LAB_VALIDATION_REPORT.md` + `lab-reports/YYYY-MM-DD.md`
- [`.github/workflows/verify-exultia.yml`](.github/workflows/verify-exultia.yml) — Unified GitHub Actions proof workflow verifying SLSA L2 DSSE release attestations, reproducible source builds of `exultia-tech/linux` & `exultia-tech/windows`, and all 9 black-box gates across Ubuntu 24.04, Debian 12, Rocky 9, and Alpine 3.21
- [`.github/workflows/update-lab-report.yml`](.github/workflows/update-lab-report.yml) — Scheduled GitHub Actions workflow refreshing `LAB_VALIDATION_REPORT.md` and `lab-reports/` every 6 hours when new lab verifications land
- [`LICENSE`](LICENSE) — GNU GPLv3 (`GPL-3.0-or-later`)
- [`NOTICE`](NOTICE) — Copyright & GNU GPLv3 attribution

---

## License

Copyright (C) 2026 William Strika / Exultia Technologies, PBC

Licensed under the **GNU General Public License v3.0 or later (`GPL-3.0-or-later`)** — see [LICENSE](LICENSE) and [NOTICE](NOTICE).
