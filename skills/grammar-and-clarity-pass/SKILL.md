---
name: grammar-and-clarity-pass
description: "Fix grammar, tense drift, inconsistent terminology, broken Markdown syntax, and mixed-language leaks across EN/ZH/JA/KO UI strings and documentation."
---

# Precision Grammar, Tone & Localization QA

Fix grammar, tense drift, inconsistent terminology, broken Markdown syntax, and mixed-language leaks across EN/ZH/JA/KO UI strings and documentation.

- **Category**: `content`
- **Primary Models / Stack**: `i18n QA`
- **Interface**: `Local Edit`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Reviewing UI translation files (`messages/*.json`), release announcements, or multilingual docs.

## Execution Workflow

1. Verify every `{placeholder}` ICU variable matches the source English string 1:1 (missing or renamed variables crash `next-intl`).
2. Check for untranslated English fragments leaked inside localized UI strings (while intentionally preserving brand names, wire IDs, and CLI flags).
3. Fix awkward word-for-word translations into natural developer idioms for each locale.
4. Validate JSON syntax and Markdown link/fence balance after edits.

## Reference Pattern

```bash
# Verify JSON validity across all locale files
python3 -c 'import glob,json; [json.load(open(f)) for f in glob.glob("messages/*.json")]; print("OK")'
```

## Verification Checklist

- All ICU variables `{var}` preserved intact.
- Zero broken Markdown fences or malformed JSON.
