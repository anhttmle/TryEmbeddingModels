---
name: update-backlog
description: >-
  Update the project backlog when a task is created, started, finished,
  blocked, or cancelled. Use when the user asks to update the backlog or
  mark a task, and at the start and end of sdd-task-execute. Follow this
  skill to the end. Change only the named task's row.
---

# Update the backlog

Follow the steps in order. Change only the named task.

## Locate

1. Spec root: the directory whose child folders contain `requirements.md`. If none exists, use `specs/`.
2. Backlog file: `BACKLOG.md` inside the spec root. If the repo already documents a different backlog path, use that path.
3. Task titles come from `###` headings in the feature's `tasks.md`.

## Stop

- The user, or the calling skill, did not name a task id and a status. Ask.
- The status is not one of: not started, in progress, done, blocked, cancelled.

## Status marks

| Status | Mark |
|---|---|
| Not started | `[ ]` |
| In progress | `[-]` |
| Done | `[x]` |
| Blocked | `[!]` |
| Cancelled | `[-x]` |

Use marks so the file stays plain text and does not depend on an emoji font.

## Steps

### 1. Read

If the backlog file is missing, create it from the template, then add a row for every task heading under the spec root.

If it exists, find the row with this task id.

### 2. Template

Keep an existing table's columns. Use this template only when creating the file:

```markdown
# Project backlog

_Last updated: YYYY-MM-DD_

## Legend

| Status | Mark |
|---|---|
| Not started | [ ] |
| In progress | [-] |
| Done | [x] |
| Blocked | [!] |
| Cancelled | [-x] |

## <feature-id> — <Feature name>

| Task ID | Task | Status | Updated | Notes |
|---|---|---|---|---|
| <feature-id>-1.1 | <title from tasks.md> | [ ] |  |  |
```

Task id format: `<feature-id>-<section>.<subsection>`, matching the heading in `tasks.md`. Example: task `2.1` of feature `F01` is `F01-2.1`.

### 3. Update one row

1. Set the status mark.
2. Set Updated to today's date, `YYYY-MM-DD`.
3. For blocked or cancelled, put the reason in Notes.
4. Set the `_Last updated:_` line.

### 4. Add a missing row

If the id is absent, insert a row in task-id order in that feature's table. Copy the title from the `###` heading in `tasks.md`.

## Done when

The named row shows the new status and today's date, and every other row is unchanged.

## Rules

- Do not change another task's status.
- Do not delete a row. Mark a cancelled task `[-x]`.
- Keep the table as valid Markdown.
