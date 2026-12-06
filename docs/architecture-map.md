# Architecture Map

> Maintain a short, accurate index of this repo so coding agents can jump straight to the right files without burning tokens re-discovering the layout every session.

## High-Level Purpose
- `<1-2 sentence summary of what this repository does>`

## Entry Points & Key Directories
| Area | Path | Responsibility |
| :--- | :--- | :--- |
| Root rules | `AGENTS.md` | Always-on agent instructions (<100 lines) |
| Agent skills | `.agents/skills/` | Progressive-disclosure workflow playbooks |
| Lifecycle hooks | `.agents/hooks.json` | Safety gates, auto-formatting, stop verify check |
| Scripts | `scripts/` | Setup installer and context budget checker |
| Tests | `tests/` | Automated verification for hooks and kit configs |

## Common Flows
1. **Adding a new project workflow**: Add `.agents/skills/<name>/SKILL.md` with clear `name` + `description` triggers instead of growing `AGENTS.md`.
2. **Adding module-specific constraints**: Copy `templates/scoped-AGENTS.md.template` into that module directory as `AGENTS.md`.

## Tech Stack & Dependencies
- `<Runtime / Language / Framework versions>`
- `<Database / Queue / External services>`
