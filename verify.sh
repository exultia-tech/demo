#!/bin/sh
# Exultia Zero-Friction Product Verification Entrypoint
# Supports Ubuntu 24.04, Debian 12, Rocky Linux 9 / RHEL, and Alpine Linux 3.21.
set -eu

REPO_URL="https://github.com/exultia-tech/demo.git"
MODE="quick"
CLEANUP=0
GATE="all"
CONTAINER_TARGET=""
PROXY_URL="${EXULTIA_PROXY:-${EXULTIA_HTTPS_PROXY:-${EXULTIA_HTTP_PROXY:-${HTTPS_PROXY:-${https_proxy:-${HTTP_PROXY:-${http_proxy:-}}}}}}}"
NO_PROXY_LIST="${EXULTIA_NO_PROXY:-${NO_PROXY:-${no_proxy:-}}}"
CA_BUNDLE_PATH="${EXULTIA_CA_BUNDLE:-${EXULTIA_CA_CERT:-${EXULTIA_SERVER_CA_CERT:-${CURL_CA_BUNDLE:-${REQUESTS_CA_BUNDLE:-}}}}}"

usage() {
  cat <<'EOF'
Exultia Verification Runner

Usage:
  curl -fsSL https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | sudo sh
  curl -fsSL https://raw.githubusercontent.com/exultia-tech/demo/main/verify.sh | sudo sh -s -- --cleanup

  ./verify.sh [--quick] [--cleanup] [--proxy <URL>] [--no-proxy <LIST>] [--ca-cert <PATH>]
  ./verify.sh --full [--gate <1..9|all>] [--proxy <URL>] [--no-proxy <LIST>] [--ca-cert <PATH>]
  ./verify.sh --container <ubuntu|debian|rocky|alpine|all> [--gate <1..9|all>]
  ./verify.sh --uninstall

Modes:
  --quick                Safe ~60s live verification on this Linux host (default):
                           1. Install + SHA-256 + Ed25519 SLSA provenance check
                           2. Service & config verification (systemd / OpenRC / daemon)
                           3. Live Vantage feed search & abstention check
                           4. Read-only SOX/PCI & 78-control Industry-Standard drift audit
                           5. Vendor-native update dry-run (--vendor --dry-run)
                           6. Live daemon sync & single-cycle dry-run
                           7. Hash-chained event log & Ed25519 attestation check
  --cleanup              Remove Exultia binary, config, state, and service after verification
  --uninstall            Uninstall Exultia only (without running checks)
  --proxy <URL>          Outbound HTTP/HTTPS proxy URL for curl, install.sh, and daemon
  --no-proxy <LIST>      Comma-separated bypass hosts/domains/CIDRs for proxy routing
  --ca-cert <PATH>       Custom corporate root CA file or cert directory (also --ca-bundle, --cacert)
  --full                 Install audit dependencies & run the full 9-gate stress suite
                         (recommended on a disposable Linux VM; mutates/restores OS controls)
  --container <target>   Run the full 9-gate suite inside a clean privileged Docker/Podman
                         container (ubuntu, debian, rocky, alpine, or all)
  --gate <N|all>         Run a specific gate (1-9) when using --full or --container
  -h, --help             Show this help message
EOF
}

while [ "$#" -gt 0 ]; do
  case "$1" in
    --quick)
      MODE="quick"
      shift
      ;;
    --cleanup)
      CLEANUP=1
      shift
      ;;
    --uninstall|--cleanup-only)
      MODE="uninstall"
      shift
      ;;
    --proxy)
      PROXY_URL="${2:?missing value for --proxy}"
      shift 2
      ;;
    --proxy=*)
      PROXY_URL="${1#*=}"
      shift
      ;;
    --no-proxy)
      NO_PROXY_LIST="${2:?missing value for --no-proxy}"
      shift 2
      ;;
    --no-proxy=*)
      NO_PROXY_LIST="${1#*=}"
      shift
      ;;
    --ca-cert|--ca-bundle|--cacert)
      CA_BUNDLE_PATH="${2:?missing value for $1}"
      shift 2
      ;;
    --ca-cert=*|--ca-bundle=*|--cacert=*)
      CA_BUNDLE_PATH="${1#*=}"
      shift
      ;;
    --full)
      MODE="full"
      shift
      ;;
    --gate)
      GATE="${2:?missing value for --gate}"
      shift 2
      ;;
    --gate=*)
      GATE="${1#*=}"
      shift
      ;;
    --container)
      MODE="container"
      CONTAINER_TARGET="${2:?missing distro for --container (ubuntu|debian|rocky|alpine|all)}"
      shift 2
      ;;
    --container=*)
      MODE="container"
      CONTAINER_TARGET="${1#*=}"
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "Unknown option: $1" >&2
      usage >&2
      exit 2
      ;;
  esac
done

if [ -n "$CA_BUNDLE_PATH" ]; then
  if [ ! -e "$CA_BUNDLE_PATH" ] || [ ! -r "$CA_BUNDLE_PATH" ]; then
    echo "Error: Corporate root CA path not found or unreadable: $CA_BUNDLE_PATH" >&2
    exit 1
  fi
  export EXULTIA_CA_BUNDLE="$CA_BUNDLE_PATH"
fi
if [ -n "$PROXY_URL" ]; then
  export EXULTIA_PROXY="$PROXY_URL"
  export HTTP_PROXY="$PROXY_URL" http_proxy="$PROXY_URL"
  export HTTPS_PROXY="$PROXY_URL" https_proxy="$PROXY_URL"
fi
if [ -n "$NO_PROXY_LIST" ]; then
  export EXULTIA_NO_PROXY="$NO_PROXY_LIST"
  export NO_PROXY="$NO_PROXY_LIST" no_proxy="$NO_PROXY_LIST"
fi

curl_net_fetch() {
  _url="$1"
  if [ -n "$CA_BUNDLE_PATH" ]; then
    if [ -d "$CA_BUNDLE_PATH" ]; then
      set -- --capath "$CA_BUNDLE_PATH"
    else
      set -- --cacert "$CA_BUNDLE_PATH"
    fi
  else
    set --
  fi
  if [ -n "$PROXY_URL" ]; then
    set -- "$@" --proxy "$PROXY_URL"
  fi
  if [ -n "$NO_PROXY_LIST" ]; then
    set -- "$@" --noproxy "$NO_PROXY_LIST"
  fi
  curl -fsSL "$@" "$_url"
}

run_priv() {
  if [ "$(id -u)" -eq 0 ]; then
    "$@"
  elif command -v sudo >/dev/null 2>&1; then
    sudo "$@"
  else
    echo "Error: root privileges (or sudo) are required for this action." >&2
    exit 1
  fi
}

cleanup_exultia() {
  echo ""
  echo "[Cleanup] Removing Exultia service, binary, and state..."
  if command -v systemctl >/dev/null 2>&1; then
    run_priv systemctl disable --now exultia >/dev/null 2>&1 || true
    run_priv rm -f /etc/systemd/system/exultia.service
    run_priv systemctl daemon-reload >/dev/null 2>&1 || true
  fi
  if command -v rc-service >/dev/null 2>&1; then
    run_priv rc-service exultia stop >/dev/null 2>&1 || true
  fi
  if command -v rc-update >/dev/null 2>&1; then
    run_priv rc-update del exultia default >/dev/null 2>&1 || true
  fi
  run_priv pkill -f "/usr/local/bin/exultia" >/dev/null 2>&1 || true
  run_priv pkill -f "/var/lib/exultia/.runtime" >/dev/null 2>&1 || true
  sleep 1
  run_priv pkill -9 -f "/usr/local/bin/exultia" >/dev/null 2>&1 || true
  run_priv pkill -9 -f "/var/lib/exultia/.runtime" >/dev/null 2>&1 || true
  sleep 1
  run_priv rm -rf /usr/local/bin/exultia /usr/local/bin/xul /etc/exultia /var/log/exultia /etc/init.d/exultia /run/exultia.pid
  run_priv rm -rf /var/lib/exultia 2>/dev/null || { sleep 2; run_priv pkill -9 -f "/var/lib/exultia" >/dev/null 2>&1 || true; run_priv rm -rf /var/lib/exultia; }
  echo "[Cleanup] Complete."
}

detect_distro() {
  if [ -r /etc/os-release ]; then
    # shellcheck disable=SC1091
    . /etc/os-release 2>/dev/null || true
  fi
  printf '%s' "${ID:-unknown}" | tr '[:upper:]' '[:lower:]'
}

has_feed_fallback() {
  printf '%s' "$1" | grep -qiE "Upstream feed unreachable|Could not reach live feed"
}

pass_count=0
fail_count=0

mark_pass() {
  pass_count=$((pass_count + 1))
  printf "[PASS] %s\n" "$1"
}

mark_fail() {
  fail_count=$((fail_count + 1))
  printf "[FAIL] %s\n" "$1" >&2
}

run_quick() {
  echo "=============================================================================="
  echo "  Exultia 60-Second Live Validation (--quick)"
  echo "  Host OS: $(uname -s) $(uname -m) | Distro: $(detect_distro)"
  echo "=============================================================================="

  if ! command -v curl >/dev/null 2>&1; then
    echo "Error: curl is required. Install curl and ca-certificates first." >&2
    exit 1
  fi

  # 1. Install + SHA-256 + Ed25519 SLSA L2 provenance
  echo ""
  echo "--- [1/7] Installing Exultia & verifying SHA-256 + Ed25519 SLSA L2 provenance ---"
  if curl_net_fetch https://exultia.tech/install.sh | run_priv env EXULTIA_REQUIRE_CHECKSUM=1 EXULTIA_REQUIRE_PROVENANCE=1 \
      EXULTIA_PROXY="$PROXY_URL" EXULTIA_NO_PROXY="$NO_PROXY_LIST" EXULTIA_CA_BUNDLE="$CA_BUNDLE_PATH" \
      HTTP_PROXY="$PROXY_URL" HTTPS_PROXY="$PROXY_URL" NO_PROXY="$NO_PROXY_LIST" sh; then
    bin_mode="$(run_priv stat -c '%a' /usr/local/bin/exultia 2>/dev/null || echo 'missing')"
    conf_mode="$(run_priv stat -c '%a' /etc/exultia/exultia.conf 2>/dev/null || echo 'missing')"
    ver_out="$(run_priv exultia --version 2>&1 || true)"
    if run_priv test -x /usr/local/bin/exultia && [ "$bin_mode" = "700" ] && [ "$conf_mode" = "600" ] && printf '%s' "$ver_out" | grep -qE '[0-9]+\.[0-9]+\.[0-9]+'; then
      mark_pass "Install & provenance verified ($ver_out, binary=0$bin_mode, conf=0$conf_mode)"
    else
      mark_fail "Post-install permission/version check failed (ver=$ver_out bin=$bin_mode conf=$conf_mode)"
    fi
  else
    mark_fail "Exultia install.sh failed"
  fi

  # 2. Daemon & configuration status
  echo ""
  echo "--- [2/7] Inspecting daemon status & sideloaded config ---"
  status_out="$(run_priv exultia status --json 2>&1 || true)"
  if printf '%s' "$status_out" | grep -q '"exultia_version"' && printf '%s' "$status_out" | grep -q '"detected_distro"'; then
    svc_note="background process"
    if command -v systemctl >/dev/null 2>&1 && run_priv systemctl is-active --quiet exultia 2>/dev/null; then
      svc_note="systemd (exultia.service active)"
    elif [ -x /etc/init.d/exultia ]; then
      svc_note="OpenRC (/etc/init.d/exultia present)"
    elif pgrep -f "/usr/local/bin/exultia" >/dev/null 2>&1; then
      svc_note="background daemon active"
    fi
    detected="$(printf '%s' "$status_out" | grep '"detected_distro"' | head -n 1 | tr -d ' ",' | cut -d: -f2)"
    mark_pass "Status OK (distro=${detected:-unknown}, runtime=$svc_note)"
  else
    mark_fail "exultia status --json did not return expected fields"
  fi

  # 3. Live Vantage feed search & abstention check
  echo ""
  echo "--- [3/7] Querying live Vantage feed (exultia search openssl) ---"
  search_out="$(run_priv exultia search openssl 2>&1 || true)"
  printf '%s\n' "$search_out" | head -n 12
  if has_feed_fallback "$search_out"; then
    mark_fail "search fell back to cached/baseline feed instead of live API"
  elif printf '%s' "$search_out" | grep -q "Matches:"; then
    summary_line="$(printf '%s\n' "$search_out" | grep "Matches:" | head -n 1)"
    mark_pass "Live Vantage search succeeded ($summary_line)"
  else
    mark_fail "exultia search openssl returned unexpected output"
  fi

  # 4. Read-only SOX/PCI & 78-control Industry-Standard drift audit
  echo ""
  echo "--- [4/7] Running read-only SOX/PCI & 78-control canonical drift audits ---"
  drift_out="$(run_priv exultia drift audit --json 2>&1 || true)"
  printf '%s\n' "$drift_out" | head -n 12
  canonical_out="$(run_priv exultia drift audit --compliance-mode industry_standard --full-report --json 2>&1 || true)"
  if printf '%s' "$drift_out" | grep -q '\[' && printf '%s' "$drift_out" | grep -q '\]' && \
     printf '%s' "$canonical_out" | grep -q '"STD-001"' && printf '%s' "$canonical_out" | grep -q '"STD-078"'; then
    mark_pass "SOX/PCI & 78-control Industry-Standard drift audit JSON returned cleanly"
  else
    mark_fail "exultia drift audit --json or --compliance-mode industry_standard failed"
  fi

  # 5. Vendor-native OS update dry-run
  echo ""
  echo "--- [5/7] Running vendor-native package dry-run (exultia patch --vendor --dry-run) ---"
  vendor_out="$(run_priv exultia patch --vendor --dry-run 2>&1 || true)"
  printf '%s\n' "$vendor_out" | tail -n 10
  if has_feed_fallback "$vendor_out"; then
    mark_fail "patch --vendor --dry-run fell back from live feed"
  elif printf '%s' "$vendor_out" | grep -qiE "Vendor-Native|Pre-filtered|already"; then
    mark_pass "Vendor-native dry-run completed from live feed"
  else
    mark_fail "patch --vendor --dry-run did not report vendor execution"
  fi

  # 6. Daemon sync & single-cycle dry-run
  echo ""
  echo "--- [6/7] Running sync --dry-run and run --once --dry-run ---"
  sync_out="$(run_priv exultia sync --dry-run 2>&1 || true)"
  run_once_out="$(run_priv exultia run --once --dry-run 2>&1 || true)"
  printf '%s\n' "$run_once_out" | grep -E "Abstained|OS Patch Summary|Cycle complete" | tail -n 6 || true
  if has_feed_fallback "$sync_out" || has_feed_fallback "$run_once_out"; then
    mark_fail "Daemon dry-run fell back from live feed"
  elif printf '%s' "$sync_out" | grep -q "Abstained on" && printf '%s' "$run_once_out" | grep -q "Cycle complete"; then
    mark_pass "Daemon sync & run --once dry-runs verified against live feed"
  else
    mark_fail "Daemon dry-run did not complete expected cycle"
  fi

  # 7. Signed host attestation & hash-chained event log
  echo ""
  echo "--- [7/7] Verifying hash-chained event log & Ed25519 attestation ---"
  attest_out="$(run_priv exultia attest --json 2>&1 || true)"
  if printf '%s' "$attest_out" | grep -q '"exultia.attestation.v1"' && \
     printf '%s' "$attest_out" | grep -qE '"intact"[[:space:]]*:[[:space:]]*true' && \
     printf '%s' "$attest_out" | grep -q '"ed25519"'; then
    mark_pass "Attestation verified (exultia.attestation.v1, eventlog intact, ed25519)"
  else
    mark_fail "exultia attest --json failed validation"
  fi

  if [ "$CLEANUP" -eq 1 ]; then
    cleanup_exultia
  fi

  echo ""
  echo "=============================================================================="
  echo "  Exultia Quick Validation Summary: PASS=$pass_count FAIL=$fail_count"
  echo "=============================================================================="
  echo ""
  echo "Next Step — Protect Real Systems:"
  echo "  This demo runner only evaluates a limited random subset / dry-run and does not secure production hosts."
  echo "  Create a free Exultia account (\$0 forever, unlimited hosts, unlimited real-time access with 120 req/min fair-use burst limit; supported by donations at https://exultia.tech/donate):"
  echo "    https://exultia.tech/register"
  echo "  Create a Personal Access Token under Account -> API & Tokens and bind your host:"
  echo "    sudo xul status --set operator_token=\"exultia_pat_...\""
  echo ""
  [ "$fail_count" -eq 0 ]
}

install_full_prereqs() {
  distro="$(detect_distro)"
  echo "[Setup] Installing independent verification prerequisites for distro '$distro'..."
  case "$distro" in
    ubuntu|debian|kali|raspbian)
      run_priv env DEBIAN_FRONTEND=noninteractive apt-get update -qq
      run_priv env DEBIAN_FRONTEND=noninteractive apt-get install -y -qq --no-install-recommends \
        bash curl ca-certificates git python3 python3-cryptography openssh-server nftables jq procps iproute2 sudo util-linux
      ;;
    rocky|rhel|almalinux|centos|ol|fedora|amzn)
      run_priv dnf install -y -q --allowerasing --setopt=install_weak_deps=False \
        bash curl ca-certificates git openssh-server openssh-clients nftables python3 python3-cryptography jq procps-ng iproute sudo
      ;;
    alpine)
      run_priv apk update -q
      run_priv apk add --no-cache -q \
        bash curl ca-certificates git openssh nftables python3 py3-cryptography jq iproute2 procps sudo coreutils util-linux shadow
      ;;
    *)
      echo "Unsupported distro for automatic prerequisite installation: $distro" >&2
      echo "Supported: Ubuntu 24.04, Debian 12, Rocky/RHEL 9, Alpine 3.21" >&2
      exit 1
      ;;
  esac
  run_priv mkdir -p /run/sshd /etc/ssh /root/.ssh
  run_priv chmod 700 /root/.ssh
  run_priv ssh-keygen -A >/dev/null 2>&1 || true
  if ! run_priv test -s /root/.ssh/authorized_keys; then
    printf '%s\n' "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIExultiaContainerVerifyKeyTestOnly00000000000 exultia-ci@test" | run_priv tee /root/.ssh/authorized_keys >/dev/null
    run_priv chmod 600 /root/.ssh/authorized_keys
  fi
}

resolve_repo_dir() {
  script_dir="$(CDPATH= cd -- "$(dirname -- "$0")" 2>/dev/null && pwd || pwd)"
  if [ -f "$script_dir/scripts/verify-exultia.sh" ]; then
    printf '%s' "$script_dir"
    return 0
  fi
  if [ -f "./scripts/verify-exultia.sh" ]; then
    pwd
    return 0
  fi
  clone_dir="/tmp/exultia-demo"
  if ! command -v git >/dev/null 2>&1; then
    echo "Error: git is required to clone $REPO_URL (or run from inside a cloned repo)." >&2
    return 1
  fi
  rm -rf "$clone_dir"
  git clone --depth=1 "$REPO_URL" "$clone_dir" >&2
  printf '%s' "$clone_dir"
}

run_full() {
  install_full_prereqs
  repo_dir="$(resolve_repo_dir)"
  echo "[Full Suite] Running scripts/verify-exultia.sh --gate $GATE from $repo_dir"
  if [ "$GATE" = "all" ]; then
    bash "$repo_dir/scripts/verify-exultia.sh" --gate all
  else
    bash "$repo_dir/scripts/verify-exultia.sh" --gate "$GATE"
  fi
}

run_one_container() {
  rt="$1"
  repo_dir="$2"
  slug="$3"
  label="$4"
  image="$5"
  setup_cmd="$6"

  ev_dir="$repo_dir/evidence-$slug"
  rm -rf "$ev_dir"
  mkdir -p "$ev_dir"

  echo ""
  echo "=============================================================================="
  echo "  Container Verification: $label ($image)"
  echo "=============================================================================="

  if [ "$GATE" = "all" ]; then
    gate_list="1 2 3 4 5 6 7 8 9"
  else
    gate_list="$GATE"
  fi

  "$rt" run --rm --privileged \
    -v "$repo_dir:/workspace" \
    -w /workspace \
    -e "COMPROMISE_SAMPLE_COUNT=${COMPROMISE_SAMPLE_COUNT:-}" \
    -e "COMPROMISE_SEED=${COMPROMISE_SEED:-}" \
    -e "EXULTIA_OPERATOR_KEY=${EXULTIA_OPERATOR_KEY:-}" \
    -e "DISTRO_SLUG=$slug" \
    -e "DISTRO_LABEL=$label" \
    -e "DISTRO_SETUP_CMD=$setup_cmd" \
    -e "EVIDENCE_DIR=/workspace/evidence-$slug" \
    -e "GATE_LIST=$gate_list" \
    "$image" sh -c '
      set -eu
      sh -c "${DISTRO_SETUP_CMD}"
      cd /workspace
      bash -lc '\''
        set +e
        overall_rc=0
        outcomes=""
        for g in $GATE_LIST; do
          bash scripts/verify-exultia.sh --gate "$g"
          rc=$?
          if [ "$rc" -eq 0 ]; then
            res="success"
          else
            res="failure"
            overall_rc=1
          fi
          outcomes="${outcomes:+${outcomes},}${g}=${res}"
        done
        if [ "$GATE_LIST" = "1 2 3 4 5 6 7 8 9" ]; then
          python3 scripts/generate-plain-english-summary.py \
            --evidence-dir "$EVIDENCE_DIR" \
            --out "$EVIDENCE_DIR/VERIFICATION_SUMMARY.md" \
            --distro-label "$DISTRO_LABEL" \
            --runner-name "Local Container ($DISTRO_SLUG)" \
            --gate-outcomes "$outcomes" \
            --print
        fi
        exit "$overall_rc"
      '\''
    '
  echo "[PASS] Container $label completed cleanly. Evidence saved to: $ev_dir"
}

run_containers() {
  if command -v docker >/dev/null 2>&1; then
    rt="docker"
  elif command -v podman >/dev/null 2>&1; then
    rt="podman"
  else
    echo "Error: docker or podman is required for --container mode." >&2
    exit 1
  fi

  repo_dir="$(resolve_repo_dir)"
  if [ "$CONTAINER_TARGET" = "all" ]; then
    targets="ubuntu debian rocky alpine"
  else
    targets="$CONTAINER_TARGET"
  fi

  for t in $targets; do
    case "$t" in
      ubuntu|ubuntu-24.04)
        run_one_container "$rt" "$repo_dir" "ubuntu-24.04" "Ubuntu 24.04 (noble)" "docker.io/library/ubuntu:24.04" \
          'export DEBIAN_FRONTEND=noninteractive && apt-get update -qq && apt-get install -y -qq --no-install-recommends curl ca-certificates bash python3 python3-cryptography openssh-server nftables jq procps iproute2 sudo util-linux && ssh-keygen -A >/dev/null 2>&1 || true && mkdir -p /root/.ssh && chmod 700 /root/.ssh && echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIExultiaContainerVerifyKeyTestOnly00000000000 exultia-ci@test" > /root/.ssh/authorized_keys && chmod 600 /root/.ssh/authorized_keys'
        ;;
      debian|debian-12)
        run_one_container "$rt" "$repo_dir" "debian-12" "Debian 12 (bookworm)" "docker.io/library/debian:bookworm" \
          'export DEBIAN_FRONTEND=noninteractive && apt-get update -qq && apt-get install -y -qq --no-install-recommends curl ca-certificates bash python3 python3-cryptography openssh-server nftables jq procps iproute2 sudo util-linux && ssh-keygen -A >/dev/null 2>&1 || true && mkdir -p /root/.ssh && chmod 700 /root/.ssh && echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIExultiaContainerVerifyKeyTestOnly00000000000 exultia-ci@test" > /root/.ssh/authorized_keys && chmod 600 /root/.ssh/authorized_keys'
        ;;
      rocky|rocky-9|rhel)
        run_one_container "$rt" "$repo_dir" "rocky-9" "Rocky Linux 9 (EL9)" "docker.io/rockylinux/rockylinux:9.3" \
          'dnf install -y -q --allowerasing --setopt=install_weak_deps=False curl ca-certificates bash openssh-server openssh-clients nftables python3 python3-cryptography jq procps-ng iproute sudo && ssh-keygen -A >/dev/null 2>&1 || true && mkdir -p /root/.ssh && chmod 700 /root/.ssh && echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIExultiaContainerVerifyKeyTestOnly00000000000 exultia-ci@test" > /root/.ssh/authorized_keys && chmod 600 /root/.ssh/authorized_keys'
        ;;
      alpine|alpine-3.21)
        run_one_container "$rt" "$repo_dir" "alpine-3.21" "Alpine Linux 3.21 (musl)" "docker.io/library/alpine:3.21.0" \
          'apk update -q && apk add --no-cache -q bash curl ca-certificates openssh nftables python3 py3-cryptography jq iproute2 procps sudo coreutils util-linux shadow && ssh-keygen -A >/dev/null 2>&1 || true && mkdir -p /root/.ssh && chmod 700 /root/.ssh && echo "ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIExultiaContainerVerifyKeyTestOnly00000000000 exultia-ci@test" > /root/.ssh/authorized_keys && chmod 600 /root/.ssh/authorized_keys'
        ;;
      *)
        echo "Unknown container target: $t (expected: ubuntu, debian, rocky, alpine, all)" >&2
        exit 2
        ;;
    esac
  done
}

case "$MODE" in
  quick)
    run_quick
    ;;
  uninstall)
    cleanup_exultia
    ;;
  full)
    run_full
    ;;
  container)
    run_containers
    ;;
  *)
    echo "Unknown mode: $MODE" >&2
    exit 2
    ;;
esac
