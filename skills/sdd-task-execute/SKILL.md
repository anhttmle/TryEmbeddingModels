---
name: sdd-task-execute
description: >-
  Implement exactly one named SDD task with a failing test first. Use when
  the user asks to implement, execute, or do a specific task from tasks.md.
  Follow this skill to the end. Do not start a second task.
---

# Execute one task

Follow the steps in order. Do not edit application code before step 4. If a stop condition matches, stop and ask.

## Locate

1. Spec root: the directory whose child folders contain `requirements.md`. If none exists, stop.
2. Feature folder: the child folder that owns the named task.
3. Test and source paths come from `design.md` and the repo. When the design names no file, search the repo and state the path before editing.

## Stop

- `requirements.md` or `design.md` is missing.
- The request names more than one task. Ask which single task to do.
- The task is ambiguous. Ask before writing a test.
- A choice is not covered by the spec. Write the decision log entry in step 5, then continue. Do not choose silently.

## Steps

### 1. Read

Read `requirements.md`, `design.md`, and `decision_log.md` in the feature folder. When the task crosses a caller/callee boundary, also read the repo's interface notes if they exist.

### 2. State the scope

Reply with this block before any edit:

```
Task: <id> <title>
Will do: <outcome>
Will not do: <the next task, or the nearest neighboring change>
Covers: AC-<feature-id>-<n>
```

### 3. Mark in progress

Follow `update-backlog` and set this task to in progress.

### 4. Test first

1. Add tests for this task's acceptance criteria, next to the module the repo already tests.
2. Run that module's existing test command. Read it from the module's Makefile, package script, or repo docs. If you cannot find one, ask.
3. Confirm the new tests fail for the expected reason.
4. Implement only enough to make those tests pass. Run them again and confirm they pass.

### 5. Log an undescribed decision

If you had to choose something the spec does not state, append this before more code:

```markdown
## DL-<feature-id>-<n> — <title>

**Date:** YYYY-MM-DD
**Context:** Why this came up.
**Decision:** What was chosen.
**Consequence:** What later work must follow.
```

### 6. Check the contract

If the task changed an interface, follow `verify-api-contract` for that operation before you finish.

### 7. Mark done and report

Follow `update-backlog` and set this task to done. Then answer:

1. What changed?
2. Which acceptance criteria do the tests cover, and did they pass?
3. Was a decision log entry added?

## Done when

The named task's new tests passed, no other task was started, and the backlog row for this task is done.

## Rules

- Do the named task only.
- Do not delete unrelated dead code.
- Do not restyle or refactor neighboring code.
- Every changed line traces to this task.
