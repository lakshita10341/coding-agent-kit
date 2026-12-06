---
name: verify-before-done
description: >-
  Use this skill before claiming a task is complete, after making code or
  config edits, or when validating an existing implementation.
---

# Verify Before Done

Never claim code works by inspection alone. Prove it with post-edit execution.

## Steps

1. **Check workspace state**: Run `git status --short` to confirm only intended files were modified.
2. **Run targeted tests first**: Execute the narrowest test suite covering your edits, then broader checks if relevant (lint, typecheck, build).
3. **Enforce freshness**: Every reported pass MUST come from a command executed *after* your final edit. If you edit a file after running tests, re-run the tests.
4. **No silent skips or relaxed assertions**: Do not disable failing tests or weaken assertions to make a suite pass.
5. **Report honestly**:
   - State exact commands run, pass/fail counts, and scope (e.g. unit vs integration, mocked vs live).
   - Explicitly list anything that could not be tested or verified in this environment.
