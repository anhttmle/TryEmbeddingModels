---
name: verify-api-contract
description: >-
  Compare a caller and a callee against the feature spec and report contract
  gaps. Use when the user asks to verify a contract, check an API mismatch,
  check client/server integration, or review the interface after a feature
  change. Follow this skill to the end. Report first; edit only if the user
  asks to fix.
---

# Verify an interface contract

Report gaps. Do not edit code unless the user asks you to fix them.

Follow the steps in order. If a stop condition matches, stop and ask.

## Locate

1. Spec root: the directory whose child folders contain `requirements.md`. If none exists, stop.
2. Feature folder: the child folder the user named. If they did not name one, ask.
3. Caller and provider files come from `design.md`. If the design names no file, search the repo and list the files you used before judging them.

## Stop

- The feature or the operation list is unclear. Ask.
- `design.md` has no interface section. Stop and say the design must name the operations first.

## Source of truth

1. The feature's `requirements.md` and `design.md`.
2. When those are silent on a detail, the provider implementation that the design names.
3. A difference already recorded in `decision_log.md` is intentional. Mark it documented, not a gap.

## Steps

### 1. List operations

Take each operation from `design.md`: caller, provider, name, input, output, errors.

### 2. Read both sides

Read the provider definition and the caller call site for each operation. Use repo interface notes when they exist.

### 3. Compare

For each operation, check:

- The caller invokes an operation the provider actually exposes.
- Input names and types match.
- Output shape matches what the caller reads.
- Query, pagination, and error codes match on both sides.

### 4. Report

```
| Operation | Provider | Caller | Gap | Fix on |
```

Use "none" in Gap when the row matches. For each real gap, name the file and the change that would align it with the source of truth.

End with counts: operations checked, gaps, documented differences.

### 5. Fix only on request

When the user asks to fix a gap:

- Change the side that disagrees with the source of truth.
- Append a decision log entry:

```markdown
## DL-<feature-id>-<n> — <title>

**Date:** YYYY-MM-DD
**Context:** The gap.
**Decision:** Which side changed.
**Consequence:** What callers or providers must now match.
```

## Done when

The report table covers every operation in the design, and no file changed unless the user asked to fix a gap.
