# `ncp-skills` â€” AI Agent Skills for Nomancry (`nc`)

Structured, zero-fluff [`SKILL.md`](https://agentskills.io) guides and `llms.txt` index designed for AI coding agents (Claude Code, Codex, Antigravity, Gemini CLI, Cursor) working with **Nomancry (`nc`)** and the 12-repository `nomancry-inprod` ecosystem.

## Included Skills

| Skill | Path | What it teaches the agent |
| :--- | :--- | :--- |
| **`nc-setup`** | [`skills/nc-setup/SKILL.md`](skills/nc-setup/SKILL.md) | Installing `nc`, C compiler setup, `setup-nc`, `nc init/new`, `nc.toml`/`nc.lock`, `nc lock --allow-unsigned-dev`, `nc doctor` |
| **`nc-lang`** | [`skills/nc-lang/SKILL.md`](skills/nc-lang/SKILL.md) | Module header, types, `uses [...]` capabilities, `linear struct`, `secret[T]`, `untrusted[T]`, `canary[T]`, `#[no_heap]`, `pre`/`post`, `#[derive(...)]`, 15 built-in stdlib modules, common `E2xx` diagnostics |
| **`nc-tooling`** | [`skills/nc-tooling/SKILL.md`](skills/nc-tooling/SKILL.md) | `nc check`/`fmt`/`test`/`fuzz`/`bench`/`prove`/`audit`/`bindgen`/`make`, **17 `nc mcp` tools** (incl. `nc_bench_summary`), `nc lsp`, `nc dap` |
| **`nc-ncp-stack`** | [`skills/nc-ncp-stack/SKILL.md`](skills/nc-ncp-stack/SKILL.md) | Pure-`.nc` infrastructure stack (`ncp-db`, `ncp-broker`, `ncp-vault`, `ncp-gateway`, `ncp-metrics`, `ncp-storage`), ports `:7432`â€“`:7437`, capability policies |
| **`nc-release-security`** | [`skills/nc-release-security/SKILL.md`](skills/nc-release-security/SKILL.md) | ML-DSA-65 signing (`nc keygen`, `nc publish`, `nc registry verify`), default-on `nc lock` verification (`E266`), `nc cap-diff`, `nc attest`, `--hardened`, `--os-sandbox`, `-DNC_NO_HEAP=1` |

Machine-readable summary: [`llms.txt`](llms.txt)

## Quick Install

Copy or symlink the skills into your agent's skills directory:

```sh
# Universal / shared skills folder
git clone https://github.com/nomancry-inprod/ncp-skills.git
cp -r ncp-skills/skills/* ~/.agents/skills/

# Claude Code
cp -r ncp-skills/skills/* ~/.claude/skills/

# Antigravity / Gemini config
cp -r ncp-skills/skills/* ~/.gemini/config/skills/
```

Windows (PowerShell):

```powershell
git clone https://github.com/nomancry-inprod/ncp-skills.git
Copy-Item -Recurse ncp-skills\skills\* "$HOME\.agents\skills\"
```

## Branding Rules

Always use **`nc` / Nomancry**, organization **`nomancry-inprod`**, and **`.nc`** file extensions. Do not emit legacy names or `.isr` extensions.
