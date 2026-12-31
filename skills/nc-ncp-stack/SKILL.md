---
name: nc-ncp-stack
description: Navigate, build, test, and modify the 6 pure-.nc reference infrastructure daemons (ncp-db, ncp-broker, ncp-vault, ncp-gateway, ncp-metrics, ncp-storage). Use when working inside any ncp-* repository or connecting services across ports 7432-7437.
license: MIT
compatibility: Requires nc v0.0.44+.
metadata:
  author: nomancry-inprod
  version: "0.0.41"
---

# `ncp-*` Reference Infrastructure Stack

All 6 services are standalone pure-`.nc` daemons designed to demonstrate linear leases and capability isolation with **zero `FFI` and zero `Proc`**.

## Service Map

| Repository | Port | Version | Role | Key Constraint |
| :--- | :--- | :--- | :--- | :--- |
| `ncp-db` | `:7432` | `0.9.0` | Multi-model verifiable DB + PostgreSQL v3 wire | Localhost/allowlisted listen only |
| `ncp-broker` | `:7433` | `1.0.0` | Durable broker, WAL, pub/sub & DAG engine | WAL + encrypted-at-rest |
| `ncp-vault` | `:7434` | `0.2.0` | Secrets vault | Linear `SecretLease` (single-use) |
| `ncp-gateway` | `:7435` | `0.2.0` | API gateway & WAF | Linear `ConnLease`, fail-closed bearer auth |
| `ncp-metrics` | `:7436` | `0.2.0` | Metrics, logs & alert collector | Prometheus parser + PQL |
| `ncp-storage` | `:7437` | `0.2.0` | Content-addressed object store | Merkle integrity + encrypted blobs |

## Standard `[policy]` Block

Every `ncp-*` `nc.toml` enforces:
```toml
[policy]
allow = ["IO", "FS.Read", "FS.Write", "Clock", "CLI", "Net.Listen"]
deny = ["Proc", "Net.Http", "Net.Https", "FFI"]
allow_hosts = ["127.0.0.1", "localhost"]
```

Do not add `FFI` or `Proc` to any `ncp-*` daemon without explicit human approval.

## Verification Workflow

```sh
nc check src/main.nc
nc test
nc build --release
```
