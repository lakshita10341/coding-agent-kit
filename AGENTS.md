# Project Agent Instructions

> Keep this file under ~100 lines. Put deep workflows in `.agents/skills/` and directory rules in `<subdir>/AGENTS.md` so always-on context stays small.

## Repository Map & Memory
- Architecture & entry points: `docs/architecture-map.md` (read before broad exploration)
- Session handoffs / decisions: `docs/session-memory.md`

## Core Commands
<!-- Replace these placeholders when installing into a target project -->
- Test: `python3 -m unittest discover -s tests`
- Budget check: `python3 scripts/check-context-budget.py`
- Lint: `<add project lint command>`
- Build: `<add project build command>`

## Token & Context Discipline
1. **Locate before reading**: Search with `rg`/`grep` first to find exact symbols and line numbers. Never read whole files >200 lines when a targeted line range suffices.
2. **Don't re-read**: Do not re-read files or command outputs already in context unless the file changed.
3. **Offload noisy work**: Delegate broad codebase surveys, multi-file scans, or independent parallel reviews to subagents with a strict return format (`file:line` + concise summary).
4. **Skip unnecessary exploration**: Once you know the target files and edit, implement and test directly.
5. **Concise output**: State what changed, what was verified, and clickable file links. Avoid repeating file contents back to the user.

## Engineering & Safety Rules
- Make the smallest, cleanest change that solves the root cause; avoid duplicating logic or adding speculative abstractions.
- Preserve unrelated comments, docstrings, and surrounding behavior.
- Never read, print, or commit secrets (`.env`, `*.pem`, `*.key`, credentials).
- Never bypass failing tests, linters, type checks, or security gates.

## Git & PR Rules
- Keep PRs small and single-purpose. Use Conventional Commits (`feat:`, `fix:`, `refactor:`, `docs:`, `test:`, `chore:`).
- Never force-push `main`/`master` or commit directly to protected branches without explicit approval.
- Before opening a PR or claiming completion, run the `verify-before-done` and `pr-workflow` skills.

## On-Demand Skills (`.agents/skills/`)
Load these only when the task matches:
- `repo-bootstrap`: Scaffold a new repo from an idea and auto-fill commands & architecture map.
- `anti-slop-ui`: Enforce intentional UI/UX design and audit out generic AI-slop patterns.
- `token-discipline`: Deep context-saving patterns for large repos.
- `investigate-and-patch`: Root-cause diagnosis before editing + minimal surgical fix.
- `subagent-delegation`: Splitting large or noisy tasks across isolated subagents.
- `verify-before-done`: Mandatory post-edit test/lint verification and honest reporting.
- `code-review`: Terse, high-signal diff review (`file:line | issue | fix`).
- `pr-workflow`: Branch hygiene, commit formatting, and structured PR descriptions.
