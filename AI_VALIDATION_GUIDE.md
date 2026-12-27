# Exultia AI-Assisted Validation Guide

Want to hand validation container or VM setup off to your AI assistant of choice (Claude Code, Codex, Cursor, Gemini CLI, GitHub Copilot, etc.)? Copy the prompt below and paste it directly into your AI session.

The prompt instructs the assistant to **verify corporate network/TLS connectivity first**, build **isolated, disposable validation environments** (containers or VMs) across Exultia's vetted distributions, prove live Vantage feed remediation (`EXPOSED -> FIXED -> RESTORED`) using independent OS tools, and tear down all temporary artifacts cleanly afterward.

> **Related Docs:** [`README.md`](README.md) · [**`LAB_VALIDATION_REPORT.md`**](LAB_VALIDATION_REPORT.md) *(live 28-sandbox Linux & Windows Server lab proof, no setup needed)* · [**Public CVE Proofs**](https://exultia.tech/cve) · [`EVALUATION.md`](EVALUATION.md) · [`MICROVM_LAB.md`](MICROVM_LAB.md) · [`https://exultia.tech/wiki`](https://exultia.tech/wiki)

---

## Before You Start (What to Have Ready)

1. **Isolated Runtime:** Local **Docker** or **Podman**, a disposable Linux VM (`Ubuntu 24.04`, `Debian 12`, `Rocky Linux 9`, or `Alpine Linux 3.21`), or a disposable **Windows Server** VM (`2016`, `2019`, `2022`, or `2025` for native `exultia.exe` / `install.ps1` validation).
2. **Optional Personal Access Token (`exultia_pat_*`):** Create one under **Account → API & Tokens** at [`https://exultia.tech/account?tab=tokens`](https://exultia.tech/account?tab=tokens).
   - Unauthenticated live API checks share a **15 calls/day** per-IP ceiling (which corporate NAT gateways can exhaust quickly).
   - Registered **Community** accounts ($0 forever) unlock every Exultia product across unlimited hosts (Exultia Daemon, Vantage real-time feeds, PureIDE custom builds, and Exultia Coach simulator + API/LMS) within one shared **500 API calls/month** global rate limit, **Enterprise** ($100/mo monthly or $80/mo billed annually at $960/yr) removes that monthly cap for unlimited (burst-limited) API usage and bulk full-catalog exports (`limit=all`) across unlimited hosts, and every new account starts with a **14-day free trial**.
3. **Corporate Proxy / TLS Inspection Info (if applicable):** Outbound proxy URL (e.g. `http://proxy.corp.internal:3128`), `no_proxy` bypass list, and the path to your corporate root CA certificate bundle (`.pem`, `.crt`, or OpenSSL hash directory).

---

## Copy-Pasteable AI Prompt

````text
Help me build and validate isolated Linux test images for Exultia (https://exultia.tech) without touching or modifying my host workstation outside disposable containers or VMs.

### 1. Ask Me for Environment Inputs First
Before running anything destructive, ask me for:
1. **Runtime:** Local Docker/Podman containers (recommended for fast isolated validation) or a disposable Linux VM (`Ubuntu 24.04`, `Debian 12`, `Rocky Linux 9`, or `Alpine Linux 3.21`).
2. **Distros to validate:** One or more of `ubuntu:24.04`, `debian:bookworm`, `rockylinux/rockylinux:9.3`, or `alpine:3.21.0`.
3. **Authentication (`EXULTIA_OPERATOR_KEY`):** Optional Personal Access Token (`exultia_pat_*` from `https://exultia.tech/account?tab=tokens`). Note: unauthenticated live feed requests share a `15 calls/day` per-IP cap (which corporate NAT gateways hit quickly); a Community account gives `500 shared API calls/month` across unlimited hosts, and new accounts start with a 14-day free trial.
4. **Corporate Network Settings (if applicable):** Outbound HTTP/HTTPS proxy URL (`--proxy`), bypass list (`--no-proxy`), and path to our corporate TLS-inspection root CA bundle (`--ca-cert`, PEM/DER/cert-dir).

Never print, log, or commit `exultia_pat_*` tokens in plain text or repo files. Pass them via environment variables or `0600` temp/mounted files and delete them during cleanup.

### 2. Run a Read-Only Network & TLS Pre-Flight First (Stage 0)
Before building images or running installers, test outbound connectivity (using `--proxy` / `--cacert` if provided) to:
- `https://exultia.tech/api/provenance/key` (must return HTTP `200` + Ed25519 key JSON)
- `https://download.exultia.tech/SHA256SUMS.txt` and `https://exultia.tech/releases/SHA256SUMS.txt` (must return HTTP `200`)
- `https://mirror.exultia.tech/manifest.json` (static signed failover mirror; must return HTTP `200`)
- If `EXULTIA_OPERATOR_KEY` is provided: `https://exultia.tech/api/patches/feed?os=ubuntu&limit=5` and `https://exultia.tech/api/threat-feed?os=windows&limit=3` with `Authorization: Bearer <token>` (must return HTTP `200` + JSON + Ed25519 `feedMetadata`). Otherwise test `https://exultia.tech/api/demo/patches/feed?os=ubuntu&limit=5`.

Classify and report any failure explicitly:
- TLS certificate / unknown issuer error -> missing or incorrect corporate `--ca-cert` root CA bundle.
- Proxy `407` / connection reset / timeout -> missing `--proxy` auth/URL or blocked egress to `exultia.tech:443` or `download.exultia.tech:443`.
- HTTP `429` -> corporate NAT sharing the `15/day` anonymous IP limit; ask me to supply an `exultia_pat_*` token.

### 3. Build Disposable Validation Images & Run Independent 9-Gate Proof
1. Clone or download `https://github.com/exultia-tech/demo` into a clean temporary directory (do not modify my main repos).
2. Review `EVALUATION.md` and `verify.sh` first. If I requested custom validation images/Dockerfiles instead of `verify.sh --container <distro>`:
   - Base each image on an official supported tag (`ubuntu:24.04`, `debian:bookworm`, `rockylinux/rockylinux:9.3`, or `alpine:3.21.0`).
   - Install prerequisites (`curl`, `ca-certificates`, `bash`, `python3`, `python3-cryptography` / `py3-cryptography`, `openssh-server`, `nftables`, `jq`, `iproute2`, `procps`, `sudo`). On Debian/Ubuntu containers, enable `echo 'force-unsafe-io' > /etc/dpkg/dpkg.cfg.d/02apt-speedup` so `dpkg` fsyncs do not stall inside overlayfs.
   - Install Exultia fail-closed via `EXULTIA_REQUIRE_CHECKSUM=1 EXULTIA_REQUIRE_PROVENANCE=1`, passing `--proxy`, `--no-proxy`, and `--ca-cert` when behind a corporate proxy, and verify `install.sh` persists `[network]` into `/etc/exultia/exultia.conf` and `/etc/exultia/env`.
   - When testing real native CVE upgrades (`exultia patch --vendor` or CVE-specific `BEFORE -> AFTER` package diffs), either start from a pinned unpatched point-release baseline (such as `debian:bookworm-20230612`, `almalinux:9.0`, or `alpine:3.21.0` without running full OS upgrades during build) or stage one downlevel package so `BEFORE < AFTER` is genuinely testable.
3. Run the verification suite (e.g. `./verify.sh --container <distro>` with `EXULTIA_OPERATOR_KEY` set, or targeted gates + `exultia feed` + `exultia patch` + `exultia rollback`) so it proves against live Vantage feeds:
   - Ed25519 feed signature & SLSA L2 binary provenance verification (including 1-byte tamper rejection).
   - Real OS remediation (`EXPOSED -> FIXED -> RESTORED`) checked by external OS tools (`sshd -T`, `nft`, `sysctl`, `dpkg-query` / `rpm` / `apk`).
   - Fail-closed abstention on unsupported advisories (`CVE-2026-136158`, confirming no unrelated package substitution).
   - If using a corporate proxy, verify `exultia feed` and `exultia run --once --dry-run` succeed with shell `http_proxy`/`https_proxy` variables unset so `[network]` config persistence is proven.

### 4. Output & Cleanup
1. Show me `VERIFICATION_SUMMARY.md` (exact pass/fail per gate, fixed item counts, independent probe results, and exact corporate firewall hostnames/ports observed if proxied).
2. Remove all temporary containers, downloaded tarballs, and token files cleanly (`--rm` / `rm -rf`), leaving my host clean.
````

---

## Corporate Network Quick Reference

### Required Outbound Firewall Allowlist (`TCP/443`)

| Destination | Port | Purpose |
| :--- | :--- | :--- |
| `exultia.tech` | `443` | Installers (`install.sh`, `install.ps1`), Ed25519 provenance keys/attestation, Vantage `/api/patches/feed` & `/api/threat-feed?os=all\|linux\|windows`, daemon sync |
| `download.exultia.tech` | `443` | Primary release binaries (`exultia-linux.tar.gz`, `exultia.exe`) and `SHA256SUMS.txt` manifest |
| `mirror.exultia.tech` | `443` | Static Ed25519-signed failover snapshot mirror for sandbox-verified patches & air-gapped bundles |
| Your OS distro mirrors / Windows Update | `80` / `443` | Native package updates (`apt`/`dnf`/`apk`) or WUA COM updates triggered by `exultia patch --vendor` |

### Common Corporate Connectivity Issues & Fixes

| Symptom | Root Cause | Resolution |
| :--- | :--- | :--- |
| `HTTP 429` (`FREE_TIER_DAILY_LIMIT_EXCEEDED`) on live feed | Shared corporate NAT IP exhausted the `15/day` unauthenticated limit | Bind a Personal Access Token: `sudo xul status --set operator_token="exultia_pat_..."` |
| TLS / `CERTIFICATE_VERIFY_FAILED` / unknown issuer | Corporate TLS-inspecting proxy uses a private root CA | Install with `--proxy <URL> --no-proxy "localhost,127.0.0.1,.corp.internal" --ca-cert /path/to/corp-root.pem` |
| Works in interactive shell but daemon fails in background | Proxy env vars weren't persisted into service config | Pass `--proxy` / `--ca-cert` to `install.sh` (persists `[network]` in `/etc/exultia/exultia.conf` and `/etc/exultia/env`) |
| `install.sh` downloads but fails on binary fetch | Firewall allows `exultia.tech` but blocks `download.exultia.tech` | Allow outbound HTTPS (`443`) to both `exultia.tech` and `download.exultia.tech` |
