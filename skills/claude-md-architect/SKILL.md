---
name: claude-md-architect
description: "Audit and tighten project CLAUDE.md / AGENTS.md files so coding agents load exact build/test commands, invariants, and boundaries without context bloat."
---

# CLAUDE.md & AGENTS.md Repo Guide Author

Audit and tighten project CLAUDE.md / AGENTS.md files so coding agents load exact build/test commands, invariants, and boundaries without context bloat.

- **Category**: `llm`
- **Primary Models / Stack**: `Claude Code`, `Codex`, `Cursor`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Onboarding a repository for AI coding agents or pruning a bloated 800-line instruction file that wastes tokens and contradicts current code.

## Execution Workflow

1. Inspect actual `package.json`, `Makefile`, CI workflows, and folder layout — never document commands without verifying they exist.
2. Keep root instructions under ~150 lines: exact dev/build/test/lint commands, non-obvious architectural invariants, security/data boundaries, and pointers to deep docs.
3. Delete generic advice ('write clean code') and stale notes that contradict current code.
4. Move subsystem-specific rules into subdirectory `AGENTS.md` files so agents only load them when touching that area.

## Reference Pattern

```markdown
## Verified Commands
- Typecheck: `pnpm exec tsc --noEmit`
- Unit tests: `pnpm exec vitest run`
- Lint: `pnpm exec biome check src/`
```

## Verification Checklist

- Every documented command actually runs in this repo.
- Zero secrets, tokens, or stale file paths remain.
- Contradictions between old docs and current implementation are resolved.
