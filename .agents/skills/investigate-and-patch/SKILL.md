---
name: investigate-and-patch
description: >-
  Use this skill when fixing bugs, diagnosing failing tests, debugging errors,
  or making small behavior changes where root cause is not yet proven.
---

# Investigate and Patch

Diagnose before editing; fix at the narrowest responsible layer.

## Steps

1. **Reproduce first**: Run the failing test or minimal reproduction command to observe the actual error.
2. **Trace root cause**: Search for the failing symbol/stack frame and read only the relevant function + callers. Form a clear hypothesis backed by file/line evidence before editing.
3. **Patch narrowly**: Fix the underlying cause at the responsible layer—avoid band-aid try/except wrappers or duplicating logic elsewhere.
4. **Add regression proof**: Add or update a focused test that fails without the fix and passes with it.
5. **Verify**: Run `verify-before-done` on the affected tests and surrounding suite.
