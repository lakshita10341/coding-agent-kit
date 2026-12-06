---
name: token-discipline
description: >-
  Use this skill when working in a large repository, hitting long sessions,
  or when asked to minimize token usage, context bloat, or read overhead.
---

# Token Discipline

Maximize coding quality per token by keeping raw file noise out of the main context window.

## Steps

1. **Start from the map**: Read `docs/architecture-map.md` (if present) before running broad directory listings.
2. **Locate before reading**: Use `rg -n` or `grep -rn` with narrow globs to find exact symbols, call sites, and line numbers.
3. **Read small slices**: Read only the relevant 40–150 line block around a match. Avoid reading entire files >200 lines unless explicitly required.
4. **Never re-read**: Do not re-read lines already in context unless you or a tool modified that file.
5. **Batch independent calls**: Run independent searches or targeted reads in parallel rather than one-by-one.
6. **Filter noisy command output**: Pipe verbose test/build logs through `tail -n 60`, `--quiet`, or targeted test filters so failures stay visible without dumping thousands of lines.
7. **Isolate heavy exploration**: If a lookup requires scanning >5 files or reading large logs, delegate to a read-only subagent (`subagent-delegation`) and require a `file:line` summary back.
8. **Run budget check**: Periodically run `python3 scripts/check-context-budget.py` when editing `AGENTS.md` or skills.
