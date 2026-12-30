---
name: nc-tooling
description: Use the Nomancry (nc) CLI toolchain, MCP server (17 tools), LSP, DAP, bindgen, scaffolding, fuzzing, formal proving, and benchmarking workflows. Use when checking, formatting, testing, fuzzing, proving, auditing, scaffolding, generating C bindings, or integrating nc mcp with AI agents.
license: MIT
compatibility: Requires nc v4.0.0+.
metadata:
  author: nomancry-inprod
  version: "0.0.41"
---

# Nomancry (`nc`) Tooling & AI-Agent Loop

## 1. Fast AI Edit → Verify Loop

Always use `--ai` for structured JSON diagnostics with `suggested_patch`:

```sh
nc check --ai src/main.nc
nc fix --preview --ai src/main.nc
nc fix --safe --ai src/main.nc
nc explain E223 --ai
nc fmt src/main.nc
nc test
nc fuzz
nc prove src/main.nc
nc verify --max-states 10000 --ai src/main.nc
```

- **`nc fix --preview` / `nc fix --safe`:** deterministic zero-escalation self-repair (`let mut`, unwrapping redundant `trust(...)` in Validated Types, missing stdlib `import`, missing `mod <name>`). Re-verifies after patching and refuses to add capabilities (`E204`) or insert `trust(...)`/`declassify(...)` (`E223`/`E216`).
- **`nc explain <CODE|--list> [--ai]`:** machine-readable explanation, bad/good examples, and AI guidance for diagnostic codes (`E102`–`E270`, `E4101`–`E4106`).
- **`nc verify`:** bounded BFS concurrent state-space model checker (`--max-states <N>`, `--ai`).
- **Direct & eval execution (post-`v0.0.41` `main`):** run `nc <file.nc>` directly or `nc -c "<expr>"` / `nc --eval "<expr>"` (forwards policy and sandbox flags cleanly).
- **Fast dev builds & incremental caching:** `nc build` and `nc run` default to `-O0` for ~2.7x–5x faster edit-compile loops; pass `--release` for `-O2` production builds. Both compiler incremental caches (`fn-check/<sha256>.ok`, `.pass`) and precompiled runtime object caches honor `NC_CACHE_DIR`.

## 2. Scaffolding & C FFI Generation

- **Backend scaffolds:** `nc make model <Name>`, `nc make controller <Name>`, `nc make migration <Name>`
- **C header → `.nc` bindings:** `nc bindgen <header.h> --lib <id>` emits capability-gated `extern fn ... uses [FFI("<id>")]`.
- **Benchmarks:** `nc bench` discovers zero-arg `bench_*` functions, supports JSON baselines and regression thresholds.

## 3. Capability Auditing & Autonomy Gate

```sh
nc audit --diff --autonomy-gate old.nc new.nc
```

- Exit `0`: `auto_approve: true` (no new capabilities / safe to merge).
- Exit `2`: escalation required (human review needed).
- Exit `1`: parse or IO error.

## 4. `nc mcp` Server (17 Built-in Tools)

Start via `nc mcp` (stdio JSON-RPC 2.0). Prefer `nc_context_pack` before editing large modules and `nc_check` for sub-2ms validation.

See [`references/mcp-tools.md`](references/mcp-tools.md) for the complete 17-tool catalog.
