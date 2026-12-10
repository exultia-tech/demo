# Appendix: Ephemeral MicroVM Testing & Soak Lab Guide

This appendix describes how to build a self-contained, multi-distro **ephemeral KVM/libvirt microVM lab** on a single Linux host to validate [Exultia](https://exultia.tech) from frozen, known-vulnerable baselines — and optionally run continuous soak tests with automated telemetry and daily Markdown digests.

> **Don't want to stand up your own lab yet?** Inspect the live, auto-updated output of Exultia's continuous 30-sandbox Linux & Windows Server validation lab (24 Linux sandboxes + 6 genuine Windows Server Hyper-V baselines from 2008 R2 SP1 EOL through 2025) in [**`LAB_VALIDATION_REPORT.md`**](LAB_VALIDATION_REPORT.md) and its daily archive in [**`lab-reports/`**](lab-reports/README.md).

> **"MicroVM" in this guide** refers to minimal, headless KVM/libvirt cloud-image guests (512 MB–2 GB RAM, 1 vCPU, thin copy-on-write `qcow2` overlays). No Firecracker installation is required; any Linux host with `/dev/kvm` and standard `libvirt` / `qemu` tooling works out of the box.

Use this guide when you want to:

- Run the [`exultia-tech/demo`](README.md) **9-Gate Verification Suite** (`verify.sh --full`) across multiple Linux distributions on real kernels (`systemd` + `OpenRC`, real `nftables`, real reboots, real kernel livepatch checks) without touching your host OS.
- Start every validation run from a **frozen, offline `baseline` snapshot** and revert cleanly in seconds.
- Measure **deterministic remediation** by replaying identical fault injections across N fresh reverts from the same baseline.
- Run **long-running soak evaluations** with mixed `immediate` vs. `deferred` auto-reboot policies, 15-minute telemetry collection, and redacted daily digest reports.

---

## Architecture Overview

```text
KVM Host (root)                                Guest (xlab-<id>)
───────────────                                ─────────────────
lab orchestrator
 ├─ 1. fetch & verify base images ───────────► base/*.qcow2 (verified, read-only to qemu)
 ├─ 2. create thin CoW overlays ─────────────► instances/xlab-<id>.qcow2 (backing = base)
 ├─ 3. build NoCloud seed ISOs ──────────────► seeds/xlab-<id>-seed.iso ──► cloud-init NoCloud
 │     ├─ user-data (xlab user + SSH key)                                    runcmd mounts cidata
 │     ├─ meta-data                                                          └─ xlab/bootstrap.sh
 │     ├─ xlab/exultia-lab.conf (overrides)                                      ├─ corp CA + proxy
 │     ├─ xlab/exultia-linux.tar.gz (optional offline bundle)                    ├─ freeze vendor auto-updaters
 │     ├─ xlab/bootstrap.sh + bootmark.sh                                        ├─ install.sh (daemon start shimmed)
 │     └─ xlab/corp-ca.pem (optional proxy root CA)                              └─ bootstrap.done / bootstrap.rc
 ├─ 4. virt-install --import (headless serial console, NAT network)
 ├─ 5. baseline: shutdown → eject seed ISO → offline snapshot → boot → baseline probe
 └─ 6. SSH as non-root 'xlab' (sudo/doas) ───► verify.sh --full / scenarios / soak telemetry
```

### Storage Layout & Permissions

Keep all large disk images, overlays, and transient state under a single dedicated directory (for example `/var/lib/exultia-lab` or `/opt/exultia-lab`), and keep sensitive artifacts (`seeds/`, `state/`, `telemetry/`) root-only:

```text
/var/lib/exultia-lab/
├── base/        # Verified upstream cloud images + checksum manifests (0640, qemu:r ACL)
├── instances/   # Per-VM thin qcow2 overlays holding internal 'baseline' snapshots (0660, qemu:rw ACL)
├── seeds/       # Per-VM cloud-init NoCloud ISOs (0700 dir / 0600 ISO, qemu:r ACL)
├── bundle/      # Optional offline Exultia release tarball (0700 root:root)
├── state/       # Lab SSH keypair, known_hosts, baseline probes, job logs, telemetry/ (0700 root:root)
└── results/     # <run-id>/<vm>/<scenario>/{pre,mid,post,controls.tsv,*.out,evidence.out,verdict}
```

> **Git Hygiene:** Never commit VM images, seed ISOs, SSH keys, tokens, or proprietary binaries into a lab repository. Include these patterns in `.gitignore`:
>
> ```gitignore
> exultia-linux/
> *.qcow2
> *.img
> *.iso
> *.download
> *_ed25519*
> *token*
> ```

---

## Host Prerequisites & Fleet Sizing

### Required Host Tools & Checks

No package installation is performed automatically on the host; verify the following tools and services before provisioning:

- **Tools:** `virsh`, `virt-install`, `qemu-img`, `osinfo-query`, `genisoimage` (or `mkisofs`), `curl`, `sha256sum`, `sha512sum`, `setfacl`, `ssh`, `ssh-keygen`, `gawk` / `awk`, `tar`
- **Virtualization:** `/dev/kvm` character device present (`ls -l /dev/kvm`)
- **Libvirt daemon:** `libvirtd` or modular sockets (`virtqemud.socket`, `virtnetworkd.socket`, `virtstoraged.socket`) active, and `default` NAT network (`192.168.122.0/24`) started and autostarted
- **QEMU state directory traversal:** Verify the `qemu` runtime user can traverse `/var/lib/libvirt/qemu` before creating VMs (catches ownership resets early):

```bash
# Host preflight check (run as root)
for cmd in virsh virt-install qemu-img osinfo-query curl sha256sum sha512sum setfacl ssh ssh-keygen; do
  command -v "$cmd" >/dev/null || { echo "Missing: $cmd" >&2; exit 1; }
done
command -v genisoimage >/dev/null || command -v mkisofs >/dev/null || { echo "Missing: genisoimage/mkisofs" >&2; exit 1; }
test -c /dev/kvm || { echo "/dev/kvm unavailable" >&2; exit 1; }
virsh -c qemu:///system list --all >/dev/null
runuser -u qemu -- test -x /var/lib/libvirt/qemu || {
  echo "qemu cannot traverse /var/lib/libvirt/qemu (expected qemu:qemu 0751)" >&2
  exit 1
}
```

### Recommended Multi-Distro Fleet Catalog

Start with the **4 vetted Exultia distributions** (~6 GB RAM total), and optionally add older releases for broader CVE and drift coverage (~11.5 GB RAM total across 8 guests, 1 vCPU each):

| ID | Distribution | Package Family | Recommended RAM | Checksum Format | Notes |
| :--- | :--- | :--- | :--- | :--- | :--- |
| **`ubu2404`** | **Ubuntu 24.04 LTS** *(vetted)* | `deb` (`apt`) | **2048 MB** | GNU `SHA256SUMS` | 2 GB avoids `apt` OOM warnings during full patch runs |
| **`deb12`** | **Debian 12** *(vetted)* | `deb` (`apt`) | 1024 MB | GNU `SHA512SUMS` | `debian-12-genericcloud-amd64.qcow2` |
| **`rocky9`** | **Rocky Linux 9** *(vetted)* | `rpm` (`dnf`) | 1536 MB | BSD `.CHECKSUM` | Pin a dated `Rocky-9-GenericCloud-Base-*.qcow2` |
| **`alpine321`** | **Alpine Linux 3.21** *(vetted)* | `apk` | 512 MB | Bare `.sha512` | `nocloud_alpine-3.21.*-x86_64-bios-cloudinit-*.qcow2` (OpenRC) |
| `deb11` | Debian 11 *(optional extended)* | `deb` (`apt`) | 1024 MB | GNU `SHA512SUMS` | Older release for drift/CVE breadth |
| `ubu2204` | Ubuntu 22.04 *(optional extended)* | `deb` (`apt`) | 2048 MB | GNU `SHA256SUMS` | Older LTS release |
| `rocky8` | Rocky Linux 8.10 *(optional extended)* | `rpm` (`dnf`) | 1536 MB | BSD `.CHECKSUM` | Pinned older EL8 image (CVE-rich baseline) |

> **Pinning Images for Reproducible Baselines:** Official `latest` cloud-image URLs silently roll forward upstream. Whenever a vendor publishes dated builds (e.g., Rocky GenericCloud dated releases, Alpine point releases, Debian/Ubuntu dated snapshot directories), pin the dated URL and its matching checksum manifest so rebuilding the lab months later reproduces the exact same vulnerable starting state.

> **Concurrency Sizing:** Run image downloads **sequentially in the foreground** with progress bars (parallel multi-GB downloads through corporate proxies often stall silently), and cap concurrent VM boot/test jobs at `PARALLEL=4` (or your host's physical core count). In Bash orchestrators that spawn background subshells, install an `INT`/`TERM` trap (`kill -TERM 0`) so `Ctrl+C` terminates child processes cleanly.

---

## Step 1 — Image Trust, Verification & Thin Overlays

Always download into a temporary `*.download` path, verify the digest against the vendor manifest, verify the QCOW2 format, and only then atomically move into `base/`.

### Multi-Format Checksum Parser

Upstream cloud vendors publish three manifest formats: GNU (`<hash>  [*]<name>`), BSD (`SHA256 (<name>) = <hash>`), and bare single-hash files (Alpine `.sha512`). One `awk` helper handles all three:

```bash
lookup_hash() {
  awk -v name="$2" '
    /^#/ { next }
    ($1 == "SHA256" || $1 == "SHA512") && $2 == "(" name ")" { print $4; found = 1; exit }
    NF >= 2 {
      f = $2; sub(/^\*/, "", f); sub(/^\.\//, "", f)
      if (f == name) { print $1; found = 1; exit }
    }
    NF == 1 && $1 ~ /^[0-9a-fA-F]+$/ && length($1) >= 64 { bare = $1 }
    END { if (!found && bare != "") print bare }
  ' "$1" | head -n 1 | tr 'A-F' 'a-f'
}
```

### TLS Integrity Behind Corporate Proxies

Keep TLS verification **enabled** on host downloads. If your network uses a TLS-intercepting proxy, pass `--cacert "$CORP_CA_CERT"` to `curl` rather than `--insecure` — fetching an image and its checksum manifest over an unverified channel provides no cryptographic integrity.

### Thin Copy-on-Write Overlays

Each guest gets a lightweight 12 GB virtual overlay backed by its verified read-only base image:

```bash
qemu-img create -q -f qcow2 -F qcow2 \
  -b "${BASE_IMAGE}" \
  "${INSTANCE_DIR}/xlab-${VM_ID}.qcow2" \
  12G

chmod 0640 "${BASE_IMAGE}"
setfacl -m u:qemu:r "${BASE_IMAGE}"
chmod 0660 "${INSTANCE_DIR}/xlab-${VM_ID}.qcow2"
setfacl -m u:qemu:rw "${INSTANCE_DIR}/xlab-${VM_ID}.qcow2"
```

---

## Step 2 — Cloud-Init NoCloud Seed ISO & Guest Bootstrap

Each guest boots with a per-VM `cidata` ISO (`genisoimage -quiet -output seed.iso -volid cidata -joliet -rock "$STAGE_DIR"`) containing `meta-data`, `user-data`, `exultia-lab.conf`, `bootstrap.sh`, `bootmark.sh`, and optionally `corp-ca.pem` or an offline `exultia-linux.tar.gz` bundle.

### Why a Dedicated Non-Root `xlab` User Matters

Exultia's compliance hardening enforces `PermitRootLogin no` (`STD-034`). If your test harness SSHes as `root`, drift remediation will immediately lock out the harness. Instead, provision a dedicated key-only `xlab` account with passwordless `sudo` (and `doas` on Alpine) and lock passwords and direct root SSH from boot:

```yaml
#cloud-config
hostname: xlab-deb12
timezone: UTC
manage_etc_hosts: true
ssh_pwauth: false
disable_root: true
package_update: false
package_upgrade: false
users:
  - name: xlab
    gecos: Exultia validation lab
    shell: /bin/sh
    lock_passwd: true
    sudo: "ALL=(ALL) NOPASSWD:ALL"
    # On Alpine, also include:
    # doas:
    #   - permit nopass xlab
    ssh_authorized_keys:
      - ssh-ed25519 AAAA...lab-key...
runcmd:
  - |
    mkdir -p /mnt/xlab-seed
    dev=$(blkid -L cidata 2>/dev/null || findfs LABEL=cidata 2>/dev/null || echo /dev/sr0)
    if mount -o ro "$dev" /mnt/xlab-seed; then
      sh /mnt/xlab-seed/xlab/bootstrap.sh /mnt/xlab-seed/xlab
      umount /mnt/xlab-seed
    fi
```

### Guest Bootstrap Pattern (`bootstrap.sh`)

Run a single idempotent POSIX shell script from the read-only `cidata` ISO that logs to `/var/log/xlab-bootstrap.log` and performs six clean steps:

1. **Trust the corporate root CA (if provided):**
   - Debian/Ubuntu/Alpine: copy to `/usr/local/share/ca-certificates/xlab-corp.crt` and run `update-ca-certificates`.
   - Rocky/RHEL: copy to `/etc/pki/ca-trust/source/anchors/xlab-corp.pem` and run `update-ca-trust extract`.
2. **Configure guest proxy settings (if behind a corporate proxy):**
   - Export `http_proxy` / `https_proxy` / `no_proxy` in `/etc/environment`, plus package-manager configs (`/etc/apt/apt.conf.d/95xlab-proxy`, `/etc/dnf/dnf.conf`, or `/etc/profile.d/xlab-proxy.sh`).
3. **Freeze vendor auto-updaters so baselines never drift silently:**
   ```sh
   if command -v systemctl >/dev/null 2>&1; then
     for u in apt-daily.timer apt-daily-upgrade.timer unattended-upgrades.service \
              dnf-makecache.timer dnf-automatic.timer dnf-automatic-install.timer packagekit.service; do
       systemctl disable --now "$u" >/dev/null 2>&1 || true
     done
   fi
   ```
4. **Prevent premature daemon patching before `baseline` is captured:**
   `install.sh` starts the Exultia daemon by default. When capturing a frozen vulnerable baseline (`XLAB_DAEMON_AT_BOOT=false`), prepend a temporary `PATH` shim during `install.sh` that turns `systemctl|rc-service start|restart` into no-ops, then disable `exultia.service` (or `rc-update del exultia default`) afterward. Remove the shim immediately after `install.sh` exits.
5. **Install Exultia (online fail-closed OR offline bundle):**
   - **Online fail-closed install (recommended):**
     ```sh
     curl -fsSL ${XLAB_PROXY:+--proxy "$XLAB_PROXY"} \
       ${CORP_CA:+--cacert "$CORP_CA"} \
       https://exultia.tech/install.sh | \
       EXULTIA_REQUIRE_CHECKSUM=1 EXULTIA_REQUIRE_PROVENANCE=1 \
       EXULTIA_CONFIG=/root/exultia-lab.conf \
       sh -s -- \
         ${XLAB_PROXY:+--proxy "$XLAB_PROXY" --no-proxy "$XLAB_NO_PROXY"} \
         ${CORP_CA:+--ca-cert "$CORP_CA"}
     ```
   - **Offline / pre-staged bundle install:** Verify `SHA256SUMS.txt` on the host before embedding `exultia-linux.tar.gz` into the seed ISO, unpack inside the guest, and run `EXULTIA_CONFIG=/root/exultia-lab.conf sh install.sh ...` with the same proxy/CA flags.
6. **Install `xlab-bootmark` and write readiness markers:**
   Record `exultia --version > /var/lib/xlab/exultia.version`, write the installer exit code to `/var/lib/xlab/bootstrap.rc`, and touch `/var/lib/xlab/bootstrap.done`.

### Recommended `exultia.conf` Lab Overrides

Sideload a tailored `/etc/exultia/exultia.conf` (`0600 root:root`) via `EXULTIA_CONFIG=`:

| Section | Key | Lab Value | Purpose |
| :--- | :--- | :--- | :--- |
| `[daemon]` | `ring` | `0` | Canary ring for immediate lab evaluation |
| `[daemon]` | `sync_interval` | `300` | 5-minute daemon cadence during soak tests |
| `[daemon]` | `operator_token` | *(from `0600` host file)* | Optional scoped PAT (`exultia_pat_...`); never inline in scripts |
| `[patching]` | `disruptive_auto_reboot` | `false` *(baseline tests)* / `true` *(soak)* | Enable per policy during soak testing |
| `[patching]` | `off_peak_window` / `deferred_windows` | per reboot policy | Test immediate vs. maintenance-window behavior |
| `[compliance]` | `revert_drift` / `compliance_mode` | `true` / `sox_pci` *(or `industry_standard`)* | Match your compliance baseline |
| `[neural_self_heal]` | `ai_self_heal_mode` | `off` *(deterministic)* or `auto` *(soak/heal)* | Governed local vs. redacted AI self-heal |
| `[neural_self_heal]` | `ai_endpoint_url` | `default` or internal OpenAI/Ollama/vLLM URL | Point to an internal gateway to keep context on-prem |
| `[network]` | `proxy` / `no_proxy` / `ca_bundle` | from host config | Persisted for CLI and daemon egress |

---

## Step 3 — Provisioning & Offline Baseline Snapshots

### Provisioning a Headless MicroVM

Resolve the host's `osinfo-query` short ID (falling back to `linux2022` → `generic`), then import the overlay with the read-only seed ISO attached:

```bash
virt-install \
  --connect qemu:///system \
  --name "xlab-${VM_ID}" \
  --memory "${VM_MEM}" \
  --vcpus 1 \
  --cpu host-passthrough \
  --os-variant "${OS_VARIANT}" \
  --disk "path=${INSTANCE_DIR}/xlab-${VM_ID}.qcow2,format=qcow2,bus=virtio,cache=none,discard=unmap" \
  --disk "path=${SEED_DIR}/xlab-${VM_ID}-seed.iso,device=cdrom,readonly=on" \
  --network network=default,model=virtio \
  --rng /dev/urandom \
  --graphics none \
  --console pty,target_type=serial \
  --import \
  --noautoconsole
```

Discover the guest IP from `virsh net-dhcp-leases default` matched against the domain's MAC from `virsh domiflist`, and poll via SSH until `/var/lib/xlab/bootstrap.done` exists and `/var/lib/xlab/bootstrap.rc` equals `0`.

### Capturing an Offline Internal `baseline` Snapshot

Use **offline internal snapshots** (no saved RAM state). Restoring an offline snapshot boots a fresh kernel with a synchronized wall clock — avoiding `apt`/`dnf` *"Release file is not valid yet"* clock-skew failures that occur with live RAM snapshots.

```bash
# 1. Shut down cleanly (fall back to virsh destroy on timeout)
virsh -c qemu:///system shutdown "xlab-${VM_ID}"
# ...wait until domstate == "shut off"...

# 2. Eject the seed CD-ROM so only the qcow2 disk is snapshotted and seed secrets aren't left mounted
CDROM_DEV="$(virsh -c qemu:///system domblklist "xlab-${VM_ID}" --details | awk '$2 == "cdrom" {print $3; exit}')"
[ -n "$CDROM_DEV" ] && virsh -c qemu:///system change-media "xlab-${VM_ID}" "$CDROM_DEV" --eject --config

# 3. Create the atomic offline baseline snapshot
virsh -c qemu:///system snapshot-create-as "xlab-${VM_ID}" baseline \
  "Exultia validation baseline $(date -u +%FT%TZ)" --atomic

# 4. Boot and record an initial baseline probe
virsh -c qemu:///system start "xlab-${VM_ID}"
```

To **revert to `baseline`** before any test run:

```bash
virsh -c qemu:///system destroy "xlab-${VM_ID}" 2>/dev/null || true
virsh -c qemu:///system snapshot-revert "xlab-${VM_ID}" baseline
virsh -c qemu:///system start "xlab-${VM_ID}"
```

---

## Step 4 — Running Repeatable Validation & Determinism Tests

### Option A: Run the Full 9-Gate Suite (`verify.sh --full`) Inside Each MicroVM

Once your fleet has `baseline` snapshots, you can run this repository's independent 9-gate verification suite against every distro cleanly and revert afterward:

```bash
# Revert guest to baseline, clone demo repo inside guest, and execute all 9 gates
ssh -i "$LAB_SSH_KEY" "xlab@${VM_IP}" '
  sudo sh -ec "
    git clone --depth=1 https://github.com/exultia-tech/demo.git /tmp/exultia-demo
    cd /tmp/exultia-demo
    ./verify.sh --full
  "
'

# Retrieve the plain-English summary and JSON evidence bundle
scp -r -i "$LAB_SSH_KEY" "xlab@${VM_IP}:/tmp/exultia-demo/evidence" "./results/${VM_ID}-evidence"
```

Pass `--proxy`, `--no-proxy`, and `--ca-cert` to `./verify.sh --full` when testing behind a corporate proxy.

### Option B: Custom Baseline-to-Baseline Scenarios & Determinism Fingerprinting

For targeted fleet-wide regression testing, run an **independent guest probe** before (`pre.txt`), after fault injection (`mid.txt`), and after Exultia runs (`post.txt`). The probe inspects native OS state outside Exultia:

- `os.id`, `os.version`, `kernel.running`, `boot.btime` (`/proc/stat`)
- `pkg.count` and `pkg.hash` (SHA-256 of sorted `name=version` from `dpkg-query`, `rpm -qa`, or `apk info -v`)
- Optional refresh (`PROBE_REFRESH=1`): `pkgmgr.refresh=ok|fail`, `pkg.upgradable`, `pkg.security`
- Controls: `ctl.sshd.*` (parsed via `sshd -T`), `ctl.perm.*` (`stat -c '%a:%U:%G'` on `/etc/passwd`, `/etc/shadow`, `/etc/group`, `/etc/gshadow`, `/etc/sudoers`), `ctl.sysctl.*` (`ip_forward`, `randomize_va_space`, `accept_redirects`, `send_redirects`, `tcp_syncookies`)
- `reboot.required` (`/var/run/reboot-required` or `needs-restarting -r`) and `exultia.version`

| Scenario | Fault Injection | Exultia Command (v2.4.0 CLI) | Independent PASS Condition |
| :--- | :--- | :--- | :--- |
| **`drift`** | Prepend insecure directives to `/etc/ssh/sshd_config` (so they win over drop-ins), `chmod 0644 /etc/shadow`, weaken sysctls | `exultia drift fix` *(and `exultia drift audit --json`; add `--compliance-mode industry_standard --approve-gated` for 78-control testing)* | Zero injected controls remain in their drifted state (`sshd -T`, `stat`, `sysctl`) and `drift audit --json` returns clean |
| **`cve`** *(vendor)* | *(Frozen older baseline)* | `exultia patch --vendor` | Pending security (or total) updates decrease; capture `rebooted=yes\|no` via `boot.btime` (wait up to 10m on SSH drop for auto-reboots) |
| **`undo`** *(Vantage)* | *(Baseline)* | `exultia patch --cve <CVE-ID> --force` → `exultia rollback --cve <CVE-ID>` | Target runtime guard transitions `EXPOSED -> FIXED -> RESTORED` and pre/post state matches |
| **`heal`** | Inject an unreachable repo (`http://127.0.0.1:9/...`) into `apt`/`dnf`/`apk` so metadata refresh fails | Configure `[neural_self_heal]` `ai_self_heal_mode = auto`, run `exultia patch --vendor`, inspect `/var/lib/exultia/audit.jsonl` | Package manager refresh returns `ok` and patching exits `0` |

> **Measuring Determinism:** Revert to `baseline` and repeat a scenario `N` times (e.g., `N = 3`). Hash `pkg.hash`, `pkgmgr.*`, `ctl.*`, verdicts, and CLI exit codes into a per-run fingerprint — `1` distinct fingerprint across all `N` runs proves deterministic remediation. Use `drift`, `undo`, `heal`, or Gate 9 with a fixed seed (`COMPROMISE_SEED=42`) for determinism checks; live `cve` vendor-update runs can legitimately change if upstream mirrors publish new packages between runs.

---

## Step 5 — Soak Mode, 15-Minute Telemetry & Daily Digests

To evaluate Exultia's autonomous daemon over days or weeks rather than one-shot CLI runs, switch the fleet into **soak mode** (re-pushing policy config and enabling `exultia.service` without modifying your `baseline` snapshot).

### Testing Mixed Reboot Policies

Split the fleet across two reboot behaviors so every distro family exercises both paths:

| Policy | Example VMs | `[patching]` Settings in `/etc/exultia/exultia.conf` |
| :--- | :--- | :--- |
| **`immediate`** | `deb12`, `ubu2404`, `rocky9` | `disruptive_auto_reboot = true`, `off_peak_window = 00:00-23:59`, `deferred_windows =`, `fullauto_confirmed = true` |
| **`deferred`** | `deb11`, `ubu2204`, `rocky8`, `alpine321` | `disruptive_auto_reboot = true`, `off_peak_window = 02:00-05:00`, `deferred_windows = Sat 01:00-05:00, Sun 01:00-05:00`, `fullauto_confirmed = false` |

Set an explicit guest timezone (e.g., `UTC` or `America/Chicago`) via `timedatectl set-timezone` (or `/etc/localtime` on Alpine) so maintenance windows are evaluated consistently.

### In-Guest Boot & Clean-Shutdown Recorder (`xlab-bootmark`)

Distinguishing planned auto-reboots from crashes or hard resets is straightforward with a tiny oneshot service that appends `boot` and `shutdown` records to `/var/lib/xlab/boots.log`:

```ini
# /etc/systemd/system/xlab-bootmark.service (on Alpine, use /etc/local.d/xlab-bootmark.{start,stop})
[Unit]
Description=Record boots and clean shutdowns for the Exultia lab
After=local-fs.target

[Service]
Type=oneshot
RemainAfterExit=yes
ExecStart=/usr/local/sbin/xlab-bootmark boot
ExecStop=/usr/local/sbin/xlab-bootmark shutdown

[Install]
WantedBy=multi-user.target
```

A `BOOT` entry without a preceding `SHUTDOWN` entry flags a crash or hard reset.

### 15-Minute Telemetry Collection & Secret Redaction

On a 15-minute schedule, collect one text sample per VM (`state/telemetry/<YYYY-MM-DD>/<vm>/<HHMMSS>.txt`, `0700 root:root`, pruned after 14 days):

- **OS probe** (with `PROBE_REFRESH=1` only during the first 15 minutes of each hour to avoid hammering package mirrors)
- **Exultia state:** `exultia status --json`, `exultia status --audit`, `exultia attest --json`, active daemon state, effective policy keys from `/etc/exultia/exultia.conf`, loaded kernel livepatches (`/sys/kernel/livepatch`)
- **Package diff** against the previous sample (`upgrade`, `install`, `remove` with old → new versions)
- **Rotation-safe log deltas** (tracking byte offsets in `/var/lib/xlab/collect/*.off` and resetting to `0` if file size shrinks) for:
  - `/var/log/exultia/daemon.log`
  - `/var/lib/exultia/remediation_eventlog.jsonl`
  - `/var/lib/exultia/audit.jsonl`
  - Native package manager logs (`/var/log/dpkg.log`, `/var/log/dnf.rpm.log`, `/var/log/apk.log`)
  - `/var/lib/xlab/boots.log`

Pipe all collected output through a **secret redactor** at collection time *and* again before generating digests:

```bash
redact() {
  sed -E \
    -e 's/(exultia_pat_|ex_ent_|ex_free_)[A-Za-z0-9_-]+/\1[REDACTED]/g' \
    -e 's/([Bb]earer[[:space:]]+)[A-Za-z0-9._~+\/=-]+/\1[REDACTED]/g' \
    -e 's/("?(operator_token|ai_api_key|webhook_secret|api_key|apikey|password|secret|token)"?[[:space:]]*[:=][[:space:]]*"?)[^"[:space:],}]+/\1[REDACTED]/Ig'
}
```

### Daily Markdown Digest & Permanent Event Ledger

Aggregate each day's samples into a permanent, machine-readable TSV ledger (`events/YYYY-MM-DD.tsv` with columns `timestamp`, `vm`, `event_type`, `detail`) and human-readable Markdown pages:

- **Event types:** `PKG_UPGRADE` / `PKG_INSTALL` / `PKG_REMOVE`, `BOOT` / `SHUTDOWN`, `VM_DOWN` / `VM_UP`, `KERNEL_CHANGE` / `LIVEPATCH`, `REBOOT_REQUIRED` / `REBOOT_CLEARED`, `CONFIG_CHANGE`, `EXULTIA_EVENT`, `EXULTIA_LOG`, `DAEMON`, `SECURITY_PENDING`, `UPDATES_PENDING`, `TEST`
- **Midnight continuity:** Seed each day's state machine silently with the previous day's last sample so transitions across midnight are neither missed nor duplicated.
- **Generated views:** `Home.md` (fleet policy + daily rollup table), `Events.md` (fleet-wide feed, newest first), `Patches.md`, `Reboots.md`, `Digest-YYYY-MM-DD.md` (per-VM timelines, notable log lines, latest `status`/`audit` JSON), and redacted `raw/YYYY-MM-DD/*` excerpts.

### Hardened `systemd` Timers on the Host

If automating collection and digest publication with `systemd` timers:

1. **Install a root-owned copy** of your orchestrator to `/usr/local/sbin/xlab-lab` (`install -o root -g root -m 0750`) so timers never execute a user-writable script.
2. **Run Git as an unprivileged user** (`runuser -u labbot -- git ...`), never as `root`.
3. **Schedule with jitter:** `xlab-collect.timer` at `OnCalendar=*:0/15` with `RandomizedDelaySec=60`, and `xlab-digest.timer` every 6 hours (e.g., `*-*-* 00,06,12,18:20:00`) rebuilding both yesterday (final) and today (partial).

---

## Security & Isolation Notes

- **Network Isolation:** Keep deliberately vulnerable or older pinned images strictly on the host-local NAT network (`192.168.122.0/24`); never bridge lab VMs onto production VLANs.
- **Credential Hygiene:** Keep `seeds/`, `state/`, and `telemetry/` mode `0700 root:root` (granting only minimal `setfacl u:qemu:r` where QEMU must read an ISO/backing file). Store any `operator_token` in a separate `0600` file on the host.
- **Digest Visibility:** Raw daemon logs can contain hostnames or package inventory; review several days of redacted output before widening access to a digest repository.
- **AI Self-Heal Boundaries:** When testing `ai_self_heal_mode = auto`, set `ai_endpoint_url` to an internal OpenAI-compatible/Ollama/vLLM gateway if redacted error context must stay strictly on-premises, or set `ai_self_heal_mode = off` for strictly deterministic local-only execution.

---

## Troubleshooting

| Symptom | Likely Cause | Fix |
| :--- | :--- | :--- |
| `virt-install` fails with `master-key.aes: Permission denied` | `/var/lib/libvirt/qemu` lost ownership/mode (e.g., `root:root 0750` instead of `qemu:qemu 0751`) | Restore `chown qemu:qemu /var/lib/libvirt/qemu && chmod 0751 /var/lib/libvirt/qemu` and verify remaining subdirs against your package manager (`rpm -q --dump libvirt-daemon-driver-qemu` on EL, `dpkg -V` on Debian/Ubuntu) |
| Bootstrap `wait` times out | Missing `cloud-init` in custom image, missing DHCP lease, or `install.sh` failure | Attach serial console (`virsh console xlab-<id>`, exit with `Ctrl+]`); check `virsh net-dhcp-leases default` (restart `default` if `dnsmasq` state was cleared); inspect `/var/log/xlab-bootstrap.log` |
| `pkgmgr.refresh=fail` or Exultia feed unreachable inside guest | TLS-intercepting corporate proxy CA not installed in guest trust store / Exultia config | Provide `CORP_CA_CERT` so `bootstrap.sh` installs it into both the OS trust store and `install.sh --ca-cert`, then rebuild the seed ISO and recreate the VM |
| Drift remediation locks out SSH | Harness SSHed as `root` (blocked by `PermitRootLogin no`) or sudoers rule altered | Always connect as the dedicated key-only `xlab` user; if a custom test locks out `sudo`, revert to `baseline` |
| Ubuntu 22.04 / 24.04 OOM during patching | 1 GB RAM is below recommended minimum for Ubuntu cloud images under heavy `apt` runs | Raise Ubuntu guest memory to `2048` MB |
| Determinism check fails on `cve` | Upstream OS mirrors published new updates between runs | Expected for live vendor mirrors; run determinism checks on `drift`, `undo`, `heal`, or `verify-compromise-250.py --seed <N>` |
| `Ctrl+C` ignored during parallel fleet runs | Async children in non-interactive Bash ignore `SIGINT` | Install a `trap 'kill -TERM 0' INT TERM` handler and keep multi-GB image downloads sequential in the foreground |
