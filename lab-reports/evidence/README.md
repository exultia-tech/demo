# Exultia Tangible Lab Proof Artifacts

Cryptographically signed, independently verifiable proof bundles generated directly from Exultia's 28-sandbox Linux & Windows Server validation lab. Each finding includes:

- **`<CVE>.proof.txt`**: Unified-diff style `BEFORE -> AFTER` package upgrades, 5-step runtime state transitions (`Exposed -> Applied -> Mitigated -> Rolled Back -> Restored`), and verbatim sanitized lab execution logs.
- **`<CVE>.fbom.json`**: Full `FBOM-1.0` JSON record with Root-delegated Ed25519 signature (`keyDelegation` + `provenance.signature`) verifiable offline against Exultia's pinned Root Ed25519 key (`697387a02d023e171b2fc82d4d8b2cc2264816278caec71b191edad5fa570853`).
- **`EVIDENCE_MANIFEST.json` & `SHA256SUMS.txt`**: Machine-readable manifest and SHA-256 checksums.

## Offline Verification (Zero Exultia Code Required)

```bash
sha256sum -c lab-reports/evidence/SHA256SUMS.txt   # run inside lab-reports/evidence/
python3 scripts/verify-lab-evidence.py --strict
```

## Committed Proof Bundles

| CVE / Advisory | Category | Observed Tangible Lab Proof | Artifacts | Crypto Proof |
| :--- | :--- | :--- | :--- | :--- |
| `CVE-2026-88821` | `runtime-guard` | **24** sandboxes verified `GATE:1:0:0:0:1` (`Exposed → Mitigated → Rolled Back → Restored`) | [Diff Proof](CVE-2026-88821.proof.txt) · [Signed FBOM](CVE-2026-88821.fbom.json) | ✅ Ed25519 Signed |
| `CVE-2024-38063` | `windows-guard` | **4** sandboxes verified `GATE:1:0:0:0:1` (`Exposed → Mitigated → Rolled Back → Restored`) | [Diff Proof](CVE-2024-38063.proof.txt) · [Signed FBOM](CVE-2024-38063.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| `CVE-2026-148716` | `package-upgrade` | `libc-bin 2.39-0ubuntu8.13 → 2.39-0ubuntu8.14` (**13** package upgrades across **7** sandboxes) | [Diff Proof](CVE-2026-148716.proof.txt) · [Signed FBOM](CVE-2026-148716.fbom.json) | ✅ Ed25519 Signed |
| `CVE-2023-52879` | `kernel-remediation` | `linux-image-generic 5.15.0.25.27 → 5.15.0.217.182` (**2** package upgrades across **1** sandboxes) | [Diff Proof](CVE-2023-52879.proof.txt) · [Signed FBOM](CVE-2023-52879.fbom.json) | ✅ Ed25519 Signed |
| `CVE-2026-106069` | `fail-closed-abstention` | Fail-closed `ABSTAIN-UNSUPPORTED-GENERIC` (`exit 2`, 0 host mutations, not promoted) | [Diff Proof](CVE-2026-106069.proof.txt) · [Signed FBOM](CVE-2026-106069.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| `CVE-2024-6409` | `package-upgrade` | `libssl3 3.0.9-1 → 3.0.22-1~deb12u2` (**9** package upgrades across **3** sandboxes) | [Diff Proof](CVE-2024-6409.proof.txt) · [Signed FBOM](CVE-2024-6409.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| `CVE-2017-0144` | `windows-guard` | **4** sandboxes verified `GATE:1:0:0:0:1` (`Exposed → Mitigated → Rolled Back → Restored`) | [Diff Proof](CVE-2017-0144.proof.txt) · [Signed FBOM](CVE-2017-0144.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| `CVE-2024-6387` | `runtime-guard` | `libssl3 3.0.9-1 → 3.0.22-1~deb12u2` (**13** package upgrades across **4** sandboxes) | [Diff Proof](CVE-2024-6387.proof.txt) · [Signed FBOM](CVE-2024-6387.fbom.json) | ✅ Ed25519 + Full SHA-256 |
| `CVE-2026-120665` | `package-upgrade` | `libssl3 3.0.9-1 → 3.0.22-1~deb12u2` (**8** package upgrades across **4** sandboxes) | [Diff Proof](CVE-2026-120665.proof.txt) · [Signed FBOM](CVE-2026-120665.fbom.json) | ✅ Ed25519 Signed |
| `CVE-2026-142748` | `windows-guard` | **4** sandboxes verified `GATE:1:0:0:0:1` (`Exposed → Mitigated → Rolled Back → Restored`) | [Diff Proof](CVE-2026-142748.proof.txt) · [Signed FBOM](CVE-2026-142748.fbom.json) | ✅ Ed25519 Signed |
