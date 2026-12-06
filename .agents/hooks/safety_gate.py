#!/usr/bin/env python3
"""PreToolUse safety gate for coding-agent-kit.

Blocks destructive shell commands and secret-file access while leaving normal
workspace operations governed by standard user permissions.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any

SAFE_ENV_SUFFIXES = (".example", ".sample", ".template", ".dist")

SENSITIVE_BASENAMES = {
    ".git-credentials",
    ".netrc",
    ".npmrc",
    ".pypirc",
    "id_rsa",
    "id_ed25519",
    "id_ecdsa",
    "credentials.json",
}

SENSITIVE_EXTENSIONS = (".pem", ".key", ".p12", ".pfx")

DENY_COMMAND_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (
        re.compile(r"(^|[;&|\s])rm\s+-[a-zA-Z]*r[a-zA-Z]*f[a-zA-Z]*\s+(/(\*|\s|$)|~(/|\s|$)|\$HOME(/|\s|$))"),
        "Refusing recursive force-delete on root or home directory.",
    ),
    (
        re.compile(r"(^|[;&|\s])(mkfs\.[a-z0-9]+|dd\s+.*\bof=/dev/)"),
        "Refusing disk-formatting or raw device write command.",
    ),
    (
        re.compile(r":\(\)\s*\{\s*:\s*\|\s*:\s*&\s*\}\s*;"),
        "Refusing fork bomb pattern.",
    ),
    (
        re.compile(r"(curl|wget)\s+[^|]+\|\s*(ba)?sh\b"),
        "Refusing piped remote script execution (download and inspect first).",
    ),
    (
        re.compile(r"\bgit\s+push\b(?=.*(\s--force\b|\s-f\b))(?!.*--force-with-lease).*\b(main|master)\b"),
        "Refusing force-push directly to main/master.",
    ),
    (
        re.compile(r"(^|[;&|\s])chmod\s+-R\s+777\s+/(\s|$)"),
        "Refusing recursive 777 permissions on root filesystem.",
    ),
]

FORCE_ASK_COMMAND_PATTERNS: list[tuple[re.Pattern[str], str]] = [
    (
        re.compile(r"\bgit\s+push\b.*(\s--force\b|\s-f\b|\s--force-with-lease\b)"),
        "Force push alters remote git history; confirm explicitly.",
    ),
    (
        re.compile(r"\bgit\s+(reset\s+--hard|clean\s+-[a-zA-Z]*f)"),
        "Destructive git command can discard uncommitted work; confirm explicitly.",
    ),
    (
        re.compile(r"(^|[;&|\s])rm\s+-[a-zA-Z]*r"),
        "Recursive deletion requested; confirm target path carefully.",
    ),
]

SHELL_SECRET_PATTERN = re.compile(
    r"(^|\s|[/\"'])(?:\.env(?:\.[A-Za-z0-9_-]+)?|id_rsa|id_ed25519|[^/\s]+\.(?:pem|key|p12|pfx))(\s|$|[\"'])"
)


def is_sensitive_path(raw_path: str) -> bool:
    """Return True if raw_path points to a likely secret or private key file."""
    if not raw_path:
        return False
    name = Path(raw_path).name
    lower_name = name.lower()

    if lower_name in SENSITIVE_BASENAMES or lower_name.startswith("service-account") and lower_name.endswith(".json"):
        return True
    if any(lower_name.endswith(ext) for ext in SENSITIVE_EXTENSIONS):
        return True
    if lower_name == ".env" or lower_name.startswith(".env."):
        return not any(lower_name.endswith(sfx) for sfx in SAFE_ENV_SUFFIXES)
    return False


def is_within_workspace(raw_path: str, cwd: str) -> bool:
    """Return True if raw_path resolves inside cwd."""
    if not raw_path or not cwd:
        return True
    try:
        base = Path(cwd).resolve()
        candidate = Path(raw_path)
        if not candidate.is_absolute():
            candidate = base / candidate
        resolved = candidate.resolve()
        return resolved == base or base in resolved.parents
    except OSError:
        return False


def evaluate_file_tool(tool_name: str, args: dict[str, Any], cwd: str) -> dict[str, Any]:
    """Evaluate read/write/edit file tool calls."""
    target = str(args.get("Path") or args.get("TargetFile") or "")
    if is_sensitive_path(target):
        return {
            "decision": "deny",
            "reason": f"Blocked by safety_gate: '{target}' matches a protected secret/key file pattern.",
        }
    if not is_within_workspace(target, cwd):
        return {
            "decision": "ask",
            "reason": f"Target path '{target}' is outside workspace '{cwd}'.",
        }
    if tool_name == "read_file":
        return {"decision": "allow"}
    return {"decision": "ask"}


def evaluate_run_command(args: dict[str, Any]) -> dict[str, Any]:
    """Evaluate shell command executions."""
    cmd = str(args.get("CommandLine") or "")
    for pattern, reason in DENY_COMMAND_PATTERNS:
        if pattern.search(cmd):
            return {"decision": "deny", "reason": f"Blocked by safety_gate: {reason}"}

    match = SHELL_SECRET_PATTERN.search(cmd)
    if match:
        matched_token = match.group(0).strip(" \"'")
        if is_sensitive_path(matched_token):
            return {
                "decision": "deny",
                "reason": f"Blocked by safety_gate: shell command references protected secret '{matched_token}'.",
            }

    for pattern, reason in FORCE_ASK_COMMAND_PATTERNS:
        if pattern.search(cmd):
            return {"decision": "force_ask", "reason": reason}

    return {"decision": "ask"}


def evaluate_hook(payload: dict[str, Any]) -> dict[str, Any]:
    """Main PreToolUse decision dispatcher."""
    tool_call = payload.get("toolCall") or {}
    tool_name = str(tool_call.get("name") or "")
    args = tool_call.get("args") or {}
    cwd = str(payload.get("cwd") or "")

    if tool_name in ("read_file", "write_file", "edit_file"):
        return evaluate_file_tool(tool_name, args, cwd)
    if tool_name == "run_command":
        return evaluate_run_command(args)
    return {"decision": "ask"}


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        return 0
    result = evaluate_hook(payload)
    sys.stdout.write(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
