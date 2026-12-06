#!/usr/bin/env python3
"""PostToolUse auto-formatter for coding-agent-kit.

Silently formats newly written or edited files when a matching project/local
formatter is installed, reducing lint/style round-trips.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Any

PRETTIER_EXTS = {".js", ".jsx", ".ts", ".tsx", ".css", ".scss", ".json"}
PRETTIER_CONFIGS = (
    ".prettierrc",
    ".prettierrc.json",
    ".prettierrc.yml",
    ".prettierrc.yaml",
    ".prettierrc.js",
    ".prettierrc.cjs",
    "prettier.config.js",
    "prettier.config.cjs",
)


def pick_formatter(file_path: Path, cwd: Path) -> list[str] | None:
    """Return a formatter command for file_path if a safe formatter is available."""
    ext = file_path.suffix.lower()
    if ext == ".py":
        if ruff := shutil.which("ruff"):
            return [ruff, "format", "--quiet", str(file_path)]
        if black := shutil.which("black"):
            return [black, "--quiet", str(file_path)]
    elif ext == ".go":
        if gofmt := shutil.which("gofmt"):
            return [gofmt, "-w", str(file_path)]
    elif ext == ".sh":
        if shfmt := shutil.which("shfmt"):
            return [shfmt, "-w", str(file_path)]
    elif ext in PRETTIER_EXTS:
        local_prettier = cwd / "node_modules" / ".bin" / "prettier"
        has_config = any((cwd / cfg).exists() for cfg in PRETTIER_CONFIGS)
        if local_prettier.is_file():
            return [str(local_prettier), "--write", str(file_path)]
        if has_config and (prettier := shutil.which("prettier")):
            return [prettier, "--write", str(file_path)]
    return None


def run_auto_format(payload: dict[str, Any]) -> dict[str, Any]:
    """Format the edited file when applicable; always return {}."""
    if payload.get("error"):
        return {}

    tool_call = payload.get("toolCall") or {}
    args = tool_call.get("args") or {}
    raw_path = str(args.get("Path") or args.get("TargetFile") or "")
    if not raw_path:
        return {}

    cwd_str = str(payload.get("cwd") or ".")
    cwd = Path(cwd_str).resolve()
    target = Path(raw_path)
    if not target.is_absolute():
        target = cwd / target
    target = target.resolve()

    if not target.is_file():
        return {}

    cmd = pick_formatter(target, cwd)
    if not cmd:
        return {}

    try:
        subprocess.run(
            cmd,
            cwd=str(cwd),
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
            timeout=8,
            check=False,
        )
    except Exception:
        pass
    return {}


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        sys.stdout.write("{}")
        return 0
    result = run_auto_format(payload)
    sys.stdout.write(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
