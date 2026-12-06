---
name: repo-bootstrap
description: >-
  Use this skill when starting a brand-new repository from an idea, scaffolding
  an initial project MVP, or initializing code, tests, AGENTS.md commands, and
  docs/architecture-map.md.
---

# Repo Bootstrap

Turn a user idea in a fresh repository into a minimal working codebase with verified tests and accurate agent metadata.

## Steps

1. **Inspect current state**: Check top-level files (`ls -la`) to see whether `AGENTS.md`, `docs/architecture-map.md`, or source files already exist. Preserve existing customizations.
2. **Clarify & bound MVP scope**: If the target language, framework, or core workflow is ambiguous, ask brief clarifying questions first. Build only the smallest end-to-end MVP slice (avoid speculative features or premature abstractions).
3. **Scaffold project & tests**:
   - Create `.gitignore`, dependency/manifest files, clean minimal source modules, and `README.md`.
   - Write real unit/integration tests covering the core behavior.
4. **Update agent metadata to match reality**:
   - Update `AGENTS.md` (or create a lean <80-line `AGENTS.md` if missing) with the exact working `Test`, `Lint`, and `Build` commands under `Core Commands`.
   - Update `docs/architecture-map.md` (or create it) with the actual entry points, directory responsibilities, and stack.
   - Only add `<subdir>/AGENTS.md` when a subdirectory has distinct tooling or rules.
5. **Verify before reporting**:
   - Run the new project's test and lint/build commands after the final edit (`verify-before-done`).
   - If `scripts/check-context-budget.py` exists, run `python3 scripts/check-context-budget.py`.
   - Report exact files created and observed check results.
