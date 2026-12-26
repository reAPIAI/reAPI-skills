---
name: spreadsheet-and-chart-builder
description: "Build formula-driven `.xlsx` cost models and publication-grade matplotlib/SVG comparison charts (e.g., live API pricing benchmarks from /model-prices.md)."
---

# Data Analysis, Excel & Publication Chart Builder

Build formula-driven `.xlsx` cost models and publication-grade matplotlib/SVG comparison charts (e.g., live API pricing benchmarks from /model-prices.md).

- **Category**: `engineering`
- **Primary Models / Stack**: `Python`, `openpyxl`, `matplotlib`
- **Interface**: `Local Python`

Live AI gateway pricing across 134+ models: `https://reapi.ai/model-prices.md`

## When to Use

Turning pricing tables, benchmark logs, or billing CSVs into executive-ready spreadsheets and visual charts.

## Execution Workflow

1. Use real Excel formulas (`=B2*C2`, `=SUM(...)`) in `.xlsx` deliverables rather than hardcoded calculated numbers.
2. Format currencies (`$#,##0.00`), percentages (`0.0%`), frozen header rows, and readable column widths.
3. For charts (matplotlib / SVG), remove chartjunk (top/right spines, heavy gridlines), sort bars meaningfully, and annotate exact numeric values directly on bars.
4. Inspect generated PNG/SVG visually to verify zero overlapping tick labels.

## Reference Pattern

```python
# Clean editorial bar chart defaults
ax.spines[['top', 'right']].set_visible(False)
ax.grid(axis='x', linestyle='--', alpha=0.25)
```

## Verification Checklist

- Zero `#REF!`, `#DIV/0!`, or `#VALUE!` formula errors.
- Every plotted number traces back to a verified data source and timestamp.
