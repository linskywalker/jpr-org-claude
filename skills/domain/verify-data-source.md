# Verify Data Source Skill

## CRITICAL RULE: Never Guess Data — Always Verify

**MANDATORY**: Before stating ANY factual claim about data (dates, values, counts, file contents), you MUST verify it against the actual source file. NEVER guess, assume, or infer dates/values.

## The Master File

The single source of truth for all JPR data file locations:

```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\edinet-dl-2026-01\md\master-file.md
```

### What It Contains

- Full paths to ALL JPR Excel data files (FactSet, WACC, GCC9BOX, etc.)
- Sheet descriptions, column counts, row counts
- Relationships between files
- Data pipeline architecture

### When to Read It

**ALWAYS** read master-file.md when:
1. You need to reference any JPR data file path
2. You need to know what data is available
3. You are generating charts, reports, or analysis
4. You are asked about data freshness or last update dates
5. You are writing annotations, footnotes, or source citations

## Verification Protocol

### For Dates (Last Data Date, IPO Date, etc.)

```python
# WRONG: Guessing based on today's date
last_date = "2026-03-06"  # NEVER DO THIS

# CORRECT: Read from actual data file
import openpyxl
wb = openpyxl.load_workbook(DATA_FILE, read_only=True, data_only=True)
ws = wb['sheet_name']
# ... read actual last date from data
wb.close()
```

### For Counts (Number of Companies, Comps, etc.)

```python
# WRONG: Quoting from memory
comp_count = 77  # might be outdated

# CORRECT: Count from actual data
actual_count = len([c for c in companies if c.has_data])
```

### For File Paths

```python
# WRONG: Typing from memory
path = r"G:\Dropbox\JPR_共有作業\...\some_file.xlsx"

# CORRECT: Read from master-file.md first, then use the path found there
```

## Key Data Files (Quick Reference)

Read master-file.md for full details. Summary:

| Data Type | File (in master-file.md section) |
|-----------|----------------------------------|
| Stock prices | Stock Price section |
| WACC/EVA | WACC Master section |
| Company codes | Code Master section |
| Sector/Industry | Sector section |
| ROIC financials | ROIC Current2 section |
| Japanese bonds | jgb sheet in WACC Master |

## Anti-Pattern: The "Guess and Annotate" Mistake

### What Happened (2026-03-07 Incident)

1. User asked to add last data date to SVG footnote
2. AI guessed "2026-03-06" based on today being 2026-03-07 (Saturday)
3. User challenged: "verify it from the actual data"
4. Actual last date was **2026-02-27** (nearly a week earlier)
5. The guess was wrong by 7 days

### Lesson

- FactSet data files are NOT updated daily — they update when someone runs the Excel macro
- The "last Friday" heuristic is unreliable
- The ONLY reliable method is reading the actual last column from the data file

## Integration with Hooks

This skill works with the `PreToolUse` hook for `Edit` operations on SVG/HTML files. The hook reminds:
> "If adding dates/values to annotations, have you verified them from the actual data source?"

## Related Skills

- `domain/jpr-industry-comps-lookup.md` - Uses WACC Master (path from master-file.md)
- `domain/jpr87-comps-77-stockprice.md` - Pre-verified comps list
- `domain/excel-workflow.md` - Reading Excel files

---
Created: 2026-03-07
Purpose: Enforce data verification before making factual claims about dates, values, and counts
Trigger: Any task involving data annotation, chart creation, or report generation
