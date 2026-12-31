---
name: nc-release-security
description: Sign, verify, publish, and harden Nomancry (nc) packages and binaries using ML-DSA-65, nc registry verify, nc cap-diff, nc attest, --hardened, --os-sandbox, and -DNC_NO_HEAP=1. Use when publishing to nomancry-inprod/registry, auditing supply-chain security, or building hardened production binaries.
license: MIT
compatibility: Requires nc v0.0.44+.
metadata:
  author: nomancry-inprod
  version: "0.0.41"
---

# Nomancry (`nc`) Supply Chain & Hardening

## 1. ML-DSA-65 Package Signing & Verification

- Generate signing key: `nc keygen` (stores key at `~/.nc/keys/mldsa65.key`).
- Publish signed `schema = 2` record: `nc publish` (immutable; never overwrite published records).
- Verify an entire registry index:
  ```sh
  nc registry verify --registry ./registry --require-signature --legacy-allowlist ./registry/legacy-records.txt
  ```
- `nc lock` enforces ML-DSA-65 signatures **by default** (`E266_REGISTRY_SIGNATURE_REQUIRED`). Never add `--allow-unsigned-dev` to production CI.

## 2. Capability Diffs & Attestations

- Compare capability changes between releases:
  ```sh
  nc cap-diff --old-record old.toml --new-record new.toml
  ```
- Generate deterministic build attestation: `nc attest` (`nc.attest/v1`).
- Generate CycloneDX/SPDX SBOM using `tools/gen_sbom.py` or `nc sbom`.

## 3. Hardened & Sandboxed Builds

- **Compiler hardening:** `nc build --release --hardened src/main.nc` (PIE, Full RELRO, NX stack, stack canary, `_FORTIFY_SOURCE=3`/`=2`, CET/BTI, `-fzero-call-used-regs=used-gpr`).
- **Allocation-free link guard:** compile generated C99 with `-DNC_NO_HEAP=1` to fail linking on any `malloc`/`calloc`/`realloc` reference (`nc_no_heap_forbidden_alloc`).
- **Kernel sandbox at runtime:** `--os-sandbox` / `--os-sandbox-strict` with `--sandbox-ro` / `--sandbox-rw` (Linux `seccomp-bpf` + Landlock, macOS Seatbelt, Windows Job Object).

## Important Caveat

NC's cryptography has **not** yet undergone an independent third-party audit. Always state this clearly in security documentation.
