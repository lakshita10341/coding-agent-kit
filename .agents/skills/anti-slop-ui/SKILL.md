---
name: anti-slop-ui
description: >-
  Use this skill whenever designing, building, or reviewing UI screens, game
  HUDs, layouts, or styling so outputs look intentionally crafted rather than
  generic AI-generated templates.
---

# Anti-AI-Slop UI Rules

Craft intentional, human-feeling interfaces. Never emit default AI boilerplate.

## 1. Lock a Distinct Visual Direction First
Before writing UI code, define 3 concrete choices (never repeat the same default across projects):
- **Aesthetic Archetype**: Pick one cohesive style suited to the product/game (e.g., *Tactile Paper & Ink*, *High-Contrast Swiss Grid*, *Warm Tabletop*, *Crisp Retro Arcade*, *Matte Industrial*).
- **Restrained Palette**: 1 dominant neutral surface, 1 crisp primary ink, 1–2 muted secondary tones, and **1** purposeful accent color. Never use rainbow or purple-to-cyan default gradients.
- **Typography & Numbers**: Pair a characterful display/heading treatment with clean readable body text; use tabular numerals (`tnum` / monospace) for scores, timers, and counters so digits never jitter.

## 2. Banned AI-Slop Patterns
- **No gradient/glow soup**: Ban default purple/indigo gradients, neon outer glows on every box, and gratuitous glassmorphism blur.
- **No emoji icons**: Never render `🎮`, `🔥`, `🏆`, `⚙️`, or `✨` as UI icons. Use crisp vector icons or custom geometric `Canvas`/`SVG` paths.
- **No card-in-card clutter**: Avoid nesting rounded bordered cards inside other rounded bordered cards or forcing uniform 3-column feature grids everywhere.
- **No decorative badge noise**: Cut unnecessary pill tags, eyebrow labels above every title, and fake progress/stat widgets.
- **No generic AI copy**: Write terse, domain-authentic labels; never use filler hype copy.

## 3. Layout, Hierarchy & Tactility
- **Surface clarity**: Prefer clean tonal contrast, crisp `1dp`/`1px` hairline dividers, and generous breathing room over heavy drop shadows on every element.
- **Playable-first (for games)**: Dedicate 75%+ of the viewport to the board/canvas; keep HUD controls compact, quiet, and reachable with thumbs (`>=48dp` touch targets).
- **Purposeful motion**: Animate only real state transitions or tactile hit/press feedback (`spring` / snappy `ease-out`). Never add idle pulsing/floating loops to static buttons.

## 4. Pre-Finish Slop Audit
Before claiming UI work is done:
1. Check every new screen/component against the banned list above (gradients, emoji icons, nested cards, badge clutter, jittering numbers).
2. Verify contrast, spacing consistency, and dark/light readability.
3. Fix any generic-looking element before running `verify-before-done`.
