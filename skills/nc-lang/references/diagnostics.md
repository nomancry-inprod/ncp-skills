# Nomancry (`nc`) Diagnostic Code Quick Reference

Consult this table only when fixing a compiler error. Prefer `--ai` JSON output (`nc check --ai <file.nc>`) to get machine-readable `suggested_patch` hints.

| Code | Meaning | Typical Fix |
| :--- | :--- | :--- |
| `E102_PARSE_ERROR` | Syntax error or missing `mod <name>` | Add `mod <name>` on line 1 or fix syntax |
| `E203_IMMUTABLE_ASSIGN` | Mutating an immutable binding | Declare with `let mut` |
| `E204_MISSING_CAPABILITY` | Caller omits required capability | Add minimum capability to `uses [...]` |
| `E213_INVALID_MANIFEST` | Malformed `nc.toml` | Fix TOML schema / required `[package]` fields |
| `E214_DEPENDENCY_CAP_EXCEEDED` | Dependency exceeds `[dep_caps]` budget | Remove effect or update budget after review |
| `E215_NON_SEND_SPAWN_ARG` | Non-`Send` value passed to `spawn` | Avoid closures/raw pointers/linear values in `vec`/`map` |
| `E216_SECRET_LEAK` | Secret passed to print/log/prompt | Do not expose secret; use explicit `declassify(x)` only at reviewed boundary |
| `E217_SECRET_IN_CONTROL_FLOW` | Branch/match/index on `secret[T]` | Use constant-time selection |
| `E219_USE_AFTER_MOVE` | Linear value used twice or dropped | Consume exactly once |
| `E221_CAPABILITY_SCOPE_EXCEEDED` | Target outside declared scope | Narrow call target or update declared scope |
| `E223_UNTRUSTED_SINK` | `untrusted[T]` passed to privileged sink | Discharge via a Validated Type (`T.parse(raw)?` / `T.new(x)?`) or validate before trusting |
| `E224_CANARY_SECRET_MIX` | Mixing `canary[T]` and `secret[T]` | Keep honeytokens strictly separate |
| `E260_TRAIT_BOUND_NOT_SATISFIED` | Generic arg missing trait impl | Implement required `trait` |
| `E262_NO_HEAP_VIOLATION` | Allocation inside `#[no_heap]` fn | Remove `vec`/`map`/dynamic `str` concat or call |
| `E263_SYMBOL_CONFLICT` | Duplicate struct/enum/trait/fn name | Rename conflicting symbol |
| `E264_OPAQUE_BY_VALUE` | `opaque type` passed by value | Pass behind `Ptr[T]` / `MutPtr[T]` |
| `E265_NON_FFI_SAFE_REPR_C` | Managed field in `#[repr(C)]` struct | Use C-ABI scalar/pointer fields only |
| `E266_REGISTRY_SIGNATURE_REQUIRED` | Unsigned/tampered registry record on `nc lock` | Sign with `nc publish` or pass `--allow-unsigned-dev` (dev only) |
| `E270_CONST_EVAL` | Invalid `const` initializer | Use pure constant expression without overflow |
| `E4101_VALIDATED_LITERAL` | Compile-time literal violates validated type predicate | Use an in-domain literal or runtime `T.new(x)?` |
| `E4102_UNSATISFIABLE_PREDICATE` | Validated type predicate has an empty domain | Fix contradictory bounds or modulo constraints |
| `E4104_VALIDATED_BYPASS` | Direct struct literal or `trust(...)` passed to `T.parse`/`T.new` | Remove `trust(...)` and pass raw/tainted value directly to `T.parse`/`T.new` |
| `E4105_VALIDATED_MISMATCH` | `Target.from(src)` where source domain is not a proven subset | Use `Target.new(src.raw())?` for runtime re-validation |
| `E4106_INVALID_PREDICATE` | Unsupported type or expression in validated type `where` clause | Use numeric base type (`i64`/`u8`/`u32`/`u64`/`f32`/`f64`) with pure `self` predicates |
