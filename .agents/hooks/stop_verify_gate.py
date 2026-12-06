#!/usr/bin/env python3
"""Stop verification gate for coding-agent-kit.

Reminds the agent at most once per dirty diff state to verify modified code
before finishing, avoiding infinite continuation loops.
"""

from __future__ import annotations

import hashlib
import json
import subprocess
import sys
import tempfile
from pathlib import Path
from typing import Any


def get_dirty_fingerprint(cwd: str) -> str | None:
    """Return a short hash of uncommitted git changes, or None if clean/not git."""
    try:
        status = subprocess.run(
            ["git", "status", "--porcelain"],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        if status.returncode != 0 or not status.stdout.strip():
            return None
        diff_stat = subprocess.run(
            ["git", "diff", "--stat"],
            cwd=cwd,
            capture_output=True,
            text=True,
            timeout=3,
            check=False,
        )
        combined = f"{status.stdout}\n{diff_stat.stdout}"
        return hashlib.sha256(combined.encode("utf-8")).hexdigest()[:16]
    except Exception:
        return None


def evaluate_stop(payload: dict[str, Any], state_dir: Path | None = None) -> dict[str, Any]:
    """Return {'decision': 'continue', 'reason': ...} once per dirty state, else stop."""
    if payload.get("continuationActive"):
        return {"decision": "stop"}
    if payload.get("terminationReason") != "NO_TOOL_CALL":
        return {"decision": "stop"}

    cwd = str(payload.get("cwd") or "")
    if not cwd or not Path(cwd).is_dir():
        return {"decision": "stop"}

    fingerprint = get_dirty_fingerprint(cwd)
    if not fingerprint:
        return {"decision": "stop"}

    conv_id = str(payload.get("conversationId") or "default")
    safe_conv = "".join(c for c in conv_id if c.isalnum() or c in "-_") or "default"
    marker_dir = state_dir or Path(tempfile.gettempdir())
    marker_file = marker_dir / f"coding-agent-kit-stop-{safe_conv}.state"

    try:
        if marker_file.is_file() and marker_file.read_text(encoding="utf-8").strip() == fingerprint:
            return {"decision": "stop"}
        marker_file.write_text(fingerprint, encoding="utf-8")
    except OSError:
        return {"decision": "stop"}

    return {
        "decision": "continue",
        "reason": (
            "Uncommitted workspace changes detected. Before finishing, ensure "
            "you ran targeted tests/checks AFTER your final edit (per verify-before-done) "
            "and reported observed results honestly. If already verified, summarize and conclude."
        ),
    }


def main() -> int:
    try:
        payload = json.load(sys.stdin)
    except Exception:
        sys.stdout.write(json.dumps({"decision": "stop"}))
        return 0
    result = evaluate_stop(payload)
    sys.stdout.write(json.dumps(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
