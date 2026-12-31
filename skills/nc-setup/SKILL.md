---
name: nc-setup
description: Install, configure, and initialize Nomancry (nc) projects across Linux, macOS, and Windows. Use when the user asks to install nc, set up a C99 compiler, configure setup-nc in GitHub Actions, create nc.toml or nc.lock, run nc doctor, or resolve unsigned local dev registry errors.
license: MIT
compatibility: Requires terminal access; internet access for initial install; a C99 compiler (Clang, GCC, MSVC, or Zig) for run/build/test/fuzz.
metadata:
  author: nomancry-inprod
  version: "0.0.41"
---

# Nomancry (`nc`) Setup & Project Configuration

Follow these steps to install `nc` and initialize a project cleanly.

## 1. Install `nc`

**Linux / macOS:**
```sh
curl -fsSL https://raw.githubusercontent.com/nomancry-inprod/setup-nc/main/install.sh | sh
```
Adds `nc` to `~/.local/bin` and verifies SHA-256 checksums.

**Windows (PowerShell):**
```powershell
irm https://raw.githubusercontent.com/nomancry-inprod/setup-nc/main/install.ps1 | iex
```

**Package managers / source:**
- Homebrew: `brew install nomancry-inprod/tap/nc`
- Scoop (Windows): `scoop bucket add nomancry-inprod https://github.com/nomancry-inprod/scoop-bucket && scoop install nc`
- Cargo (from source): `cargo install --locked --git https://github.com/nomancry-inprod/nomancry --tag v0.0.44 nc`

## 2. Verify C Compiler & Environment

- `nc check`, `nc audit`, and `nc fmt` work without a C compiler.
- `nc run`, `nc build`, `nc test`, and `nc fuzz` require Clang, GCC, MSVC, or Zig (`CC` overrides detection).
- Run `nc doctor` to inspect compiler and toolchain health.
- **Global cache:** `nc` stores incremental check/test caches in `NC_CACHE_DIR` (defaults to `%LOCALAPPDATA%\nc\cache` on Windows or `~/.cache/nc` on Linux/macOS).

## 3. Initialize a Project

```sh
nc init my_app        # or: nc new my_app --template backend
cd my_app
nc run
```

Minimal `nc.toml`:
```toml
[package]
name = "my_app"
version = "0.1.0"
nc_version = "0.0.41"   # optional: warns on mismatch; NC_AUTO_INSTALL=1 installs
entry = "src/main.nc"

[policy]
allow = ["IO", "FS.Read", "Clock", "CLI"]
deny = ["Proc", "FFI"]
allow_hosts = ["127.0.0.1", "localhost"]
```

## 4. Lock Dependencies (`nc.lock`)

- `nc lock` **enforces ML-DSA-65 signature verification by default** (`E266_REGISTRY_SIGNATURE_REQUIRED`).
- Records listed in the registry's `legacy-records.txt` remain verifiable.
- For local unsigned `schema = 1` dev registries only, pass:
  ```sh
  nc lock --allow-unsigned-dev
  ```
- Tampered `schema = 2` signatures always fail even with `--allow-unsigned-dev`.

## 5. GitHub Actions (`nomancry-inprod/setup-nc`)

```yaml
- uses: nomancry-inprod/setup-nc@main
  with:
    version: "v0.0.44"
    verify-sha256: "true"
    audit-pr: "true"
    audit-base-ref: "origin/main"
```

When `audit-pr: "true"`, the action runs `nc audit --diff --autonomy-gate` on changed `.nc` files and writes a capability summary to `$GITHUB_STEP_SUMMARY`.
