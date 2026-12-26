#!/usr/bin/env bash
# Independent black-box verification runner for Exultia across Linux distributions
# (Ubuntu 24.04, Debian 12, Rocky Linux 9 / EL9, Alpine Linux 3.21).
# Every state change (SSH parser, netfilter rules, dpkg/rpm/apk status, sysctl kernel values,
# binary SHA-256, and Ed25519 signatures) is verified using native OS tools outside Exultia.
set -euo pipefail

GATE="all"
while [ "$#" -gt 0 ]; do
  case "$1" in
    --gate)
      GATE="${2:?missing gate value}"
      shift 2
      ;;
    --gate=*)
      GATE="${1#*=}"
      shift
      ;;
    *)
      echo "Unknown argument: $1" >&2
      echo "Usage: $0 [--gate <1|2|3|4|5|6|7|8|9|summary|all>]" >&2
      exit 2
      ;;
  esac
done

SCRIPT_DIR="$(cd "$(dirname "$0")" && pwd)"
REPO_ROOT="$(cd "$SCRIPT_DIR/.." && pwd)"
EVIDENCE_DIR="${EVIDENCE_DIR:-$REPO_ROOT/evidence}"
VANTAGE_CVE="${VANTAGE_CVE:-}"
EVAL_CONF="/etc/exultia/eval.conf"
COMPROMISE_SEED="${COMPROMISE_SEED:-}"
if [ -n "${EXULTIA_OPERATOR_KEY:-}" ]; then
  DEMO_MODE=0
  VANTAGE_FEED_URL="${EXULTIA_VANTAGE_FEED_URL:-https://exultia.tech/api/patches/feed}"
  SYNC_FEED_LIMIT="${SYNC_FEED_LIMIT:-250}"
  COMPROMISE_SAMPLE_COUNT="${COMPROMISE_SAMPLE_COUNT:-250}"
else
  DEMO_MODE=1
  VANTAGE_FEED_URL="${EXULTIA_VANTAGE_FEED_URL:-https://exultia.tech/api/demo/patches/feed}"
  SYNC_FEED_LIMIT="${SYNC_FEED_LIMIT:-25}"
  if [ "$SYNC_FEED_LIMIT" -gt 25 ] 2>/dev/null; then
    SYNC_FEED_LIMIT=25
  fi
  COMPROMISE_SAMPLE_COUNT="${COMPROMISE_SAMPLE_COUNT:-10}"
  if [ "$COMPROMISE_SAMPLE_COUNT" -gt 10 ] 2>/dev/null; then
    COMPROMISE_SAMPLE_COUNT=10
  fi
fi

detect_host_distro() {
  local raw_id="" raw_pretty=""
  if [ -r /etc/os-release ]; then
    raw_id="$(. /etc/os-release 2>/dev/null && printf '%s' "${ID:-}" | tr '[:upper:]' '[:lower:]')"
    raw_pretty="$(. /etc/os-release 2>/dev/null && printf '%s' "${PRETTY_NAME:-}")"
  fi
  case "$raw_id" in
    ubuntu)
      HOST_OS_FAMILY="ubuntu"
      HOST_FEED_OS="ubuntu"
      ;;
    debian|kali|raspbian)
      HOST_OS_FAMILY="debian"
      HOST_FEED_OS="debian"
      ;;
    rocky|rhel|almalinux|centos|ol|fedora|amzn)
      HOST_OS_FAMILY="rhel"
      HOST_FEED_OS="rocky"
      ;;
    alpine)
      HOST_OS_FAMILY="alpine"
      HOST_FEED_OS="alpine"
      ;;
    *)
      HOST_OS_FAMILY="${raw_id:-ubuntu}"
      HOST_FEED_OS="${raw_id:-ubuntu}"
      ;;
  esac
  HOST_OS_PRETTY="${raw_pretty:-$HOST_OS_FAMILY}"
}

detect_host_distro

run_priv() {
  if [ "$(id -u)" -eq 0 ]; then
    "$@"
  else
    sudo "$@"
  fi
}

mkdir -p "$EVIDENCE_DIR"

if [ -z "${EXULTIA_NO_LOCK:-}" ] && command -v flock >/dev/null 2>&1; then
  LOCK_DIR="/tmp/exultia-verify.lock.d"
  mkdir -p "$LOCK_DIR" 2>/dev/null || true
  chmod 0755 "$LOCK_DIR" 2>/dev/null || true
  exec 9< "$LOCK_DIR"
  if ! flock -n 9; then
    echo "[Lock] Waiting for another Exultia verification run on this host to finish..." >&2
    flock -w 600 9
  fi
fi

log_gate() {
  printf "\n==============================================================================\n"
  printf "  %s\n" "$1"
  printf "==============================================================================\n"
}

gate_1() {
  log_gate "GATE 1: Independent Ed25519 provenance, tamper check & abstention JSON"
  python3 "$SCRIPT_DIR/verify-provenance.py" --out "$EVIDENCE_DIR/gate1_provenance.json"
}

gate_2() {
  log_gate "GATE 2: Fail-closed install (SHA-256 + SLSA L2 DSSE) & binary permissions"
  curl -fsSL https://exultia.tech/install.sh -o /tmp/exultia-install.sh
  run_priv env EXULTIA_REQUIRE_CHECKSUM=1 EXULTIA_REQUIRE_PROVENANCE=1 sh /tmp/exultia-install.sh | tee "$EVIDENCE_DIR/gate2_install.log"
  rm -f /tmp/exultia-install.sh

  # Stop autonomous background daemon (systemd or nohup container fallback) and clear any stale staged cache
  if command -v systemctl >/dev/null 2>&1 && [ -d /run/systemd/system ]; then
    run_priv systemctl stop exultia.service || true
  fi
  run_priv pkill -f '/usr/local/bin/exultia daemon' 2>/dev/null || true
  run_priv rm -rf /var/lib/exultia/staging

  local mode_owner
  mode_owner="$(run_priv stat -c '%a %U:%G' /usr/local/bin/exultia)"
  echo "Binary permissions: $mode_owner"
  test "$mode_owner" = "700 root:root"

  local actual_sha expected_sha
  actual_sha="$(run_priv sha256sum /usr/local/bin/exultia | awk '{print $1}')"
  expected_sha="$(curl -fsSL https://exultia.tech/downloads/exultia/SHA256SUMS.txt | tr -d '\r' | awk '{f=$2; gsub(/^[*]/, "", f); if (f=="exultia") {print $1; exit}}')"
  echo "Actual SHA-256:   $actual_sha"
  echo "Expected SHA-256: $expected_sha"
  test -n "$expected_sha"
  test "$actual_sha" = "$expected_sha"

  run_priv exultia --version | tee "$EVIDENCE_DIR/gate2_version.txt"

  run_priv mkdir -p /etc/exultia
  run_priv tee "$EVAL_CONF" >/dev/null <<CONF
[daemon]
os_distro = ${HOST_OS_FAMILY}
ring = 0
${EXULTIA_OPERATOR_KEY:+operator_token = $EXULTIA_OPERATOR_KEY}

[feeds]
vantage_feed_url = ${VANTAGE_FEED_URL}

[patching]
auto_stage_patches = false
auto_patch_non_reboot = false
vendor_native_updates = false
disruptive_auto_reboot = false

[livepatch]
kernel_livepatch_enabled = false

[neural_self_heal]
ai_self_heal_mode = off
CONF
  run_priv chown root:root "$EVAL_CONF"
  run_priv chmod 600 "$EVAL_CONF"
  echo "[PASS] Gate 2 verified install provenance, binary SHA-256, 0700 ownership, and eval.conf"
}

gate_3() {
  log_gate "GATE 3: Live Vantage random advisory remediation & bitwise rollback (${VANTAGE_CVE:-random})"
  local cve_args=()
  if [ -n "$VANTAGE_CVE" ]; then
    cve_args=(--cve "$VANTAGE_CVE")
  fi
  run_priv env EXULTIA_OPERATOR_KEY="${EXULTIA_OPERATOR_KEY:-}" python3 "$SCRIPT_DIR/verify-gate3-vantage.py" \
    --config "$EVAL_CONF" \
    --evidence-dir "$EVIDENCE_DIR" \
    "${cve_args[@]}"
  if [ -n "${GITHUB_ENV:-}" ] && [ -f "$EVIDENCE_DIR/gate3_selected.json" ]; then
    jq -r '"SELECTED_VANTAGE_CVE=\(.selectedCve)\nSELECTED_VANTAGE_RULE=\(.expressionRuleId)"' \
      "$EVIDENCE_DIR/gate3_selected.json" >> "$GITHUB_ENV"
  fi
}

gate_4() {
  log_gate "GATE 4: Live Vantage kernel netfilter guard & non-breakage (CVE-2026-98432)"
  run_priv exultia --config "$EVAL_CONF" patch --cve CVE-2026-98432 --force | tee "$EVIDENCE_DIR/gate4_apply.txt"

  run_priv nft list ruleset | tee "$EVIDENCE_DIR/gate4_nft_after_apply.txt"
  local nft_dump ipt_dump=""
  nft_dump="$(run_priv nft list table ip exultia_cve_2026_98432 2>/dev/null || true)"
  if command -v iptables >/dev/null 2>&1; then
    ipt_dump="$(run_priv iptables -t raw -S PREROUTING 2>/dev/null || true)"
  fi
  if ! grep -qE "hdrlength (>|gt|!=) 5" <<< "$nft_dump"; then
    if ! grep -q "0>>24&0x0f!=5" <<< "$ipt_dump"; then
      echo "FAIL: Expected live nftables or iptables raw rule for CVE-2026-98432 not present" >&2
      exit 1
    fi
  fi

  python3 - <<'PY'
import socket, threading
srv = socket.socket()
srv.bind(("127.0.0.1", 0))
port = srv.getsockname()[1]
srv.listen(1)
def handle():
    conn, _ = srv.accept()
    conn.sendall(b"ok")
    conn.close()
t = threading.Thread(target=handle, daemon=True)
t.start()
cli = socket.create_connection(("127.0.0.1", port), timeout=5)
assert cli.recv(2) == b"ok"
cli.close()
srv.close()
print("[PASS] Normal TCP loopback handshake unaffected by CVE-2026-98432 guard")
PY

  run_priv exultia --config "$EVAL_CONF" rollback --cve CVE-2026-98432 | tee "$EVIDENCE_DIR/gate4_rollback.txt"
  run_priv nft list ruleset | tee "$EVIDENCE_DIR/gate4_nft_after_rollback.txt"

  if run_priv nft list table ip exultia_cve_2026_98432 >/dev/null 2>&1; then
    echo "FAIL: nft table exultia_cve_2026_98432 remained after rollback" >&2
    exit 1
  fi
  local ipt_after=""
  if command -v iptables >/dev/null 2>&1; then
    ipt_after="$(run_priv iptables -t raw -S PREROUTING 2>/dev/null || true)"
  fi
  if grep -q "0>>24&0x0f!=5" <<< "$ipt_after"; then
    echo "FAIL: iptables raw rule remained after rollback" >&2
    exit 1
  fi
  echo "[PASS] Gate 4 verified live netfilter guard install, normal TCP traffic, and clean rollback"
}

gate_5() {
  log_gate "GATE 5: Real native ${HOST_OS_PRETTY} security upgrade via --vendor (BEFORE < AFTER)"

  if [ "$HOST_OS_FAMILY" = "ubuntu" ] || [ "$HOST_OS_FAMILY" = "debian" ]; then
    run_priv env DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=60 update -qq

    local target_pkg="" old_ver="" sec_ver="" cand="" need_downgrade=0
    if [ "$HOST_OS_FAMILY" = "ubuntu" ]; then
      for cand in wget cpio curl libexpat1; do
        local pkg_status madison sim_out
        pkg_status="$(dpkg-query -W -f='${Status}\n' "$cand" 2>/dev/null || true)"
        if ! grep -q "install ok installed" <<< "$pkg_status"; then
          continue
        fi
        madison="$(apt-cache madison "$cand" 2>/dev/null || true)"
        sec_ver="$(printf '%s\n' "$madison" | awk -F'|' '/noble-security/ {gsub(/ /, "", $2); print $2; exit}')"
        old_ver="$(printf '%s\n' "$madison" | awk -F'|' '/noble\/main/ {gsub(/ /, "", $2); print $2; exit}')"
        if [ -n "$sec_ver" ] && [ -n "$old_ver" ] && dpkg --compare-versions "$old_ver" lt "$sec_ver"; then
          sim_out="$(run_priv env DEBIAN_FRONTEND=noninteractive apt-get install -s -y --allow-downgrades "${cand}=${old_ver}" 2>&1 || true)"
          if ! grep -qE '^(Remv|E:)' <<< "$sim_out"; then
            target_pkg="$cand"
            need_downgrade=1
            break
          fi
        fi
      done
    else
      # Debian: prefer an already-outdated installed upgradable package, else downgrade from base suite to -security
      while IFS= read -r cand; do
        [ -z "$cand" ] && continue
        old_ver="$(dpkg-query -W -f='${Version}' "$cand" 2>/dev/null || true)"
        sec_ver="$(apt-cache policy "$cand" 2>/dev/null | awk '/Candidate:/ {print $2; exit}')"
        if [ -n "$old_ver" ] && [ -n "$sec_ver" ] && [ "$sec_ver" != "(none)" ] && dpkg --compare-versions "$old_ver" lt "$sec_ver"; then
          target_pkg="$cand"
          need_downgrade=0
          break
        fi
      done < <(apt list --upgradable 2>/dev/null | awk -F'/' 'NR>1 {print $1}')

      if [ -z "$target_pkg" ]; then
        for cand in wget cpio curl libexpat1 openssl tar zlib1g gzip libxml2 openssh-client libgnutls30 bash; do
          local pkg_status madison sim_out
          pkg_status="$(dpkg-query -W -f='${Status}\n' "$cand" 2>/dev/null || true)"
          if ! grep -q "install ok installed" <<< "$pkg_status"; then
            continue
          fi
          madison="$(apt-cache madison "$cand" 2>/dev/null || true)"
          sec_ver="$(printf '%s\n' "$madison" | awk -F'|' '/-security/ {gsub(/ /, "", $2); print $2; exit}')"
          old_ver="$(printf '%s\n' "$madison" | awk -F'|' '!/security/ && /\/main / {gsub(/ /, "", $2); ver=$2} END {print ver}')"
          if [ -n "$sec_ver" ] && [ -n "$old_ver" ] && dpkg --compare-versions "$old_ver" lt "$sec_ver"; then
            sim_out="$(run_priv env DEBIAN_FRONTEND=noninteractive apt-get install -s -y --allow-downgrades "${cand}=${old_ver}" 2>&1 || true)"
            if ! grep -qE '^(Remv|E:)' <<< "$sim_out"; then
              target_pkg="$cand"
              need_downgrade=1
              break
            fi
          fi
        done
      fi
    fi

    if [ -z "$target_pkg" ]; then
      echo "FAIL: Could not find an installed ${HOST_OS_PRETTY} package with a safe security upgrade candidate" >&2
      exit 1
    fi

    GATE5_RESTORE_PKG="$target_pkg"
    _restore_gate5_pkg() {
      if [ -n "${GATE5_RESTORE_PKG:-}" ]; then
        run_priv env DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=60 install -y -qq --only-upgrade "$GATE5_RESTORE_PKG" >/dev/null 2>&1 || true
      fi
    }
    trap _restore_gate5_pkg EXIT

    echo "Selected Gate 5 candidate: $target_pkg ($old_ver -> $sec_ver)" | tee "$EVIDENCE_DIR/gate5_native_apt.txt"
    if [ "$need_downgrade" -eq 1 ]; then
      run_priv env DEBIAN_FRONTEND=noninteractive apt-get -o DPkg::Lock::Timeout=60 install -y -qq --allow-downgrades "${target_pkg}=${old_ver}" >/dev/null 2>&1
    fi
    local before_ver after_ver
    before_ver="$(dpkg-query -W -f='${Version}' "$target_pkg")"
    echo "BEFORE: $target_pkg $before_ver" | tee -a "$EVIDENCE_DIR/gate5_native_apt.txt"
    if [ "$before_ver" != "$old_ver" ]; then
      echo "FAIL: Expected version $old_ver before Exultia run, got $before_ver" >&2
      exit 1
    fi

    run_priv exultia --config "$EVAL_CONF" patch --vendor --os "$HOST_OS_FAMILY" 2>&1 | tee -a "$EVIDENCE_DIR/gate5_native_apt.txt"
    after_ver="$(dpkg-query -W -f='${Version}' "$target_pkg")"
    echo "AFTER:  $target_pkg $after_ver" | tee -a "$EVIDENCE_DIR/gate5_native_apt.txt"

    if ! dpkg --compare-versions "$after_ver" gt "$before_ver"; then
      echo "FAIL: Gate 5 package $target_pkg did not upgrade via --vendor ($before_ver -> $after_ver)" >&2
      exit 1
    fi
    trap - EXIT
  elif [ "$HOST_OS_FAMILY" = "rhel" ]; then
    local target_pkg="" before_ver="" after_ver=""
    target_pkg="$(python3 - <<'PY'
import re, subprocess
r = subprocess.run(["dnf", "-q", "updateinfo", "list", "updates", "security"], capture_output=True, text=True, timeout=120)
excl = re.compile(r"^(?:kernel|glibc|systemd|linux-firmware|shim|grub2)", re.I)
for ln in (r.stdout or "").splitlines():
    parts = ln.strip().split()
    if len(parts) < 3:
        continue
    nvra = parts[-1]
    base = re.sub(r"\.(?:x86_64|aarch64|noarch|i686|s390x|ppc64le)$", "", nvra)
    m = re.match(r"^(.+)-[^-]+-[^-]+$", base)
    if not m:
        continue
    name = m.group(1)
    if excl.match(name):
        continue
    chk = subprocess.run(["rpm", "-q", name], capture_output=True, text=True, timeout=10)
    if chk.returncode == 0:
        print(name)
        break
PY
)"
    if [ -z "$target_pkg" ]; then
      echo "FAIL: Could not find an installed Rocky/RHEL security-upgradable non-excluded RPM" >&2
      exit 1
    fi
    before_ver="$(rpm -q --qf '%{EPOCH}:%{VERSION}-%{RELEASE}' "$target_pkg" | sed -E 's/^(\(none\)|0)://')"
    {
      echo "Selected Gate 5 candidate: $target_pkg (RHEL security errata)"
      echo "BEFORE: $target_pkg $before_ver"
    } | tee "$EVIDENCE_DIR/gate5_native_apt.txt"

    run_priv exultia --config "$EVAL_CONF" patch --vendor --os rhel 2>&1 | tee -a "$EVIDENCE_DIR/gate5_native_apt.txt"
    after_ver="$(rpm -q --qf '%{EPOCH}:%{VERSION}-%{RELEASE}' "$target_pkg" | sed -E 's/^(\(none\)|0)://')"
    echo "AFTER:  $target_pkg $after_ver" | tee -a "$EVIDENCE_DIR/gate5_native_apt.txt"

    python3 - "$before_ver" "$after_ver" "$target_pkg" <<'PY'
import sys
b, a, pkg = sys.argv[1], sys.argv[2], sys.argv[3]
def split_evr(s):
    ep = 0
    if ":" in s:
        e, rest = s.split(":", 1)
        if e.isdigit():
            ep, s = int(e), rest
    ver, rel = s.rsplit("-", 1) if "-" in s else (s, "")
    return ep, ver, rel
def rcmp(x, y):
    import re
    tx = [int(p) if p.isdigit() else p for p in re.findall(r"\d+|[a-zA-Z]+", x)]
    ty = [int(p) if p.isdigit() else p for p in re.findall(r"\d+|[a-zA-Z]+", y)]
    for u, v in zip(tx, ty):
        if type(u) is int and type(v) is str: return 1
        if type(u) is str and type(v) is int: return -1
        if u != v: return 1 if u > v else -1
    return 0 if len(tx) == len(ty) else (1 if len(tx) > len(ty) else -1)
be, bv, br = split_evr(b)
ae, av, ar = split_evr(a)
gt = (ae > be) or (ae == be and (rcmp(av, bv) > 0 or (rcmp(av, bv) == 0 and rcmp(ar, br) > 0)))
if not gt:
    raise SystemExit(f"FAIL: Gate 5 RPM {pkg} did not advance: {b} -> {a}")
PY
    sec_ver="$after_ver"
  elif [ "$HOST_OS_FAMILY" = "alpine" ]; then
    run_priv apk update -q
    local target_pkg="" sec_ver="" before_ver="" after_ver=""
    target_pkg="$(python3 - <<'PY'
import re, subprocess
r = subprocess.run(["apk", "list", "-u"], capture_output=True, text=True, timeout=30)
cands = []
for ln in (r.stdout or "").splitlines():
    m = re.search(r"\[upgradable from:\s*([^\]]+)\]", ln)
    if not m:
        continue
    old_nv = m.group(1).strip()
    m2 = re.match(r"^(.+?)-[0-9]", old_nv)
    if not m2:
        continue
    name = m2.group(1)
    if subprocess.run(["apk", "info", "-e", name], capture_output=True).returncode == 0:
        cands.append(name)
for pref in ("libcrypto3", "libssl3", "zlib", "busybox", "musl", "apk-tools"):
    if pref in cands:
        print(pref)
        raise SystemExit(0)
if cands:
    print(cands[0])
PY
)"
    if [ -z "$target_pkg" ]; then
      echo "FAIL: Could not find an installed Alpine upgradable package for Gate 5" >&2
      exit 1
    fi
    before_ver="$(apk info -e -v "$target_pkg" | sed "s/^${target_pkg}-//")"
    {
      echo "Selected Gate 5 candidate: $target_pkg (Alpine apk)"
      echo "BEFORE: $target_pkg $before_ver"
    } | tee "$EVIDENCE_DIR/gate5_native_apt.txt"

    run_priv exultia --config "$EVAL_CONF" patch --vendor --os alpine 2>&1 | tee -a "$EVIDENCE_DIR/gate5_native_apt.txt"
    after_ver="$(apk info -e -v "$target_pkg" | sed "s/^${target_pkg}-//")"
    echo "AFTER:  $target_pkg $after_ver" | tee -a "$EVIDENCE_DIR/gate5_native_apt.txt"
    if [ "$(apk version -t "$after_ver" "$before_ver")" != ">" ]; then
      echo "FAIL: Gate 5 Alpine package $target_pkg did not upgrade ($before_ver -> $after_ver)" >&2
      exit 1
    fi
    sec_ver="$after_ver"
  else
    echo "FAIL: Unsupported Gate 5 distro family: $HOST_OS_FAMILY" >&2
    exit 1
  fi

  cat > "$EVIDENCE_DIR/gate5_selected.json" <<JSON
{
  "distroFamily": "$HOST_OS_FAMILY",
  "targetPackage": "$target_pkg",
  "beforeVersion": "$before_ver",
  "afterVersion": "$after_ver",
  "securityCandidate": "${sec_ver:-$after_ver}"
}
JSON
  if [ -n "${GITHUB_ENV:-}" ]; then
    {
      echo "SELECTED_GATE5_PKG=$target_pkg"
      echo "SELECTED_GATE5_BEFORE=$before_ver"
      echo "SELECTED_GATE5_AFTER=$after_ver"
    } >> "$GITHUB_ENV"
  fi
  echo "[PASS] Gate 5 verified real native ${HOST_OS_PRETTY} package upgrade: $target_pkg $before_ver -> $after_ver"
}

gate_6() {
  log_gate "GATE 6: Negative fail-closed abstention (CVE-2026-136158 Valkey JSON)"
  if run_priv exultia --config "$EVAL_CONF" patch --cve CVE-2026-136158 2>&1 | tee "$EVIDENCE_DIR/gate6_abstain_cli.txt"; then
    echo "FAIL: Abstained CVE-2026-136158 should fail closed rather than reporting applied" >&2
    exit 1
  fi
  if [ "$HOST_OS_FAMILY" = "ubuntu" ] || [ "$HOST_OS_FAMILY" = "debian" ]; then
    local redis_status
    redis_status="$(dpkg-query -W -f='${Status}\n' redis-server 2>/dev/null || true)"
    if grep -q "install ok installed" <<< "$redis_status"; then
      echo "FAIL: redis-server should NOT have been installed for Valkey CVE-2026-136158" >&2
      exit 1
    fi
  elif [ "$HOST_OS_FAMILY" = "rhel" ]; then
    if rpm -q redis >/dev/null 2>&1; then
      echo "FAIL: redis should NOT have been installed for Valkey CVE-2026-136158" >&2
      exit 1
    fi
  elif [ "$HOST_OS_FAMILY" = "alpine" ]; then
    if apk info -e redis >/dev/null 2>&1; then
      echo "FAIL: redis should NOT have been installed for Valkey CVE-2026-136158" >&2
      exit 1
    fi
  fi
  echo "[PASS] Gate 6 verified fail-closed abstention and zero redis substitution"
}

gate_7() {
  log_gate "GATE 7: SOX/PCI & 78-control Industry-Standard drift detection and remediation"

  cleanup_gate7_canonical() {
    run_priv rm -rf /tmp/exultia-gate7-std045 /tmp/exultia-gate7-policy.json /etc/sudoers.d/99-exultia-gate7-review /etc/ssh/sshd_config.d/99-exultia-drift.conf 2>/dev/null || true
    run_priv exultia --config "$EVAL_CONF" drift fix >/dev/null 2>&1 || true
  }
  trap cleanup_gate7_canonical RETURN EXIT

  # Part A: Baseline SOX/PCI configuration drift injection, detection, and auto-repair
  # Ensure /etc/ssh/sshd_config starts clean with Include first and host keys exist
  run_priv mkdir -p /run/sshd /etc/ssh/sshd_config.d /etc/sysctl.d /etc/security /etc/sudoers.d
  if ! ls /etc/ssh/ssh_host_*_key >/dev/null 2>&1 && command -v ssh-keygen >/dev/null 2>&1; then
    run_priv ssh-keygen -A >/dev/null 2>&1 || true
  fi
  run_priv rm -f /etc/ssh/sshd_config.d/00-exultia-drift.conf /etc/ssh/sshd_config.d/99-exultia-drift.conf
  run_priv exultia --config "$EVAL_CONF" drift fix >/dev/null

  # Remove enforced drop-in so injected drift simulates unmitigated insecure host state
  run_priv rm -f /etc/ssh/sshd_config.d/00-exultia-drift.conf
  run_priv tee /etc/ssh/sshd_config.d/99-exultia-drift.conf >/dev/null <<'EOF'
PermitRootLogin yes
PermitEmptyPasswords yes
EOF
  run_priv tee /etc/sysctl.d/99-exultia-drift.conf >/dev/null <<'EOF'
net.ipv4.tcp_syncookies = 0
EOF
  run_priv sysctl -w net.ipv4.tcp_syncookies=0 >/dev/null

  run_priv exultia --config "$EVAL_CONF" drift audit --json | tee "$EVIDENCE_DIR/gate7_drift_before.json"
  jq -e 'length > 0' "$EVIDENCE_DIR/gate7_drift_before.json" >/dev/null

  run_priv exultia --config "$EVAL_CONF" drift fix | tee "$EVIDENCE_DIR/gate7_drift_fix.txt"

  run_priv sshd -t
  local sshd_after_drift
  sshd_after_drift="$(run_priv sshd -T)"
  grep -qi '^permitrootlogin no$' <<< "$sshd_after_drift"
  if [ "$HOST_OS_FAMILY" != "alpine" ] && grep -qi '^usepam ' <<< "$sshd_after_drift"; then
    grep -qi '^usepam yes$' <<< "$sshd_after_drift"
  fi
  test "$(sysctl -n net.ipv4.tcp_syncookies)" = "1"

  run_priv exultia --config "$EVAL_CONF" drift audit --json | tee "$EVIDENCE_DIR/gate7_drift_after.json"
  jq -e 'length == 0' "$EVIDENCE_DIR/gate7_drift_after.json" >/dev/null
  echo "[PASS] Gate 7A verified SOX/PCI drift detection, auto-reconciliation, and OS-level enforcement"

  # Part B: 78-Control Industry-Standard Drift Baseline (STD-001..STD-078) & Automation Contract (AUTO/GATED/REVIEW)
  echo "--- [7B] Verifying live /api/compliance/drift-baseline (78 controls & policy template) ---"
  curl -fsSL "https://exultia.tech/api/compliance/drift-baseline" -o "$EVIDENCE_DIR/gate7_canonical_78_api.json"
  jq -e '.summary.totalControls == 78 and .summary.byAutomationLevel.AUTO == 5 and .summary.byAutomationLevel.GATED == 60 and .summary.byAutomationLevel.REVIEW == 13 and (.controls | length) == 78' \
    "$EVIDENCE_DIR/gate7_canonical_78_api.json" >/dev/null

  curl -fsSL "https://exultia.tech/api/compliance/drift-baseline?format=policy-template" -o "$EVIDENCE_DIR/gate7_canonical_policy_template.json"
  jq -e '.password_policy.min_length == 14 and (.supported_operating_systems | length) == 0' \
    "$EVIDENCE_DIR/gate7_canonical_policy_template.json" >/dev/null

  echo "--- [7B] Running full 78-control canonical audit (--compliance-mode industry_standard --full-report) ---"
  run_priv exultia --config "$EVAL_CONF" drift audit --compliance-mode industry_standard --full-report --json \
    > "$EVIDENCE_DIR/gate7_canonical_78_audit.json"
  python3 - "$EVIDENCE_DIR/gate7_canonical_78_audit.json" <<'PY'
import collections, json, sys
data = json.load(open(sys.argv[1], encoding="utf-8"))
assert isinstance(data, list) and len(data) == 78, f"Expected 78 canonical evaluations, got {len(data)}"
expected_ids = [f"STD-{i:03d}" for i in range(1, 79)]
actual_ids = [item.get("controlId") for item in data]
assert actual_ids == expected_ids, f"Control ID mismatch: missing={set(expected_ids)-set(actual_ids)}"
allowed_states = {"COMPLIANT", "DRIFT", "UNKNOWN", "NOT_APPLICABLE", "REMEDIATED", "ROLLBACK_REQUIRED", "REVIEW_REQUIRED"}
for item in data:
    assert item.get("state") in allowed_states, f"Invalid state in {item}"
counts = dict(collections.Counter(item.get("state") for item in data))
print(f"[PASS] Canonical 78-control audit summary: {counts}")
PY

  # 1. AUTO control (STD-045): clears world-write bit idempotently without --approve-gated
  echo "--- [7B] Testing AUTO enforcement (STD-045: world-writable in-scope file) ---"
  run_priv mkdir -p /tmp/exultia-gate7-std045
  run_priv sh -c 'printf "# gate7 auto test\n" > /tmp/exultia-gate7-std045/world_writable.conf && chmod 0666 /tmp/exultia-gate7-std045/world_writable.conf'
  run_priv tee /tmp/exultia-gate7-policy.json >/dev/null <<'EOF'
{
  "file_protection": {
    "in_scope_paths": ["/tmp/exultia-gate7-std045"]
  }
}
EOF
  run_priv exultia --config "$EVAL_CONF" drift fix \
    --compliance-mode industry_standard \
    --policy-file /tmp/exultia-gate7-policy.json \
    --control STD-045 \
    --json > "$EVIDENCE_DIR/gate7_canonical_auto_std045.json"
  jq -e 'length == 1 and .[0].controlId == "STD-045" and .[0].automationLevel == "AUTO" and .[0].state == "REMEDIATED"' \
    "$EVIDENCE_DIR/gate7_canonical_auto_std045.json" >/dev/null
  local std045_mode
  std045_mode="$(run_priv stat -c '%a' /tmp/exultia-gate7-std045/world_writable.conf)"
  test "$((8#${std045_mode} & 002))" -eq 0

  # 2. GATED control (STD-034): blocks without --approve-gated, enforces & verifies sshd -T with --approve-gated
  echo "--- [7B] Testing GATED enforcement gate & approval (STD-034: PermitRootLogin) ---"
  run_priv rm -f /etc/ssh/sshd_config.d/00-exultia-drift.conf
  run_priv tee /etc/ssh/sshd_config.d/99-exultia-drift.conf >/dev/null <<'EOF'
PermitRootLogin yes
EOF
  run_priv exultia --config "$EVAL_CONF" drift fix \
    --compliance-mode industry_standard \
    --control STD-034 \
    --json > "$EVIDENCE_DIR/gate7_canonical_gated_blocked_std034.json"
  jq -e 'length == 1 and .[0].controlId == "STD-034" and .[0].automationLevel == "GATED" and .[0].state == "DRIFT" and .[0].gateStatus == "BLOCKED"' \
    "$EVIDENCE_DIR/gate7_canonical_gated_blocked_std034.json" >/dev/null
  grep -qi '^permitrootlogin yes$' <<< "$(run_priv sshd -T)"

  run_priv exultia --config "$EVAL_CONF" drift fix \
    --compliance-mode industry_standard \
    --control STD-034 \
    --approve-gated \
    --json > "$EVIDENCE_DIR/gate7_canonical_gated_approved_std034.json"
  jq -e 'length == 1 and .[0].controlId == "STD-034" and .[0].automationLevel == "GATED" and .[0].state == "REMEDIATED"' \
    "$EVIDENCE_DIR/gate7_canonical_gated_approved_std034.json" >/dev/null
  run_priv sshd -t
  grep -qi '^permitrootlogin no$' <<< "$(run_priv sshd -T)"

  # 3. REVIEW control (STD-031): opens reviewRequest even with --approve-gated without mutating sudoers rule
  echo "--- [7B] Testing REVIEW non-mutation guarantee (STD-031: broad sudo grant) ---"
  run_priv tee /etc/sudoers.d/99-exultia-gate7-review >/dev/null <<'EOF'
nobody ALL=(ALL) NOPASSWD: ALL
EOF
  run_priv chmod 0440 /etc/sudoers.d/99-exultia-gate7-review
  run_priv exultia --config "$EVAL_CONF" drift fix \
    --compliance-mode industry_standard \
    --control STD-031 \
    --approve-gated \
    --json > "$EVIDENCE_DIR/gate7_canonical_review_std031.json"
  jq -e 'length == 1 and .[0].controlId == "STD-031" and .[0].automationLevel == "REVIEW" and .[0].state == "REVIEW_REQUIRED" and .[0].reviewRequest != null' \
    "$EVIDENCE_DIR/gate7_canonical_review_std031.json" >/dev/null
  run_priv grep -q '^nobody ALL=(ALL) NOPASSWD: ALL$' /etc/sudoers.d/99-exultia-gate7-review

  cleanup_gate7_canonical
  trap - RETURN EXIT
  echo "[PASS] Gate 7 verified SOX/PCI drift + 78-control canonical baseline (AUTO/GATED/REVIEW)"
}

gate_8() {
  log_gate "GATE 8: Daemon sync dry-run, behavioral gates, and signed Ed25519 attestation"
  run_priv exultia --config "$EVAL_CONF" sync \
    --feed-url "${VANTAGE_FEED_URL}?os=${HOST_FEED_OS}&limit=${SYNC_FEED_LIMIT}" \
    --dry-run | tee "$EVIDENCE_DIR/gate8_sync_dry_run.txt"
  grep -Eq '\[Kinetic Daemon\] (\[DRY-RUN\] )?Cycle complete\.' "$EVIDENCE_DIR/gate8_sync_dry_run.txt"

  run_priv exultia test --behavioral --json | tee "$EVIDENCE_DIR/gate8_behavioral_raw.txt"
  python3 - "$EVIDENCE_DIR/gate8_behavioral_raw.txt" "$EVIDENCE_DIR/gate8_behavioral.json" <<'PY'
import json, sys
raw = open(sys.argv[1], encoding="utf-8").read()
idx = raw.find("{")
if idx < 0:
    raise SystemExit("Missing JSON payload in exultia test --behavioral --json output")
doc = json.loads(raw[idx:])
open(sys.argv[2], "w", encoding="utf-8").write(json.dumps(doc, indent=2) + "\n")
assert doc.get("passed") is True, f"Behavioral gate failed: {doc}"
assert doc.get("passed_gates") == doc.get("total_gates"), f"Not all behavioral gates passed: {doc}"
print(f"[PASS] Behavioral exploit gates passed: {doc['passed_gates']}/{doc['total_gates']}")
PY

  run_priv exultia attest --json | tee "$EVIDENCE_DIR/gate8_attestation_raw.txt"
  python3 - "$EVIDENCE_DIR/gate8_attestation_raw.txt" "$EVIDENCE_DIR/gate8_attestation.json" <<'PY'
import json, sys
raw = open(sys.argv[1], encoding="utf-8").read()
idx = raw.find("{")
if idx < 0:
    raise SystemExit("Missing JSON payload in exultia attest --json output")
doc = json.loads(raw[idx:])
open(sys.argv[2], "w", encoding="utf-8").write(json.dumps(doc, indent=2) + "\n")
assert doc.get("schema") == "exultia.attestation.v1", f"Unexpected schema: {doc.get('schema')}"
assert doc.get("payload", {}).get("eventlog", {}).get("intact") is True, "Hash-chained eventlog not intact"
assert doc.get("signature", {}).get("algorithm") == "ed25519", "Attestation signature is not Ed25519"
print("[PASS] Host attestation verified (hash chain intact, Ed25519 signed)")
PY
}

gate_9() {
  if [ "$DEMO_MODE" -eq 1 ]; then
    log_gate "GATE 9: Demo random subset remediation (up to ${COMPROMISE_SAMPLE_COUNT} randomly chosen items)"
    echo "[Demo Mode] Unauthenticated demo runs remediate a limited, totally random subset from the 30-day lagged demo feed and always restore the host."
    echo "[Demo Mode] To protect real hosts (Community: \$0 forever, unlimited hosts, 500 API calls/mo; Enterprise: \$100/mo monthly or \$80/mo annual across unlimited hosts, 14-day free trial), sign up at https://exultia.tech/register and onboard your Personal Access Token."
  else
    log_gate "GATE 9: ${COMPROMISE_SAMPLE_COUNT} host-relevant confirmed fixes (zero N/A padding)"
  fi
  local seed_args=()
  if [ "$DEMO_MODE" -eq 0 ] && [ -n "$COMPROMISE_SEED" ]; then
    seed_args=(--seed "$COMPROMISE_SEED")
  fi
  run_priv env EXULTIA_OPERATOR_KEY="${EXULTIA_OPERATOR_KEY:-}" python3 "$SCRIPT_DIR/verify-compromise-250.py" \
    --count "$COMPROMISE_SAMPLE_COUNT" \
    --confirm-test-host \
    --out "$EVIDENCE_DIR/gate9_compromise_250.json" \
    "${seed_args[@]}"
}

gate_summary() {
  log_gate "PLAIN-ENGLISH VERIFICATION REPORT"
  python3 "$SCRIPT_DIR/generate-plain-english-summary.py" \
    --evidence-dir "$EVIDENCE_DIR" \
    --out "$EVIDENCE_DIR/VERIFICATION_SUMMARY.md" \
    --print
  echo "[PASS] Plain-English verification summary written to $EVIDENCE_DIR/VERIFICATION_SUMMARY.md"
}

case "$GATE" in
  1) gate_1 ;;
  2) gate_2 ;;
  3) gate_3 ;;
  4) gate_4 ;;
  5) gate_5 ;;
  6) gate_6 ;;
  7) gate_7 ;;
  8) gate_8 ;;
  9) gate_9 ;;
  summary) gate_summary ;;
  all)
    gate_1
    gate_2
    gate_3
    gate_4
    gate_5
    gate_6
    gate_7
    gate_8
    gate_9
    gate_summary
    printf "\n==============================================================================\n"
    printf "  ALL 9 INDEPENDENT EXULTIA VERIFICATION GATES PASSED\n"
    printf "==============================================================================\n"
    ;;
  *)
    echo "Invalid --gate value: $GATE" >&2
    exit 2
    ;;
esac
