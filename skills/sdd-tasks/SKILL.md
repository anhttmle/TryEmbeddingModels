---
name: sdd-tasks
description: >-
  Break a feature into tasks.md from its requirements and design. Use when
  the user asks for a task list, a breakdown, or tasks.md, or when both
  requirements.md and design.md already exist and tasks do not. Follow this
  skill to the end. Do not implement.
---

# Write tasks.md

Do not change application code.

Follow the steps in order. If a stop condition matches, stop and ask.

## Locate

1. Spec root: the directory whose child folders contain `requirements.md`. If none exists, stop.
2. Feature folder: the child folder for the feature the user named.

## Stop

- `requirements.md` or `design.md` is missing. Name the missing file and tell the user which skill writes it (`sdd-requirements` or `sdd-design`).
- An acceptance criterion has no obvious task. Ask whether to drop it or add a task. Do not drop it silently.

## Steps

### 1. Read

Read the feature's `requirements.md` and `design.md` before writing.

### 2. Write `tasks.md`

```markdown
# <feature-id> — <Feature name> — Tasks

## 1. <Group>
### 1.1 <Task>
**Outcome:** <one sentence>
**Test first:** <behavior the failing test must prove>
**Covers:** AC-<feature-id>-<n>
```

Rules for the breakdown:

- Two levels only: `1`, then `1.1`. At most 10 top-level groups.
- Each task has one outcome, names the acceptance criteria it covers, and can be finished without a later task.
- Cover every acceptance criterion at least once.
- Include only work `design.md` describes. No optimize, refactor, or nice-to-have tasks.
- Split caller and provider into separate groups only when the design has both.
- If the feature's module does not exist yet, task 1.1 is scaffold plus a green empty test run, using the repo's existing test runner. If the module exists, task 1.1 is the first behavior.

### 3. Record the new tasks

Follow `update-backlog`. Add each new task as not started.

### 4. Report

Reply with the group count, the task count, and two lists: acceptance criteria covered, and acceptance criteria with no task.

## Done when

`tasks.md` is written, the backlog lists the new tasks as not started, and the reply includes the uncovered-criteria list (or states that the list is empty). Application code is unchanged.

## Rules

- Do not implement a task in this skill.
- Do not renumber tasks that already exist unless the user asks.
