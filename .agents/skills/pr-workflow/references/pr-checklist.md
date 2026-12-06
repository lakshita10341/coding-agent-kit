# Detailed PR & Commit Reference

## Conventional Commit Types
- `feat`: New user-facing feature or capability
- `fix`: Bug fix
- `refactor`: Code restructuring without behavior change
- `perf`: Performance improvement
- `test`: Adding or updating tests only
- `docs`: Documentation changes only
- `chore`: Tooling, dependencies, CI, or config maintenance

## Pre-PR Quality Checklist
- [ ] Branch is rebased/up-to-date with target base branch without merge conflicts
- [ ] Diff stays focused (< ~400 lines changed where practical, or logically split)
- [ ] Public APIs / config changes documented in `README.md` or `docs/architecture-map.md`
- [ ] New behavior and bug fixes have targeted regression tests
- [ ] Error paths fail cleanly with actionable messages (no silent swallows)
- [ ] No hardcoded credentials, local paths, or disabled test assertions
- [ ] `git diff --cached` / `git diff` reviewed line-by-line before push
