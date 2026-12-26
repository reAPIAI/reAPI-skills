---
name: branch-finish-checklist
description: "Verify clean working tree, rebase/merge readiness, test suite parity, and worktree hygiene before integrating a feature branch."
---

# Feature Branch Integration & Cleanup Guide

Verify clean working tree, rebase/merge readiness, test suite parity, and worktree hygiene before integrating a feature branch.

- **Category**: `engineering`
- **Primary Models / Stack**: `Git`
- **Interface**: `Local Git`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Wrapping up work on a feature branch or git worktree.

## Execution Workflow

1. Check `git branch --show-current`, `git status --short`, and `git worktree list` to verify branch and workspace boundaries.
2. Run full targeted tests, typecheck, and `git diff --check` (whitespace/conflict markers).
3. Audit `git log main..HEAD --oneline` to confirm only intended commits are included.
4. Hand off exact merge/push instructions to the user without executing unapproved remote pushes.

## Reference Pattern

```bash
git status --short && git diff --check && git log main..HEAD --oneline
```

## Verification Checklist

- Zero leftover conflict markers or untracked scratch files.
- All branch tests pass after final commit.
