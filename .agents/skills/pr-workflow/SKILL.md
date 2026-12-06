---
name: pr-workflow
description: >-
  Use this skill when preparing commits, creating a pull request, writing a PR
  description, checking branch readiness, or reviewing git history before push.
---

# PR Workflow

Ensure every pull request is small, clean, verified, and easy for humans to review.

## Steps

1. **Inspect scope**: Run `git status` and `git diff --stat` to confirm all changes belong to one cohesive goal. Split unrelated cleanups into a separate PR.
2. **Audit diff for hygiene**: Check `git diff` for leftover debug prints, commented-out code, unused imports, or accidental secret files (`.env`, keys, tokens).
3. **Verify after final edit**: Run the `verify-before-done` checks (tests, lint, build). Do not mark checks passed unless observed after the final edit.
4. **Format commits**: Use Conventional Commits (`<type>(<scope>): <subject>` <= 50 chars, imperative mood; body only if the *why* is non-obvious).
5. **Draft PR description**: Follow `.github/pull_request_template.md`:
   - 1–3 concise bullets on *what* changed and *why*.
   - Explicit scope/risk and any migrations or breaking changes.
   - Exact verification commands run and their real observed output.
6. **Detailed checklist**: If needed for complex releases or edge cases, read [pr-checklist.md](./references/pr-checklist.md).
