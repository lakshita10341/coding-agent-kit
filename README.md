# Coding Agent Kit

A lean, token-optimized coding agent starter kit for **Antigravity** and open **`AGENTS.md` + `.agents/skills/`** workflows.

Designed to keep always-on context tiny while giving coding agents strong defaults for PRs, code reviews, debugging, verification, and safety.

## What's Inside

| Component | Purpose |
| :--- | :--- |
| [AGENTS.md](./AGENTS.md) | Lean always-on root rules (<100 lines) covering commands, token discipline, PR/git rules, and skill routing |
| [.agents/skills/](./.agents/skills) | Progressive-disclosure playbooks (`repo-bootstrap`, `anti-slop-ui`, `token-discipline`, `pr-workflow`, `code-review`, `verify-before-done`, `investigate-and-patch`, `subagent-delegation`) |
| [.agents/hooks.json](./.agents/hooks.json) | Lifecycle hooks: `PreToolUse` safety gate, `PostToolUse` auto-formatter, and `Stop` verification reminder |
| [.github/pull_request_template.md](./.github/pull_request_template.md) | Structured PR template requiring scope, risk, and post-edit verification output |
| [docs/architecture-map.md](./docs/architecture-map.md) | Fast onboarding map so sessions start at the right files without wasted searches |
| [docs/session-memory.md](./docs/session-memory.md) | Lightweight decision & handoff log for multi-session work |
| [templates/](./templates) | Subdirectory-scoped `AGENTS.md`, global `AGENTS.md`, `plugin.json`, and minimal MCP config |
| [scripts/check-context-budget.py](./scripts/check-context-budget.py) | Audits rule sizes, token estimates, skill frontmatter, and `hooks.json` validity |
| [scripts/install.sh](./scripts/install.sh) | Installs the kit into any target repository (or delegates `--global`) without overwriting existing files |
| [scripts/install-global.sh](./scripts/install-global.sh) | Installs universal skills, hooks, and rules once as a global plugin under `~/.gemini/config/plugins/coding-agent-kit/` |

## Prerequisites

- **Python 3.10+** (used by the lifecycle hooks and context-budget checker; standard library only)
- **Git** (used by the `Stop` verification gate)
- Optional formatters for `auto_format.py`: `ruff` or `black` (Python), `gofmt` (Go), `shfmt` (Shell), or project-local `prettier` (JS/TS/JSON/CSS)

## Setup

### Option 1: Per-Repo Setup (Recommended for Teams)

Clone this repository once, then install the kit into any target project:

```bash
git clone <your-repo-url> coding-agent-kit
./coding-agent-kit/scripts/install.sh /path/to/your-project
```

Pass `--force` if you want to overwrite existing files in the target repo.

After installing into your project:
1. Edit `AGENTS.md` in your project to set real `Test`, `Lint`, and `Build` commands under `Core Commands`.
2. Fill in `docs/architecture-map.md` with your project's key directories, entry points, and common flows.
3. Add subdirectory rules where needed by copying `templates/scoped-AGENTS.md.template` to `<subdir>/AGENTS.md`.
4. Verify your setup stays within context limits:
   ```bash
   python3 scripts/check-context-budget.py
   ```
5. Commit `AGENTS.md`, `.agents/`, `.github/pull_request_template.md`, and `docs/` so your whole team shares the setup.

### Option 2: Global + Per-Repo Hybrid (Recommended for Solo Developers)

Install universal skills, lifecycle hooks, and global rules **once** as an isolated plugin (so it never collides with existing files in `~/.gemini/config/`):

```bash
./coding-agent-kit/scripts/install-global.sh
# Or equivalently:
./coding-agent-kit/scripts/install.sh --global
```

This installs to `~/.gemini/config/plugins/coding-agent-kit/` (override with `$ANTIGRAVITY_CONFIG_DIR` or `--target <dir>`), containing:
- `plugin.json` — plugin manifest
- `rules/AGENTS.md` — universal token, safety, and PR rules (no repo placeholders)
- `hooks.json` + `hooks/` — safety gate, auto-formatter, and stop verification gate
- `skills/` — all 8 progressive-disclosure skills

To update or remove the global plugin:
```bash
./coding-agent-kit/scripts/install-global.sh --force      # overwrite existing plugin files
./coding-agent-kit/scripts/install-global.sh --uninstall  # remove the global plugin
```

In individual repositories, you only need a small `AGENTS.md` (project test/lint/build commands), `docs/architecture-map.md`, and `.github/pull_request_template.md`. Workspace customizations take precedence over global ones if both define the same skill or rule.

### Option 3: Reference a Shared Skills Folder via `.agents/skills.json`

To keep skills in one central clone while enabling them in another repo, create `.agents/skills.json` in the target repo:

```json
{
  "entries": [
    { "path": "/path/to/coding-agent-kit/.agents/skills" }
  ]
}
```

## How Token Optimization Works

1. **Tiny always-on footprint**: `AGENTS.md` stays short (~60 lines / <1K tokens) so it doesn't crowd the 24 KB per-file or 20,000-token rules budget.
2. **Progressive disclosure**: Detailed procedures live in `.agents/skills/*/SKILL.md` and `references/`. Only skill names and short descriptions load upfront; full instructions load only when a task matches.
3. **Scoped rules**: Module-specific rules go in `<subdir>/AGENTS.md` (via `templates/scoped-AGENTS.md.template`) instead of bloating the root file.
4. **Search-before-read & subagent isolation**: Agents search with `rg`/`grep` first, read narrow line ranges, and offload multi-file scans to subagents that return `file:line` summaries.
5. **Minimal MCP schemas**: Keep unused MCP servers disabled (`templates/mcp_config.minimal.json`) so tool definitions don't consume context on every turn.

## Lifecycle Hooks Overview

- **`safety_gate.py` (`PreToolUse`)**:
  - **Denies** catastrophic shell commands (`rm -rf /`, `curl ... | sh`, force-push to `main`/`master`) and reads/writes to `.env`, `*.pem`, `*.key`, `id_rsa`, and credential files (while allowing `.env.example` / `.env.template`).
  - **Forces confirmation** (`force_ask`) on risky git/delete commands (`git reset --hard`, `git clean -f`, force-push to feature branches, `rm -rf`).
  - **Allows** workspace-local `read_file` on non-secret files; keeps `ask` on writes and shell commands so your normal permission settings remain intact.
- **`auto_format.py` (`PostToolUse`)**:
  - Automatically runs `ruff format` / `black` (`.py`), `gofmt` (`.go`), `shfmt` (`.sh`), or project-local `prettier` when installed.
- **`stop_verify_gate.py` (`Stop`)**:
  - Checks if the git working tree has uncommitted changes and reminds the agent **at most once per diff state** to ensure tests/checks ran after the final edit (respects `continuationActive` to prevent loops).

## Verify This Kit

```bash
python3 scripts/check-context-budget.py
python3 -m unittest discover -s tests -v
```
