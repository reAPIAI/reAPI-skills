---
name: git-commit-craft
description: "Inspect staged/unstaged diffs, split unrelated edits into atomic commits, write clear Conventional Commit messages explaining 'why', and guard against accidental secrets."
---

# Atomic Conventional Git Commit Crafter

Inspect staged/unstaged diffs, split unrelated edits into atomic commits, write clear Conventional Commit messages explaining 'why', and guard against accidental secrets.

- **Category**: `engineering`
- **Primary Models / Stack**: `Git`
- **Interface**: `Local Git`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Preparing clean local commits before review or handoff.

## Execution Workflow

1. Run `git status --short` and `git diff --stat` to audit every modified and untracked file.
2. Scan staged diffs for accidental `.env` files, API keys, debug logs, `.DS_Store`, or unrelated formatting churn.
3. Format commit subject as `<type>(<scope>): <imperative summary>` (<= 72 chars) and explain motivation in the body when non-obvious.
4. Never run `git push` or destructive history rewrites unless explicitly instructed by the user.

## Reference Pattern

```text
feat(model-prices): enumerate vendor filter pills with live model counts

Replaces the vendor dropdown and discount-only toggle so users can scan
all active vendors per modality in one click.
```

## Verification Checklist

- Zero secrets, credentials, or stray temp files in staged diff.
- Each commit addresses one logical change.
