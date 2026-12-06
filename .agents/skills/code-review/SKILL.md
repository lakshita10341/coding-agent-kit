---
name: code-review
description: >-
  Use this skill when the user asks for a code review, PR review, diff audit,
  or pre-merge quality and security check on staged or branch changes.
---

# Code Review

Deliver high-signal, low-token review comments focused on correctness, safety, and maintainability.

## Steps

1. **Gather the diff**:
   - Staged/working changes: `git diff` / `git diff --staged`
   - Branch vs base: `git diff main...HEAD` (or `master...HEAD`)
2. **Review against the 6 core axes**:
   - **Correctness & Edge Cases**: Nulls, empty inputs, off-by-one, race conditions, error handling.
   - **Security & Secrets**: Injection risks, auth/permission checks, path traversal, leaked keys/tokens.
   - **Duplication & Design**: Repeated logic that should share a helper; overly deep nesting; unnecessary abstractions.
   - **Tests & Assertions**: Missing regression tests, mocked-out assertions that prove nothing, skipped checks.
   - **Performance**: Unbounded loops, N+1 queries, blocking I/O in hot paths.
   - **Scope Hygiene**: Unrelated edits, dead code, debug logs.
3. **Format findings tersely**:
   - Group by severity (`Blocker`, `Should Fix`, `Nit`).
   - One line per finding: `[Severity] path/to/file.ext:line — problem — concrete fix`
   - If no issues are found, explicitly state what diff/scope was checked and note any unverified areas (e.g., tests not run).
