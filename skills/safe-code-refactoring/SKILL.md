---
name: safe-code-refactoring
description: "Refactor complex functions and modules incrementally with characterization tests, strict scope boundaries, and zero silent behavioral regressions."
---

# Behavior-Preserving Surgical Refactoring

Refactor complex functions and modules incrementally with characterization tests, strict scope boundaries, and zero silent behavioral regressions.

- **Category**: `engineering`
- **Primary Models / Stack**: `Refactoring`
- **Interface**: `Local Repo`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Cleaning up technical debt or untangling a fragile module before adding new features.

## Execution Workflow

1. Lock current observable behavior with characterization unit tests BEFORE moving a single line.
2. Refactor in small, reversible steps (extract pure helper → simplify branching → remove dead code) running tests after each step.
3. Do not mix behavioral changes and pure structural refactors in the same commit.
4. Touch only the target module — never opportunistically reformat unrelated files.

## Reference Pattern

```text
Refactor Rule: Characterization tests first -> small pure extractions -> identical outputs verified.
```

## Verification Checklist

- All pre-existing and characterization tests pass unchanged.
- Diff stays strictly scoped to the requested module.
