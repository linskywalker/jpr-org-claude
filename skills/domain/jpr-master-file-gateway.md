---
name: jpr-master-file-gateway
description: Enforce master-file.md as the single source of truth for all financial analysis tasks
trigger: Any task involving WACC, ROIC, EVA, GCC9BOX, FactSet, rankings, IR evaluation, stock analysis, or financial data
---

# JPR Master File Gateway Skill

## Core Principle: One Truth, One File

**MANDATORY**: Before performing ANY financial analysis task, you MUST read the JPR Master File first.
This file is the **single source of truth** — the canonical reference for all data file locations, sheet structures, column definitions, and pipeline relationships across JPR's entire financial analysis engine.

## The Master File

```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\edinet-dl-2026-01\md\master-file.md
```

**Update cycle**: Weekly (every Monday after FactSet data refresh)

---

## When This Skill Activates

### ALWAYS read master-file.md FIRST when:

| Trigger | Why |
|---------|-----|
| Any WACC/ROIC/EVA calculation | Need correct file paths, sheet names, column positions |
| GCC9BOX analysis | Need current sheet structure (73 sheets, changes over time) |
| LSS ranking generation | Need ranking_output structure and persona mapping |
| FactSet data reference | Need correct PowerQuery command syntax and sheet layouts |
| IR evaluation / TSE 12 factors | Need data source paths for scoring |
| Stock price chart creation | Need stock price file path and last data date |
| Industry comps lookup | Need WACC Master JPR87 classification reference |
| Report generation (JP/EN) | Need human_roic_wacc_report_master structure |
| Excel file path reference | Master file has ALL canonical paths |
| Data freshness check | Only master-file.md tracks update dates reliably |

### NEVER skip master-file.md when:

- You think you "remember" a file path from a previous session
- You assume a sheet name hasn't changed
- You guess a column position based on general knowledge
- You infer a date based on "today minus N days"

---

## Gateway Protocol

### Step 1: Read Master File

```
Read master-file.md → Identify relevant section → Extract file path + structure
```

### Step 2: Verify Against Live Data

```python
# After getting the path from master-file.md, verify with actual file
import openpyxl
wb = openpyxl.load_workbook(PATH_FROM_MASTER, read_only=True, data_only=True)
# ... verify sheet exists, check actual data
wb.close()
```

### Step 3: Proceed with Analysis

Only after Steps 1-2 should you begin any calculation, chart, or report generation.

---

## Master File Section Map

Quick reference for navigating master-file.md:

| Section | Contents | Key Files |
|---------|----------|-----------|
| **FactSet Direct Import** | Raw data sources | Code Master, Stock Price, Sector, ROIC Current2 |
| **WACC Master** | Capital cost calculations | beta, WACC, JGB yields, JPR87 industry classification |
| **ROIC Past PQ** | Annual historical ROIC | 3,967 companies × 317 columns |
| **ROIC Past QTR PQ** | Quarterly historical ROIC | Same companies, quarterly B/S snapshots |
| **Master EVA Report** | EVA/DCF/Comps valuation | 69 sheets, FactSet XML cache, cosine similarity |
| **GCC9BOX** | GCC management dashboard | 73 sheets, HR/ESG/AI analysis |
| **ROIC_Current_1+2_ranking** | LSS ranking system | 43 sheets, TSE improvement tracking |
| **ranking_output** | Client-facing output | Market segment views (prime/std/growth/kaizen) |
| **human_roic_wacc_report** | Bilingual report engine | 64 sheets, auto-generation JP/EN |

---

## Data Pipeline (Upstream → Downstream)

```
FactSet API
  |
  v
Code/Sector/Price Masters ──> WACC Master (beta → WACC)
                                   |
                                   v
                          ROIC Past PQ / QTR PQ
                                   |
                                   v
                          Master EVA Report (EVA/DCF/Comps)
                                   |
                                   v
                          GCC9BOX (per-company dashboard)
                                   |
                                   v
                     ROIC_Current_1+2_ranking (全社ランキング)
                                   |
                                   v
                          ranking_output (セグメント別)
                                   |
                                   v
                 human_roic_wacc_report_master (レポート生成)
```

**Rule**: When debugging data issues, trace UPSTREAM through this pipeline. The root cause is almost always in an upstream file.

---

## Cross-Agent Consistency

This skill ensures consistency across ALL AI agents (Claude Code, Gemini CLI, Codex, Antigravity) and ALL human analysts:

| Actor | How They Use Master File |
|-------|-------------------------|
| **AI Agent** | Read master-file.md at session start for any financial task |
| **Analyst (human)** | Reference master-file.md to locate correct Excel workbook |
| **Report generator** | Use master-file.md paths to pull live data into templates |
| **New team member** | Read master-file.md header section for system overview |

### Why This Matters

Without a single source of truth:
- Agent A uses an old file path → stale data in report
- Agent B guesses a sheet name → wrong column mapping
- Human analyst opens wrong workbook → inconsistent analysis
- Different sessions produce different numbers → loss of credibility

With master-file.md as gateway:
- **One truth** → all agents and humans see the same data
- **Weekly updated** → always reflects current FactSet refresh
- **Documented structure** → no guessing about columns or sheets
- **Pipeline visibility** → trace any number back to its source

---

## Integration with Other Skills

| Skill | Relationship |
|-------|-------------|
| `verify-data-source` | Complementary — gateway provides paths, verify ensures values are real |
| `roic-wacc-analysis` | Depends — analysis methodology uses files found via gateway |
| `eva-report-template` | Depends — report templates reference master EVA report structure |
| `jpr-industry-comps-lookup` | Depends — comps lookup needs WACC Master JPR87 classification |
| `excel-workflow` | Complementary — Excel reading technique after gateway provides path |

---

## Anti-Patterns

### BAD: "I know the path from memory"
```
# Session starts
User: "Calculate ROIC for company 9252"
Agent: *immediately opens G:\Dropbox\...\some_file.xlsx*  ← WRONG
```

### GOOD: "Let me check the master file first"
```
# Session starts
User: "Calculate ROIC for company 9252"
Agent: *reads master-file.md → finds ROIC section → gets correct path*
Agent: *opens the verified path*  ← CORRECT
```

### BAD: "The data was probably updated yesterday"
```
Agent: "Last data date: 2026-03-06 (assuming Friday update)"  ← WRONG
```

### GOOD: "Let me verify the actual date"
```
Agent: *reads master-file.md → finds Stock Price section → reads actual file*
Agent: "Last data date: 2026-02-27 (verified from FactSet download)"  ← CORRECT
```

---

Created: 2026-03-07
Purpose: Enforce master-file.md as the mandatory first stop for all financial analysis
Trigger: WACC, ROIC, EVA, GCC9BOX, FactSet, ranking, IR, stock, financial, valuation, beta, industry
