---
name: sdd-requirements
description: >-
  Interview the user and write requirements.md for one feature. Use when the
  user asks to create requirements, spec a feature, write requirements.md, or
  start a feature that has no requirements yet. Follow this skill to the end
  before writing the file.
---

# Write requirements.md

This is the first spec step. Design and tasks come later. Do not infer scope. Do not change application code.

Follow the phases in order. Finish the phase output before the next phase. If a stop condition matches, stop and ask.

## Locate

1. Spec root: the directory whose child folders contain `requirements.md`. If none exists, use `specs/`.
2. Continue the feature-id scheme already used in that root. If there is no scheme, ask for a feature id and a short kebab-case name.
3. Feature folder: `<spec-root>/<feature-id>-<short-name>/`.

## Stop

- The user has not confirmed the summary in phase 2.
- Two answers contradict each other. Ask which one stands. Do not pick one.

## Phase 1 — Ask

Ask every question the user has not already answered. Put them in one message. Do not write a file in that turn.

1. **Goal and actors.** What problem does this solve, and for whom?
2. **Happy path.** What does the user do, step by step, and what is the result?
3. **Edges.** What happens on missing data, denial, or failure? What limits apply? Which actions need confirmation?
4. **Non-goals.** What must this version leave out?
5. **Constraints.** Which existing modules must be reused? Any platform, performance, or privacy limit? Does this need a new service, or only a caller?

## Phase 2 — Confirm

Post this summary and wait:

```
Feature: <id and name>
Goal: <one sentence>
Actors: <list>
Happy path: <3–5 steps>
Edge cases: <short list>
Non-goals: <list>
Constraints: <list>
```

Ask what to change before you write `requirements.md`. Apply the changes and show the summary again if they ask for any.

## Phase 3 — Write

Create the feature folder if needed. Write `requirements.md`:

```markdown
# <feature-id> — <Feature name> — Requirements

## Goal
<1–2 sentences: outcome and who it is for>

## Users / Actors
- **<Actor>:** <role>

## Functional Requirements

1. The system SHALL <one testable behavior>.
2. The system SHALL ...

## Non-goals
- This version does not include <X>.

## Technical Constraints
- <constraint>

## Acceptance Criteria

**AC-<feature-id>-1:** <scenario name>
Given <initial state>
When <actor action>
Then <observable result>
```

Writing rules:

- `SHALL` is mandatory. `SHOULD` is a recommendation. One behavior per requirement.
- Every requirement is testable. Ban vague wording such as "works well".
- One acceptance criterion covers one requirement or one edge. Keep Given, When, and Then. State numbers, messages, and limits.

## Phase 4 — Close

1. Create `decision_log.md` in the feature folder if it is missing:

```markdown
# <feature-id> — <Feature name> — Decision Log
```

2. Reply with the requirement count, the acceptance-criterion count, and any features this one depends on.
3. Tell the user the next step is the `sdd-design` skill.

## Done when

`requirements.md` matches the confirmed summary, an empty decision log exists, and the reply includes the counts. Application code is unchanged.

## Rules

- Do not write `design.md`, `tasks.md`, or application code in this skill.
- Do not add requirements the user did not confirm.
