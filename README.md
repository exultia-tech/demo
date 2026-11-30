# Exultia — Independent Zero-Trust Verification Suite

[![Independent Exultia Verification Suite](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml/badge.svg)](https://github.com/exultia-tech/demo/actions/workflows/verify-exultia.yml)

An auditable, self-contained verification harness for skeptical security and infrastructure engineers evaluating [Exultia](https://exultia.tech) across all **4 vetted Linux distributions**: **Ubuntu 24.04**, **Debian 12**, **Rocky Linux 9 / RHEL**, and **Alpine Linux 3.21**.

Rather than trusting a vendor dashboard or canned output, every check runs against the live `https://exultia.tech` feeds and verifies results with independent OS tools (`python3-cryptography`, `sha256sum`, `sshd -T`, `nft`, `dpkg-query` / `rpm` / `apk`, and `sysctl`).

---

## Quick Start — Pick Your Path

### 1. 60-Second Check on Any Naked Linux Host (1 Command, Non-Destructive)

Runs safely on any fresh Ubuntu, Debian, Rocky/RHEL, or Alpine host (`curl` + `ca-certificates` only; zero config changes left behind when `--cleanup` is used):

```bash
# Install, verify provenance + live Vantage feed + dry-runs + signed attestation:
curl -fsSL https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | sudo sh

# Same verification, automatically uninstalling Exultia when finished:
curl -fsSL https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | sudo sh -s -- --cleanup

# Corporate proxy & custom root CA environments:
curl -fsSL --proxy http://proxy.corp.internal:3128 --cacert /path/to/corp-root-ca.pem \
  https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | \
  sudo sh -s -- --proxy http://proxy.corp.internal:3128 --ca-cert /path/to/corp-root-ca.pem
```

You can also configure these permanently in `/etc/exultia/exultia.conf` (`[network]` `proxy = ...`, `no_proxy = ...`, `ca_bundle = ...`) or pass `--proxy`, `--no-proxy`, and `--ca-cert` to any `exultia` / `xul` command.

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

# 5. Read-only configuration drift audit
sudo exultia drift audit --json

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

### 2. Zero-Server Cloud Proof (GitHub Actions — All 4 Distros)

Test Exultia on GitHub-hosted runners with zero local infrastructure:

1. Click **Fork** on [`exultia-tech/demo`](https://github.com/exultia-tech/demo).
2. Open your fork's **Actions** tab and enable workflows if prompted.
3. Select **Independent Exultia Verification Suite** → **Run workflow**.

The workflow tests **Ubuntu 24.04**, **Debian 12**, **Rocky Linux 9**, and **Alpine Linux 3.21** across all **9 gates** and uploads plain-English summaries alongside raw JSON/CLI evidence artifacts (`exultia-verification-evidence` and `exultia-verification-evidence-<distro>`).

> *(Optional)* Leave `EXULTIA_OPERATOR_KEY` unset to verify public Vantage endpoints, or add a scoped Personal Access Token (`exultia_pat_...` from `https://exultia.tech/account?tab=tokens`) as an Actions repository secret named `EXULTIA_OPERATOR_KEY`.

---

### 3. Full 9-Gate Black-Box Stress Test Locally (Docker/Podman or Disposable VM)

**Using Docker or Podman (zero changes to your host OS):**

```bash
git clone --depth=1 https://github.com/exultia-tech/demo.git && cd demo

# Pick a single distro (ubuntu, debian, rocky, alpine) or run all 4:
./verify.sh --container ubuntu
./verify.sh --container all
```

**On a disposable Linux VM (auto-installs independent OS audit tools for Ubuntu, Debian, Rocky, or Alpine):**

> **Note:** Gates 3, 4, 7, and 9 intentionally inject and restore live `sshd`, kernel `nftables`, and `/proc/sys` `sysctl` misconfigurations to prove real remediation.

```bash
git clone --depth=1 https://github.com/exultia-tech/demo.git && cd demo
sudo ./verify.sh --full
```

---

### 4. Verify Signatures Before Installing Anything

Inspect feed cryptography and validation results from any terminal without installing any Exultia binary:

```bash
# Run standalone zero-Exultia-code Ed25519 + 1-byte tamper + abstention check
curl -fsSLO https://raw.githubusercontent.com/exultia-tech/demo/main/scripts/verify-provenance.py
python3 verify-provenance.py

# Inspect Exultia's Ed25519 provenance public key & 115-scenario adversarial corpus (115/115)
curl -fsSL https://exultia.tech/api/provenance/key | jq .
curl -fsSL https://exultia.tech/api/validation/corpus | jq '{totalScenarios, passedScenarios, failedScenarios}'
```

---

## What the Full 9-Gate Suite Independently Proves

| Gate | Claim Under Test | Exultia Action | Independent Proof (Non-Exultia Check) |
| :--- | :--- | :--- | :--- |
| **1** | Vantage feed is Ed25519-signed, resists fallback & retired `/api/argent/*` returns 410 | *(Pure zero-Exultia Python)* | Fetches `/api/provenance/key` & `/api/patches/feed`, recomputes canonical SHA-256 + Ed25519 via OS `python3-cryptography`, rejects a 1-byte mutated digest, confirms retired `/api/argent/*` returns HTTP 410, and verifies `CVE-2026-136158` (Valkey JSON) carries `ABSTAIN-*` without `redis-server`. |
| **2** | Binary delivery verifies SHA-256 + SLSA L2 DSSE provenance | `install.sh` (`EXULTIA_REQUIRE_CHECKSUM=1`, `EXULTIA_REQUIRE_PROVENANCE=1`) | Asserts `/usr/local/bin/exultia` is `700 root:root` and its `sha256sum` matches `https://exultia.tech/downloads/exultia/SHA256SUMS.txt`. |
| **3** | Live Vantage hotfix remediation & deterministic rollback work across runtime guards | `exultia patch --cve <RANDOM_ID> --force` & `rollback` | Randomly samples a live reversible Vantage runtime-guard advisory (`sshd`, `sysctl`, `modprobe` blacklist, IP blocklist, DNS sinkhole) and verifies `EXPOSED -> FIXED -> RESTORED` via independent OS probes. |
| **4** | Live Vantage kernel network guard mitigates safely without breaking traffic | `exultia patch --cve CVE-2026-98432` & `rollback` | Inspects live `nft list table ip exultia_cve_2026_98432`, verifies normal TCP loopback handshake passes, and confirms table removal after rollback. |
| **5** | Daemon native OS vendor-update engine upgrades a real vulnerable package | `exultia patch --vendor` | Downgrades/prepares a real host package across distro package managers (`apt`/`dpkg-query`, `dnf`/`rpm`, `apk`) and proves vendor upgrade succeeds via native package queries. |
| **6** | Semantic gate fails closed instead of substituting wrong OS packages | `exultia patch --cve CVE-2026-136158` | Asserts non-zero exit code and confirms `redis-server` is **not** installed via `dpkg-query` / `rpm` / `apk`. |
| **7** | SOX/PCI drift detection & reconciliation | `exultia drift audit --json` & `drift fix` | Injects `PermitRootLogin yes` and `net.ipv4.tcp_syncookies = 0`; verifies independent enforcement via `sshd -T` and `sysctl -n`. |
| **8** | Autonomous daemon dry-run, exploit/non-breakage gates & signed log | `exultia sync --dry-run`, `test --behavioral --json`, `attest --json` | Asserts all behavioral gates pass, hash-chained `remediation_eventlog` is intact, and host attestation carries an Ed25519 signature. |
| **9** | 250-item random live Vantage feed compromise, autonomous fix & clean restore | `exultia drift fix` & `patch --all --force` over 250 sampled items | Samples 250 live Vantage items (verifying Ed25519 on every item), injects real OS misconfigurations, proves every check is `EXPOSED` before and `FIXED` afterward via independent OS probes, confirms `unpinnedFalseVerified == []`, reconciles `audit.jsonl`, and restores baseline. |

---

## Repository Contents

- [`verify.sh`](verify.sh) — Single POSIX entrypoint supporting `--quick` (non-destructive 60s check), `--cleanup`, `--full` (9-gate VM run), and `--container <ubuntu|debian|rocky|alpine|all>`
- [`scripts/verify-exultia.sh`](scripts/verify-exultia.sh) — Auditable 9-gate Bash verification runner across Ubuntu, Debian, Rocky/RHEL, and Alpine
- [`scripts/verify-provenance.py`](scripts/verify-provenance.py) — Standalone zero-Exultia-code Python 3 Ed25519 + canonical SHA-256 + tamper + abstention verifier (Gate 1)
- [`scripts/verify-gate3-vantage.py`](scripts/verify-gate3-vantage.py) — Random Vantage runtime-guard selector & `EXPOSED -> FIXED -> RESTORED` rollback verifier (Gate 3)
- [`scripts/verify-compromise-250.py`](scripts/verify-compromise-250.py) — 250-item random live-feed compromise injector, Exultia auto-fix trigger & before/after OS verifier (Gate 9)
- [`scripts/generate-plain-english-summary.py`](scripts/generate-plain-english-summary.py) — Generates human-readable verification summaries (`VERIFICATION_SUMMARY.md`) and GitHub step summaries
- [`.github/workflows/verify-exultia.yml`](.github/workflows/verify-exultia.yml) — GitHub Actions workflow running Gates 1–9 across Ubuntu 24.04, Debian 12, Rocky 9, and Alpine 3.21
- [`LICENSE`](LICENSE) — MIT License
