#!/usr/bin/env python3
"""Audit always-on agent rules, skills, and hooks against context budgets."""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

MAX_RULE_BYTES = 24_000
TARGET_ROOT_LINES = 120
MAX_AGGREGATE_TOKENS = 20_000
TARGET_AGGREGATE_TOKENS = 4_000
MAX_SKILL_DESC_CHARS = 500

FRONTMATTER_RE = re.compile(r"\A---\s*\n(.*?)\n---\s*\n", re.DOTALL)


def estimate_tokens(text: str) -> int:
    """Rough conservative token estimate (~4 chars per token)."""
    return max(1, (len(text.encode("utf-8")) + 3) // 4)


def parse_frontmatter(content: str) -> dict[str, str]:
    """Extract simple top-level YAML keys (name, description) from SKILL.md."""
    match = FRONTMATTER_RE.match(content)
    if not match:
        return {}
    block = match.group(1)
    result: dict[str, str] = {}
    current_key: str | None = None
    buf: list[str] = []

    for line in block.splitlines():
        key_match = re.match(r"^([a-zA-Z0-9_-]+)\s*:\s*(.*)$", line)
        if key_match and not line.startswith((" ", "\t")):
            if current_key is not None:
                result[current_key] = " ".join(buf).strip()
            current_key = key_match.group(1)
            val = key_match.group(2).strip()
            buf = [] if val in (">-", ">", "|", "|-") else [val.strip("'\"")]
        elif current_key is not None:
            buf.append(line.strip())

    if current_key is not None:
        result[current_key] = " ".join(buf).strip()
    return result


def audit_repo(root: Path) -> tuple[list[str], list[str]]:
    """Return (errors, warnings) for the agent setup at root."""
    errors: list[str] = []
    warnings: list[str] = []

    rule_files = sorted(
        p
        for p in list(root.rglob("AGENTS.md")) + list(root.rglob("GEMINI.md"))
        if "templates" not in p.parts and ".git" not in p.parts
    )

    total_rule_tokens = 0
    for rf in rule_files:
        text = rf.read_text(encoding="utf-8")
        size_bytes = len(text.encode("utf-8"))
        lines = len(text.splitlines())
        tokens = estimate_tokens(text)
        total_rule_tokens += tokens
        rel = rf.relative_to(root)

        if size_bytes > MAX_RULE_BYTES:
            errors.append(f"{rel}: {size_bytes} bytes exceeds {MAX_RULE_BYTES}-byte hard cap")
        if rf == root / "AGENTS.md" and lines > TARGET_ROOT_LINES:
            warnings.append(f"{rel}: {lines} lines exceeds recommended {TARGET_ROOT_LINES}-line lean target")

    if total_rule_tokens > MAX_AGGREGATE_TOKENS:
        errors.append(f"Total always-on rules (~{total_rule_tokens} tokens) exceed {MAX_AGGREGATE_TOKENS}-token budget")
    elif total_rule_tokens > TARGET_AGGREGATE_TOKENS:
        warnings.append(f"Total always-on rules (~{total_rule_tokens} tokens) exceed lean target ({TARGET_AGGREGATE_TOKENS})")

    skills_dir = root / ".agents" / "skills"
    if skills_dir.is_dir():
        for skill_dir in sorted(p for p in skills_dir.iterdir() if p.is_dir()):
            skill_md = skill_dir / "SKILL.md"
            if not skill_md.is_file():
                errors.append(f"{skill_dir.relative_to(root)}: missing SKILL.md")
                continue
            fm = parse_frontmatter(skill_md.read_text(encoding="utf-8"))
            if not fm.get("name"):
                errors.append(f"{skill_md.relative_to(root)}: missing frontmatter 'name'")
            elif fm["name"] != skill_dir.name:
                warnings.append(f"{skill_md.relative_to(root)}: name '{fm['name']}' != directory '{skill_dir.name}'")
            desc = fm.get("description", "")
            if not desc:
                errors.append(f"{skill_md.relative_to(root)}: missing frontmatter 'description'")
            elif len(desc) > MAX_SKILL_DESC_CHARS:
                warnings.append(f"{skill_md.relative_to(root)}: description is {len(desc)} chars (keep <= {MAX_SKILL_DESC_CHARS})")

    hooks_file = root / ".agents" / "hooks.json"
    if hooks_file.is_file():
        try:
            json.loads(hooks_file.read_text(encoding="utf-8"))
        except json.JSONDecodeError as exc:
            errors.append(f".agents/hooks.json: invalid JSON ({exc})")

    print(f"Audited {len(rule_files)} rule file(s) (~{total_rule_tokens} always-on tokens).")
    return errors, warnings


def main() -> int:
    root = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else Path(__file__).resolve().parent.parent
    errors, warnings = audit_repo(root)
    for w in warnings:
        print(f"WARN: {w}")
    for e in errors:
        print(f"ERROR: {e}")
    if not errors and not warnings:
        print("OK: Context budget and customization structure look lean and valid.")
    return 1 if errors else 0


if __name__ == "__main__":
    raise SystemExit(main())
