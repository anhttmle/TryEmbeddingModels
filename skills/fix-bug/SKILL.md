---
name: fix-bug
description: >-
  Fix a bug only after checking the feature spec and, when an interface is
  involved, the caller/callee contract. Use when the user reports a bug,
  regression, wrong behavior, or something that does not match the
  requirements. Follow this skill to the end. Do not edit code before the
  root-cause gate.
---

# Fix a bug

Do not edit application code until step 4 is done. Every change traces to the spec or to a confirmed contract gap.

Follow the steps in order. If a stop condition matches, stop and ask.

## Locate

1. Spec root: the directory whose child folders contain `requirements.md`. If none exists, stop and ask which behavior is correct.
2. Feature folder: the child folder that matches the symptom.
3. Source, tests, and interface definitions come from that feature's `design.md` and the repo. State any path you had to discover before editing.

## Stop

- Expected behavior or a reproduction is missing, and the spec does not supply the expected behavior. Ask before investigating further.
- Step 1 classifies the bug as a spec gap or a contradiction. Ask the user. Do not guess, and do not edit the spec to match the code.
- The spec and the contract disagree about which side is wrong. Ask.

## Steps

### 1. Record the symptom

```
Symptom:
Affected area:
Feature:
Reproduction:
Expected vs actual:
```

### 2. Check the spec

Read `requirements.md`, `design.md`, and `decision_log.md` for that feature. For a full cross-file audit, follow `verify-spec`.

Answer before step 3:

1. What is the correct behavior? Quote the requirement or acceptance criterion.
2. Is this wrong code, a contract mismatch, or a spec gap?
3. Does a decision log entry already cover it? If it does, follow that entry.

| Class | Action |
|---|---|
| Wrong implementation | Spec is clear. Change code to match it. |
| Contract mismatch | Spec is clear and the two sides differ. Change the side that breaks the spec. |
| Spec gap or contradiction | Stop and ask. |

### 3. Check the contract

Do this when the bug involves a request, a response, a field, a status, or behavior between a caller and a callee. Follow `verify-api-contract`.

The providing side named by the spec is the source of truth. Record each gap:

```
| Operation | Provider | Caller | Gap |
```

### 4. State root cause

Reply with this block before any edit:

```
Root cause:
Class: implementation | contract | spec gap
Change:
Leave untouched:
```

Proceed only when the spec states the expected behavior, or the user has confirmed the fix direction.

### 5. Reproduce with a test

1. Write a test that fails for the expected behavior quoted in step 2.
2. Run that module's existing test command and confirm the failure.
3. Then change the implementation.

### 6. Patch

Change only enough for that test to pass and for the code to match the spec. Match the file's current style.

If the fix needs a decision the spec does not state, append:

```markdown
## DL-<feature-id>-<n> — <title>

**Date:** YYYY-MM-DD
**Context:** The bug, and why a decision was required.
**Decision:** What was chosen.
**Consequence:** What later work must follow.
```

### 7. Verify and report

Re-run the failing test and the nearest existing tests for that module. If an interface changed, recheck the contract.

Reply with:

1. Root cause and class.
2. Spec quote used as the source of truth.
3. What changed.
4. Which test now passes.
5. Whether a decision log entry was added.

## Done when

The reproduction test passes, the change matches the quoted spec, and untouched areas stayed untouched.

## Rules

- Do not edit code before step 4.
- Do not change the caller when the provider matches the spec, unless the user asks. Record the gap either way.
- Do not change the provider to the caller's current behavior when that behavior has no acceptance criterion.
- Every changed line traces to the confirmed root cause.
