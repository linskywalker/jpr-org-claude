---
name: roic-wacc-analysis
description: ROIC-WACC analysis methodology for value creation consulting
---

# ROIC-WACC Analysis Skill

## Overview
This skill provides the methodology for conducting ROIC-WACC (Return on Invested Capital - Weighted Average Cost of Capital) analysis, a core J-PHOENIX consulting service.

## Prerequisites
- Access to company financial data (EDINET, FactSet, or direct disclosure)
- Excel or Python environment with pandas/openpyxl

## Methodology

### Step 1: Calculate ROIC
```
ROIC = NOPAT / Invested Capital
NOPAT = Operating Profit × (1 - Tax Rate)
Invested Capital = Total Assets - Non-Interest Bearing Liabilities
```

### Step 2: Calculate WACC
```
WACC = (E/V × Re) + (D/V × Rd × (1-T))
Where:
  E = Market Value of Equity
  D = Market Value of Debt
  V = E + D
  Re = Cost of Equity (CAPM)
  Rd = Cost of Debt
  T = Tax Rate
```

### Step 3: EVA Spread Analysis
```
EVA Spread = ROIC - WACC
Value Creation: EVA Spread > 0
Value Destruction: EVA Spread < 0
```

## Output Deliverables
1. ROIC trend analysis (5-year historical)
2. WACC components breakdown
3. EVA spread visualization
4. Peer comparison

## Reference Templates
- `master_eva_report.xlsm` - Main calculation workbook
- `2500_ROIC_WACC_事例/` - Case study examples

## Related Skills
- `eva-report-template.md` - Report generation
- `analyst-report.md` - Short report format
