# `nc mcp` Tool Catalog (17 Tools)

Core tools (13):
- `nc_check` — Type-, capability-, and policy-check `.nc` code
- `nc_audit` — Human audit summary (capabilities, structs, secrets, declassify sites)
- `nc_audit_diff` — Semantic diff for capability escalations
- `nc_fuzz` — Auto-fuzz pure contracted functions (`pre`/`post`)
- `nc_test` — Run `test_*` unit tests and seeded `prop_*` property tests
- `nc_attest` — Build deterministic `nc.attest/v1` JSON attestation
- `nc_fmt` — Format `.nc` source canonically
- `nc_emit_c` — Transpile `.nc` to ISO C99
- `nc_run` — Compile and execute `.nc` natively
- `nc_context_pack` — Minimal exact slice of signatures, types, capabilities, and contracts
- `nc_prove` — Formally prove `pre`/`post` contracts via Z3 or built-in interval prover
- `nc_replay` — Replay a recorded `.ytrace` capability trace
- `nc_trace_diff` — Diff two `.ytrace` recordings line-by-line

Extended v3.1+ tools (4):
- `nc_bindgen_preview` — Preview C99/Rust/Python FFI bindings without writing files
- `nc_audit_capabilities` — Audit declared vs inferred `uses [...]` and `#[no_heap]` eligibility
- `nc_wgsl_preview` — Preview WGSL compute shader codegen for pure kernels
- `nc_bench_summary` — Discover `bench_*` functions and/or summarize a saved `nc bench` JSON baseline
