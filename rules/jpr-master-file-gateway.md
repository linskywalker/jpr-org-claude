# JPR Master File Gateway Rule (Always Active)

## MANDATORY: Read master-file.md Before ANY Financial Analysis

**This rule applies to ALL AI agents and ALL sessions under G:\**

Before performing ANY task involving financial data (WACC, ROIC, EVA, GCC9BOX, FactSet, rankings, IR evaluation, stock analysis, valuation, beta, industry classification), you MUST:

1. **Read the master file first**:
   ```
   G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\edinet-dl-2026-01\md\master-file.md
   ```

2. **Find the correct section** for your task (FactSet, WACC, ROIC, EVA, GCC9BOX, ranking, report)

3. **Use the documented file path and structure** — never guess paths, sheet names, or column positions

4. **Verify live data** — never assume dates, counts, or values. Read them from the actual Excel file.

## Why This Is Non-Negotiable

- master-file.md is **weekly updated** (every Monday after FactSet refresh)
- It is the **single source of truth** for all JPR data file locations and structures
- All agents (Claude, Gemini, Codex) and all humans must reference the same data
- Guessing paths or dates has caused errors (e.g., 2026-03-07 incident: guessed date was 7 days wrong)

## Quick Reference

| Data Need | Master File Section |
|-----------|-------------------|
| Stock prices | Stock Price |
| WACC / beta | WACC Master |
| Company codes | Code Master |
| Sector / industry | Sector |
| ROIC financials | ROIC Current2, ROIC Past PQ |
| EVA / DCF valuation | Master EVA Report |
| GCC dashboard | GCC9BOX |
| LSS rankings | ROIC_Current_1+2_ranking |
| Client output | ranking_output |
| Report generation | human_roic_wacc_report_master |

## Data Pipeline (trace upstream for debugging)

```
FactSet → Code/Sector/Price → WACC Master → ROIC Past → Master EVA → GCC9BOX → ranking → report
```

## Full Skill Details

See: `skills/domain/jpr-master-file-gateway.md` for complete protocol, anti-patterns, and examples.

---
Created: 2026-03-07
Purpose: Enforce master-file.md as mandatory gateway — always loaded as a rule, not on-demand
