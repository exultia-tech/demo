# Exultia Step-by-Step Evaluation Guide (Stages 0 → 4)

This guide explains **exactly what each evaluation stage checks, what it modifies (or leaves untouched), how to interpret the results honestly, and how to progress from a safe read-only audit to a proxied corporate pilot and staged fleet rollout**.

- **Supported Vetted Linux Distributions:** Ubuntu 24.04, Debian 12, Rocky Linux 9 / RHEL, Alpine Linux 3.21
- **Supported Windows Server Targets:** Windows Server 2016, 2019, 2022, and 2025 (native PE32+ `exultia.exe` & external Ed25519-verified `install.ps1`), plus standalone PowerShell 2.0/4.0 compensating controls lab-tested back to EOL Windows Server 2008 R2 SP1 and 2012 R2
- **Live Continuous Validation Lab Report (No Lab Setup Required):** [`LAB_VALIDATION_REPORT.md`](LAB_VALIDATION_REPORT.md) ([daily archive](lab-reports/README.md)) *(30 active Linux & Windows Server sandboxes)*
- **Public CVE Catalog & FBOM-1.0 Proof Matrix:** [`https://exultia.tech/cve`](https://exultia.tech/cve) · [**Vantage Intelligence Feed (`All OS` / `Linux` / `Windows`)**](https://exultia.tech/app/uvi)
- **AI-Assisted Setup Prompt:** [`AI_VALIDATION_GUIDE.md`](AI_VALIDATION_GUIDE.md)
- **Live Platform Wiki:** [`https://exultia.tech/wiki`](https://exultia.tech/wiki)
- **Verification Harness Source:** [`https://github.com/exultia-tech/demo`](https://github.com/exultia-tech/demo)
- **Source-Available Host Daemon (`Elastic-2.0` / Elastic License 2.0):** [`https://github.com/exultia-tech/linux`](https://github.com/exultia-tech/linux) · [`https://github.com/exultia-tech/windows`](https://github.com/exultia-tech/windows)

---

## Quick Decision Matrix

| Stage | Goal | Privileges Needed | System Changes | Time |
| :--- | :--- | :--- | :--- | :--- |
| **Stage 0** | Prove live feed Ed25519 signatures, 1-byte tamper rejection & fail-closed abstentions | Unprivileged user | **None** (no install) | ~30s |
| **Stage 1** | Validate live binary install, service setup, dry-run patching & attestation on a real host | `sudo` / `root` | Dry-runs only; optional `--cleanup` removes everything | ~60s |
| **Stage 2** | Run full 9-gate black-box stress test across 250 random live Vantage items | GitHub Actions, Docker/Podman, or disposable VM `root` | Injects & auto-restores OS misconfigs / package downgrades inside test target | 2–5m |
| **Stage 3** | Pilot behind corporate proxy / TLS-inspecting custom root CA & verify self-heal privacy | `sudo` / `root` on staging host | Persists `[network]` + `/etc/exultia/env` (`0600`), tests `[neural_self_heal]` | ~15m |
| **Stage 4** | Interpret evidence bundle & promote across Rings `0 → 1 → 2` | Fleet ops / config mgmt | Controlled rollout with maintenance windows & snapshots | Ongoing |

---

## Stage 0 — Zero-Install Cryptographic & API Audit

Use Stage 0 if you want hard cryptographic evidence before installing any binary or running `sudo`:

```bash
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

curl -fsSL https://exultia.tech/api/provenance/key | jq .
curl -fsSL https://mirror.exultia.tech/manifest.json | jq '{generatedAt, snapshotSeq, verificationPolicy, feeds: (.feeds | keys)}'
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios}'
curl -fsSL https://exultia.tech/api/validation/lab-report | jq '.summary'
curl -fsSL "https://exultia.tech/api/threat-feed?os=windows&limit=3" | jq '{os: .queryParameters.os, matched: .matchedAdvisoriesCount}'
curl -fsSL "https://exultia.tech/api/fbom?id=CVE-2026-142748" | jq '.fbom | {fbomId, verificationOrigin, sandboxCount: (.labFleetResults | length)}'
curl -fsSL "https://exultia.tech/api/fbom?id=CVE-2026-120665" | jq '.fbom | {fbomId, verificationOrigin, sandboxCount: (.labFleetResults | length)}'
curl -fsSL https://exultia.tech/api/compliance/drift-baseline | jq '.summary'
```

**What this proves without Exultia code:**
1. Uses your OS `python3-cryptography` library and Exultia's public Ed25519 key (`/api/provenance/key`) to verify every item in `/api/demo/patches/feed` (or live `/api/patches/feed` when `EXULTIA_OPERATOR_KEY` is provided).
2. Flips 1 byte in a signed digest and confirms verification fails cleanly.
3. Confirms retired `/api/argent/feed` returns HTTP `410 Gone` so clients cannot fall back to unmaintained endpoints.
4. Confirms `CVE-2026-136158` (Valkey JSON) carries `ABSTAIN-*` metadata rather than substituting an unrelated OS package such as `redis-server`.
5. Shows live corpus pass status (`115/115` scenarios) at `/api/validation/corpus`.

---

## Stage 1 — 60-Second Non-Destructive Host Check (`verify.sh --quick`)

Run on any test or evaluation Linux machine (`curl` + `ca-certificates` only):

```bash
curl -fsSL https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | sudo sh -s -- --cleanup
```

*(Omit `--cleanup` to keep Exultia installed after the check, or run `verify.sh --uninstall` anytime to cleanly remove binaries, symlinks, `/etc/exultia`, `/var/lib/exultia`, `/var/log/exultia`, and the `systemd`/`OpenRC` service.)*

**Anatomy of all 7 `--quick` checks:**
1. **Fail-Closed Binary Install:** Runs `install.sh` with SHA-256 (`SHA256SUMS.txt`) and SLSA Build Level 2 DSSE Ed25519 attestation checks enabled, asserting `0700 root:root` permissions on `/usr/local/bin/exultia` and `/usr/local/bin/xul`.
2. **Service & Config Isolation:** Confirms `0600` `/etc/exultia/exultia.conf` and active `systemd` (`exultia.service`) or `OpenRC` daemon supervision.
3. **Live Vantage Feed & Abstentions:** Queries `exultia search openssl` and verifies fail-closed `[UNSUPPORTED]` / `[INSUFFICIENT_EVIDENCE]` markers remain transparent.
4. **Read-Only Drift Audits:** Executes `exultia drift audit --json` and `exultia drift audit --compliance-mode industry_standard --full-report --json` (all 78 canonical controls `STD-001`..`STD-078`) with zero mutations.
5. **Vendor-Native Dry-Run:** Executes `exultia patch --vendor --dry-run` (`apt`, `dnf`, or `apk`).
6. **Sync & Daemon Cycle Dry-Run:** Executes `exultia sync --dry-run` and `exultia run --once --dry-run`.
7. **Signed Event Log & Host Attestation:** Verifies hash-chained `/var/lib/exultia/remediation_eventlog.jsonl` and Ed25519 `exultia attest --json`.

### Windows Server Stage 1 Quick Check (`install.ps1` + `exultia.exe`)

On any test **Windows Server 2016, 2019, 2022, or 2025** host (Administrator PowerShell):

```powershell
# Verifies SHA-256 + Ed25519 DSSE provenance in managed C# before executing exultia.exe
irm https://exultia.tech/install.ps1 | iex
exultia status --json
exultia patch --cve CVE-2026-142748 --os windows-server --dry-run
```

*(For EOL **Windows Server 2008 R2 SP1** and **2012 R2**, copy the standalone PowerShell 2.0/4.0 compensating-control playbook directly from the CVE proof page, e.g. `https://exultia.tech/cve/cve-2026-142748`, without requiring `exultia.exe`.)*

---

## Stage 2 — Independent 9-Gate Black-Box Proof

Choose whichever execution environment fits your workflow:

1. **GitHub Actions (Zero Local Infra):** Fork [`exultia-tech/demo`](https://github.com/exultia-tech/demo) → **Actions** → **Independent Exultia Verification Suite** → **Run workflow**. Runs Gates 1–9 on Ubuntu 24.04, Debian 12, Rocky 9, and Alpine 3.21 runners and uploads `VERIFICATION_SUMMARY.md` + `evidence/` JSON artifacts.
2. **Docker / Podman Containers (Zero Host OS Changes):**
   ```bash
   git clone --depth=1 https://github.com/exultia-tech/demo.git && cd demo
   ./verify.sh --container all   # or ubuntu | debian | rocky | alpine
   ```
3. **Disposable Linux VM (Full Root Harness):** *(For setting up an automated multi-distro KVM/libvirt ephemeral microVM fleet with offline `baseline` snapshots and soak telemetry, see the [**`MICROVM_LAB.md` Appendix**](MICROVM_LAB.md).)*
   ```bash
   sudo ./verify.sh --full
   ```
   - **Targeted Gate:** `sudo ./verify.sh --full --gate 5` (or `--gate 1`..`9`)
   - **Reproducible Seed / Smaller Sample (requires `EXULTIA_OPERATOR_KEY` for `>10` items / custom `--seed`):** `sudo EXULTIA_OPERATOR_KEY="exultia_pat_..." COMPROMISE_SAMPLE_COUNT=50 COMPROMISE_SEED=42 bash scripts/verify-exultia.sh --gate 9`
   - **Interactive Inspection Mode (`EXULTIA_OPERATOR_KEY` unlocks up to 250; unauthenticated runs cap at 10 random items):**
     ```bash
     sudo EXULTIA_OPERATOR_KEY="exultia_pat_..." python3 scripts/verify-compromise-250.py --count 250 --confirm-test-host --keep-compromised
     # Inspect EXPOSED OS controls yourself, then trigger Exultia manually:
     sudo exultia drift fix && sudo exultia patch --all --force --feed-url file:///tmp/exultia-compromise-250-feed.json --os all
     ```
4. **AI-Assisted Image Setup:** Want an AI assistant (Claude Code, Codex, Cursor, Gemini CLI, etc.) to pre-flight corporate proxy/TLS settings and build clean disposable test images automatically? Copy the prompt in [**`AI_VALIDATION_GUIDE.md`**](AI_VALIDATION_GUIDE.md).

---

## Stage 3 — Corporate Network Pilot

### Outbound HTTP/HTTPS Proxy & Custom Corporate Root CA

If your evaluation host sits behind a corporate egress proxy or TLS inspection appliance:

```bash
curl -fsSL --proxy http://proxy.corp.internal:3128 --cacert /etc/ssl/certs/corp-root.pem \
  https://exultia.tech/install.sh | \
  sudo sh -s -- --proxy http://proxy.corp.internal:3128 \
    --no-proxy "localhost,127.0.0.1,.corp.internal" \
    --ca-cert /etc/ssl/certs/corp-root.pem
```

- **Supported CA formats:** PEM files, DER certificates, or OpenSSL hash certificate directories (`--ca-cert` / `--ca-bundle` / `--cacert`). Custom CAs are merged on top of the OS CA bundle while keeping `CERT_REQUIRED` and `check_hostname=True` strictly enabled.
- **Persistence:** `install.sh` writes `[network]` (`proxy`, `no_proxy`, `ca_bundle`) into `/etc/exultia/exultia.conf` (`0600`) and exports proxy/CA env vars into `/etc/exultia/env` (`0600`), automatically loaded by `systemd` (`EnvironmentFile=-/etc/exultia/env`) and OpenRC.
- **Self-Hosted Web Console:** Set `NODE_EXTRA_CA_CERTS=/path/to/corp-root.pem` in Next.js runtime env for outbound TLS requests.

### Self-Healing Governance & Privacy Verification

Configure `[neural_self_heal]` in `/etc/exultia/exultia.conf`:

- `ai_self_heal_mode = off`: Strictly deterministic local execution; zero outbound AI requests.
- `ai_self_heal_mode = manual` *(default)*: Interactive `[y/N]` prompt displaying the redacted payload before relay.
- `ai_self_heal_mode = auto`: Unattended redacted self-repair within allowed safety rules.
- **Corporate Internal LLM:** Point `ai_endpoint_url`, `ai_model_name`, and `ai_api_key` at your internal OpenAI v1, Ollama, vLLM, or LiteLLM gateway so traffic never leaves your network.
- **Inspect Local Outcomes:** Every remediation and self-heal decision (`SKIPPED_OFF`, `SKIPPED_MANUAL`, `DECLINED`, `DECLINED_EXEC`, `FAILED`, `UNCHANGED`, repaired) is written locally to `/var/lib/exultia/audit.jsonl` (`0600`).
- **Hosted Relay Privacy Scope:** Hostnames, IPs, usernames, filesystem paths, and secrets are masked client-side prior to transmission. Server-side `self_heal_events` retention (30 days) stores only narrow allowlisted structural fields (`os_distro`, `package_manager`, `action_type`, `exit_code`, base `command_binary`, 16-hex `signature_hash`, `engine`, `status`, `fix_category`, `auth_tier`, `custom_endpoint`, `latency_ms`) — never client IPs, user IDs, emails, paths, raw commands, or stderr.

---

## Stage 4 — Interpreting Evidence & Moving to Production

### How to Read `evidence/VERIFICATION_SUMMARY.md` & Gate 9 JSON

1. **Why Gate 9 pre-filters to host-relevant items (zero `N/A` padding):** Gate 9 pre-filters the Vantage feed to controls and packages actually present on that host, then samples up to `COMPROMISE_SAMPLE_COUNT` items (`<= 10` in unauthenticated demo mode; up to `250` when `EXULTIA_OPERATOR_KEY` is set, typically **~17–60 confirmed fixes + 27/27 independent OS probes** depending on distro packages) and verifies **100% of sampled Ed25519 signatures**. Gate 9 **fails closed** if any sampled item reports `NOT_APPLICABLE`, `UNSUPPORTED`, or `PENDING_REBOOT` — proving zero fake-fix padding.
2. **Outcome Integrity Across Gates:**
   - Absent software is filtered out upfront in Gate 9 and reports `NOT_APPLICABLE` during live `exultia patch` runs.
   - Unpinned packages are barred from claiming `REMEDIATION_VERIFIED` (`unpinnedFalseVerified == []`).
   - Kernel/service restarts requiring a reboot are verified explicitly in Gate 8 (`GATE-06-PENDING-REBOOT-RECONCILIATION`).
   - Mismatched or unsafe targets fail closed as `UNSUPPORTED` / `INSUFFICIENT_EVIDENCE` (verified explicitly in Gates 1 & 6).
3. **Attestation Scope:** Software SHA-256 hash-chained `remediation_eventlog.jsonl` + Ed25519 host key works identically across VMs, bare metal, and containers. Hardware TPM 2.0 PCR 16 extension (`tpm_pcr_extend = true`) is strictly opt-in where physical/vTPM 2.0 hardware is present.

### Progressive Ring Rollout Checklist (Rings 0 → 1 → 2)

1. **Ring 0 (Canary Hosts):** Set `ring = 0`, `auto_patch_non_reboot = true`, `vendor_native_updates = true`, `disruptive_auto_reboot = false`. Test with `sudo xul run --once --dry-run` and `sudo xul status --audit`.
2. **Ring 1 (Staging & Maintenance Windows):** Configure `off_peak_window = 02:00-05:00`, `deferred_windows = Sat 01:00-05:00, Sun 01:00-05:00`, optional `pre_patch_hook` / `post_patch_hook`, and `drain_grace_seconds = 15` before enabling `disruptive_auto_reboot = true`.
3. **Ring 2 (Production Fleet):** Distribute your validated `/etc/exultia/exultia.conf`, collect CycloneDX CBOM exports (`sudo xul status --cbom`), verify periodic `sudo xul attest --json`, and retain instant atomic rollback (`sudo xul rollback <CVE-ID>`) via `/var/lib/exultia/snapshots/`.
