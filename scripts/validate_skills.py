#!/usr/bin/env python3
"""Validate all skills/*/SKILL.md files against the Agent Skills (agentskills.io) spec."""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
SKILLS_DIR = ROOT / "skills"
NAME_RE = re.compile(r"^[a-z0-9](?:[a-z0-9-]{0,62}[a-z0-9])?$")


def parse_frontmatter(text: str) -> tuple[dict[str, str], str]:
    if not text.startswith("---\n"):
        raise ValueError("missing opening '---' YAML frontmatter delimiter")
    end = text.find("\n---\n", 4)
    if end == -1:
        raise ValueError("missing closing '---' YAML frontmatter delimiter")
    raw = text[4:end]
    body = text[end + 5 :]
    fields: dict[str, str] = {}
    for line in raw.splitlines():
        if not line.strip() or line.startswith((" ", "\t")):
            continue
        if ":" in line:
            k, v = line.split(":", 1)
            fields[k.strip()] = v.strip().strip('"').strip("'")
    return fields, body


def main() -> int:
    errors: list[str] = []
    skill_files = sorted(SKILLS_DIR.glob("*/SKILL.md"))
    if not skill_files:
        print("FAIL: no skills/*/SKILL.md files found")
        return 1

    for sf in skill_files:
        folder = sf.parent.name
        try:
            fields, body = parse_frontmatter(sf.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{sf}: {exc}")
            continue

        name = fields.get("name", "")
        desc = fields.get("description", "")
        if not name or not NAME_RE.match(name):
            errors.append(f"{sf}: invalid name '{name}'")
        if name != folder:
            errors.append(f"{sf}: name '{name}' does not match folder '{folder}'")
        if not desc or len(desc) > 1024:
            errors.append(f"{sf}: description must be 1..1024 chars (got {len(desc)})")
        lines = len(body.splitlines())
        if lines > 500:
            errors.append(f"{sf}: body exceeds recommended 500-line limit ({lines} lines)")
        print(f"OK   {folder} ({lines} body lines, desc {len(desc)} chars)")

    if errors:
        for e in errors:
            print(f"FAIL {e}")
        return 1
    print(f"Validated {len(skill_files)} skill(s) cleanly.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
