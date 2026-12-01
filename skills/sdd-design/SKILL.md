---
name: sdd-design
description: >-
  Write design.md for one feature from its requirements. Use when the user
  asks to design a feature, write design.md, or continue a feature that
  already has requirements.md. Follow this skill to the end. Do not implement.
---

# Write design.md

Do not change application code. Do not write `tasks.md` here.

Follow the steps in order. If a stop condition matches, stop and ask.

## Locate

1. Spec root: the directory whose child folders contain `requirements.md`. If none exists, stop. There is nothing to design.
2. Feature folder: the child folder for the feature the user named.

## Stop

- `requirements.md` is missing. Tell the user to run `sdd-requirements` first.
- An acceptance criterion is ambiguous or contradicts another. Ask before writing.
- The design needs a behavior the requirements do not state. Ask. Do not add it as a nice-to-have.

## Steps

### 1. Read

Read, in order:

1. The feature's `requirements.md`, the whole file.
2. `decision_log.md` in this feature and in features it depends on, when those files exist.
3. Repo docs that describe layout or interfaces (for example `AGENT.md`), when they exist.

### 2. Write `design.md`

Create `design.md` in the feature folder:

```markdown
# <feature-id> — <Feature name> — Design

## 1. Architecture
End-to-end flow across the modules this repo already has.

## 2. Data model
New records or fields only. Do not restate another feature's model.

## 3. Interface contracts
For each operation: caller, provider, name, input, output, errors.
Match the interface style the repo already uses.

## 4. Components
Modules and functions to add or change. Use paths that already exist in the repo.

## 5. Errors
Each failure, and what the caller observes.

## 6. Tests
Which behaviors get a test, and which existing test command runs them.
```

### 3. Log decisions

Append each design choice that the requirements do not already fix:

```markdown
## DL-<feature-id>-<n> — <title>

**Date:** YYYY-MM-DD
**Context:** Why this came up.
**Decision:** What was chosen.
**Consequence:** What later work must follow.
```

## Done when

The reply lists the operations in section 3 and the acceptance criteria each one covers. Any criterion with no operation is called out. Application code is unchanged.

## Rules

- Describe only what `requirements.md` requires.
- Do not put implementation code in `design.md`.
- Do not invent a new top-level layout. Name modules the repo already has. If a new module is required, say so in the design and record a decision.
