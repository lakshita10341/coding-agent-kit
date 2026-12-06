---
name: subagent-delegation
description: >-
  Use this skill when a task spans many files, requires broad codebase
  exploration, has independent parallel workstreams, or needs isolated diff review.
---

# Subagent Delegation

Keep the primary context window clean by delegating noisy or parallelizable work.

## When to Delegate
- **Cold-start exploration**: Finding where a feature lives across >5 files.
- **Parallel independent work**: Auditing multiple modules, running separate review angles (security vs tests vs style), or editing disjoint files in isolated workspaces.
- **Heavy log/output triage**: Scanning large build/test outputs to extract root-cause lines.

## When NOT to Delegate
- The exact file and symbol are already known (edit directly).
- A single 1–2 tool lookup is faster inline.

## Subagent Brief Template
Always give a subagent a bounded contract:
1. **Goal**: Exact question or file scope owned.
2. **Constraints**: Read-only vs isolated branch workspace; do not expand scope.
3. **Return Format**: Require `file:line` citations + <=10 bullets (no raw file dumps).
