# Security Policy & Coordinated Vulnerability Disclosure

## Reporting a Vulnerability

Exultia Technologies, PBC welcomes responsible security research across our live verification suites, demonstration harnesses, and hosted services.

- **Security & Operations Contact:** `info@exultia.tech`
- **Advisory & Provenance Root Key:** `https://exultia.tech/api/provenance/key` (`697387a02d023e171b2fc82d4d8b2cc2264816278caec71b191edad5fa570853`)

Please include:
1. Affected script, workflow, or daemon version (`exultia --version`) and OS / architecture.
2. Clear reproduction steps or minimal proof-of-concept.
3. Assessment of security impact (e.g., provenance verification bypass, attestation mismatch, secret exposure).

We aim to acknowledge reports within **48 hours** and provide coordinated remediation timelines before public disclosure.

## Scope & Related Repositories

- **Linux Daemon Source (`Elastic-2.0`):** `https://github.com/exultia-tech/linux`
- **Windows Daemon Archive (Retired in `v2.5.21`):** `https://github.com/exultia-tech/windows` (read-only advisories at `https://exultia.tech/vantage?os=windows`)
- **Signed Release Checksums & Manifest:** `https://exultia.tech/releases/SHA256SUMS.txt` and `https://mirror.exultia.tech/manifest.json`
