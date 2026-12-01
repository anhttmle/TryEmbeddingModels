---
name: commit-code
description: >-
  Create a git commit for the current changes using the repository's recent
  commit style. Use when the user explicitly asks to commit. Follow this
  skill to the end. Do not commit unless the user asked in this conversation.
---

# Commit code

Commit only when the user explicitly asks. If it is unclear, ask. Do not commit because a task finished.

## Stop

- The user did not explicitly ask to commit.
- The status shows no changes to commit.
- A file looks like a secret (`.env`, credentials, keys, tokens). Warn and leave it out. If the user insists on committing it, warn once more and wait for a second confirmation.

## Git safety

- Do not run `git config`.
- Do not run destructive commands (`push --force`, `reset --hard`, and similar) unless the user explicitly asks.
- Do not pass `--no-verify` or `--no-gpg-sign` unless the user explicitly asks.
- Do not push unless the user explicitly asks.
- Do not run interactive git commands (`git add -i`, `git rebase -i`).

### Amend only when all three are true

1. The user asked to amend, or a hook auto-modified files after a successful commit.
2. You created HEAD in this conversation. Check `git log -1 --format='%an %ae'`.
3. The commit is not on the remote. `git status` shows the branch is ahead.

If the commit fails or a hook rejects it, fix the cause and create a new commit. Do not amend a failed commit.

## Steps

### 1. Inspect

Run these in parallel:

```bash
git status
git diff
git diff --cached
git log -5 --oneline
```

If the branch tracks a remote, note ahead/behind. Do not push.

### 2. Choose files and message

- Stage only files that belong to the user's request.
- Match the last five commit subjects. If they have no stable style, use a Conventional Commit prefix: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`.
- Subject states why. Optional body uses complete sentences.

| Prefix | When |
|---|---|
| `feat` | New behavior |
| `fix` | Bug fix |
| `docs` | Specs or repo docs |
| `refactor` | Structure change with the same behavior |
| `test` | Tests only |
| `chore` | Tooling or maintenance |

### 3. Commit

Run in order:

```bash
git add <paths>
git commit -m "$(cat <<'EOF'
<subject>

<optional body>
EOF
)"
git status
```

Pass the message with a heredoc. Do not create an empty commit.

### 4. If a hook fails

Fix the hook failure, then make a new commit. Amend only when the amend rule above is fully met.

## Done when

The reply includes the new commit hash, the subject, and the post-commit `git status`. Do not push.

## Out of scope

- Opening a pull request.
- Pushing.
- Editing application code, except a hook fix required to complete the commit the user asked for.
