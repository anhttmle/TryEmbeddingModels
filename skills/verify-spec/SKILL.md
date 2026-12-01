---
name: verify-spec
description: >-
  Review one feature's spec for contradictions across requirements, design,
  tasks, and the decision log, including inconsistent terms. Use when the
  user asks to verify a spec, check spec consistency, find spec mismatches,
  or check terminology before implementation. Follow this skill to the end.
  Do not edit the spec unless the user asks.
---

# Verify a feature spec

Audit only. Do not edit spec files unless the user explicitly asks.

Follow the steps in order. If a stop condition matches, stop and ask.

## Locate

1. Spec root: the directory whose child folders contain `requirements.md`. If none exists, stop.
2. Feature folder: the child folder the user named. If they did not name one, ask.

## Stop

- The user did not name a feature and more than one feature folder exists. Ask which one.
- A spec file is missing. Report that file as missing and audit the files that exist. Do not invent the missing content.

## Steps

### 1. Read

Read whichever of these exist in the feature folder:

| File | Extract |
|---|---|
| `requirements.md` | Acceptance criteria, actors, entities, constraints |
| `design.md` | Operations, data model, flow |
| `tasks.md` | Tasks and the criteria they cite |
| `decision_log.md` | Choices already recorded |

A difference that a decision log entry explains is intentional. Mark it documented. Do not fail the spec for it.

### 2. Terms

List domain nouns that appear more than once (entities, actors, statuses, fields). Compare the name used in requirements, design, and tasks. Flag the same concept under different names.

### 3. Acceptance criteria and tasks

For each acceptance criterion, check that a task covers it and cites that id. For each task, check that every criterion it cites exists.

### 4. Design and tasks

For each operation and data model in the design, check that a task implements it and that names match. For each task that implements an operation, check method or name, input, and output against the design.

### 5. Constraints

For each constraint or business rule in the requirements, check that the design respects it and that a task carries it.

### 6. Report

```
## Verify spec — <feature-id>: <name>

### A. Inconsistent terms
| Concept | Requirements | Design | Tasks | Proposed single name |

### B. Acceptance criteria with no task
| AC id | Text | Status |

### C. Tasks citing a missing criterion
| Task id | Cited id | Problem |

### D. Design / tasks mismatch
| Operation or model | Design | Tasks | Problem |

### E. Dropped constraints
| Constraint | Source | Missing from |

### Summary
- Term issues: N
- Criteria with no task: N
- Design/task mismatches: N
- Dropped constraints: N
- Result: PASS | WARN | FAIL
```

- **PASS** — no issues.
- **WARN** — naming or label issues only. Behavior still agrees.
- **FAIL** — a behavior contradicts another file, or an acceptance criterion has no task. Documented decision-log differences do not count as failures.

### 7. Propose fixes

For each issue, name the file, the section, and the replacement text. Ask before editing.

## Done when

The report includes sections A–E and a PASS, WARN, or FAIL result. Spec files are unchanged unless the user asked to apply a fix.
