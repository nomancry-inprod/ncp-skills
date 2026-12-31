---
name: nc-lang
description: Write, refactor, and debug idiomatic Nomancry (.nc) source code with static capabilities, linear types, secret/untrusted taint tracking, contracts, and no_heap checks. Use when authoring or fixing .nc files, diagnosing E2xx compiler errors, or using built-in stdlib modules.
license: MIT
compatibility: Requires nc v0.0.44+.
metadata:
  author: nomancry-inprod
  version: "0.0.41"
---

# Nomancry (`nc`) Language & Safety Guide

Always use **`nc` / Nomancry**, org **`nomancry-inprod`**, and **`.nc`** file extensions. Never emit legacy names or `.isr` extensions.

## 1. Module Header & Entrypoint

Every `.nc` file starts with `mod <name>`:

```nc
mod app

pub fn main() uses [IO] {
    print("hello nc")
}
```

## 2. Static Capabilities (`uses [...]`)

Functions must declare every side effect transitively:
- Core: `IO`, `FS.Read`, `FS.Write`, `Net.Http`, `Net.Https`, `Net.Listen`, `Env`, `Clock`, `CLI`, `Proc`, `FFI`
- Crypto & AI: `Crypto.Rng`, `Crypto.KeyStore`, `Crypto.HardwareKey`, `AI.Infer`, `AI.Embed`, `AI.Tool`, `Human.Approve`, `Deception.Alert`, `Deception.Tarpit`
- Scoped targets narrow permissions: `FS.Read("./public/*")`, `Net.Https("api.example.com")`, `FFI("sqlite3")`

If `nc check` reports `E204_MISSING_CAPABILITY`, add the minimum required capability to `uses [...]` (and verify `[policy]` in `nc.toml`). Unknown capability names (`E206_UNKNOWN_CAPABILITY`) include Levenshtein `"did you mean ...?"` hints in terminal and `--ai` JSON output.

## 3. Core Safety Types

- **Checked math:** `i64` arithmetic traps on overflow/div-by-zero (exit `106`). Use `wrapping_add`/`wrapping_sub`/`wrapping_mul`/`wrapping_neg` only when wrapping is intentional.
- **Bytes & unsigned:** `u8` (`byte`), `u32`, `u64`, `f32`, `f64`, fixed `bytes[N]`.
- **`linear struct`:** move-only, must be consumed exactly once (`E219_USE_AFTER_MOVE`). Use for nonces, leases (`SecretLease`, `ConnLease`), and single-use assets.
- **`secret[T]`:** cannot be printed, logged, or branched on directly (`E216`/`E217`/`E218`); zeroized on drop; compare with constant-time `ct_eq`.
- **`untrusted[T]`:** network/CLI/AI outputs start tainted; cannot reach `Proc`, `FS.*`, or `Net.*` sinks (`E223_UNTRUSTED_SINK`) until validated.
- **Validated Types:** nominal numeric newtypes (`i64`, `u8`, `u32`, `u64`, `f32`, `f64`) that discharge `untrusted[T]` at parse/check time without calling `trust(...)`:
  ```nc
  type UserId = i64 where self > 0
  type Port   = i64 where self >= 1 && self <= 65535
  // Discharge untrusted[str] or str directly (never wrap in trust(...)):
  let id: UserId = UserId.parse(raw_id)?
  let p: Port    = Port.new(raw_port)?
  let lit: UserId = UserId(42)         // compile-time checked literal
  let wide: UserId = UserId.from(p)    // compile-time subset widening
  let n: i64 = id.raw()                // untainted base value
  ```
- **`canary[T]`:** honeytokens; cannot mix with `secret[T]` (`E224_CANARY_SECRET_MIX`).
- **`#[no_heap]`:** forbids heap/RC allocations across the transitive call graph (`E262_NO_HEAP_VIOLATION`); pair with `-DNC_NO_HEAP=1` for link-time enforcement.

## 4. Contracts & Derives

```nc
pub fn page_count(rows: i64) -> i64
    pre  rows >= 0 && rows <= 1000000
    post (pages) => pages * 25 >= rows
{
    return (rows + 24) / 25
}
```

- Supported derives: `#[derive(Json, OpenApi, Validate, Default, Hash, Ord, Row)]`
- Built-in zero-import stdlib modules (15): `http_server`, `nc_reflex`, `env_config`, `http_security_headers`, `health_probe`, `idempotency_store`, `json_codec`, `http_router`, `cors_policy`, `http_problem`, `obs_log`, `openapi`, `pagination`, `rate_limit`, `cli_args`.

## 5. `v4.0`–`v4.3` Language & Runtime Features

- **`defer <stmt>`:** contextual keyword executing cleanup statements in **LIFO** order on normal scope exit, `break`/`continue`, early `return`, and `?` propagation.
- **Deterministic mocks (`provide`):** run code under thread-local mock capability handlers:
  ```nc
  provide { MemFs, FakeClock, MemEnv } {
      // test logic using nc_fakeclock_set/advance and nc_memenv_set/reset
  }
  ```
- **Native child processes:** pass argv as a vector to `proc_exec` or `proc_spawn` (direct `CreateProcessW` on Windows, `posix_spawnp` on POSIX; no shell/PowerShell wrapper). Use `proc_stop` to stop/collect a child by its NC token, and `fs_rmdir` to remove directories.
- **Fast string builder (`StrBuf`):** use opaque-handle builtins `sb_new()`, `sb_with_cap(cap)`, `sb_reserve(sb, n)`, `sb_append(sb, s)`, `sb_append_i64(sb, n)`, `sb_len(sb)`, `sb_reset(sb)`, `sb_finish(sb)` (zero-copy into `nc_str`), and `sb_free(sb)` (pair with `defer sb_free(sb)`). String-literal `sb_append` lowers to compile-time-length `nc_sb_append_lit`. C99 runtime also uses AVX2-accelerated `nc_str_find_needle`.

- **Zero-hop direct `await` vs concurrent `spawn`:** direct `await foo(args)` (when `foo` does not return `Task[T]`) executes directly on the current thread with zero heap allocation or thread-pool hop. Use `let t = spawn foo(args); ...; await t` whenever you want parallel execution on the work-stealing pool.
- **O(1) `http_server` reactor:** `httpd_serve` uses `epoll` on Linux and `kqueue` on macOS/BSD (with `poll()`/`WSAPoll()` fallback on Windows), with zero `epoll_ctl` syscalls per keep-alive request and batched 64-event `epoll_wait` in `nc_reactor_poll*`.

## 6. `v0.0.44` Pythonic Ergonomics & Performance Features

Available in `nomancry` `v0.0.44+`:

- **Pythonic syntax & builtins:** `with` context manager (contextual keyword backed by `defer`), list/range/dict comprehensions, UB-free `vec`/`str` slicing (`xs[a:b:c]`) and negative indexing, `map[k]`/`map[k]=v`, map/dict literals (`{ k: v, ... }`), `in`/`not in`, chained comparisons, inline ternary, `elif`, `**` power operator, pure-const default parameters and keyword arguments, tuple return types/literals/`let` destructuring, `vec.append`/`extend`, Pythonic `str` methods, and builtins (`len`, `sum`, `min`, `max`, `abs`, `any`, `all`, `sorted`, `reversed`, `enumerate`, `zip`, `range`, `str`, `int`, `float`, `bool`).
- **Runtime performance (Waves 1-9):** stack-formatted literal keys, hash reuse across `get`/`set`, speculative JSON fast paths with safe fallback, runtime CPUID AES-NI dispatch, inline-metadata string slab, fused map slot upsert (no double-probing), and single-load SwissTable group probes.

## Deep Reference

For the diagnostic code lookup table (`E203`–`E270`, `E4101`–`E4106`) and fixes, read [`references/diagnostics.md`](references/diagnostics.md) when resolving compiler errors.
