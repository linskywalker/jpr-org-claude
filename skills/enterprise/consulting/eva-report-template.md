---
name: eva-report-template
description: EVA Report generation template and workflow for client deliverables
---

# EVA Report Template Skill

## Overview
Generate standardized EVA (Economic Value Added) reports for client consulting engagements.

## Report Structure

### 1. Executive Summary
- Key findings (1 page)
- EVA trend summary
- Strategic recommendations

### 2. Financial Analysis
- ROIC decomposition (DuPont analysis)
- WACC components
- EVA spread historical trend

### 3. Value Driver Analysis
- Revenue drivers
- Margin drivers
- Capital efficiency drivers

### 4. Peer Comparison
- Industry ROIC-WACC benchmarks
- Competitive positioning

### 5. Recommendations
- Value creation initiatives
- Priority action items

## Template Files
| File | Purpose |
|------|---------|
| `master_eva_report.xlsm` | Main calculation engine |
| `PBR_Max_ManagementSystem_JPR_*.pptx` | Presentation template |
| `9000_EVAReportClients/` | Client-specific customizations |

## Generation Workflow

```python
# Using document_processor.py
from document_processor import generate_eva_report

report = generate_eva_report(
    company_code="XXXX",
    fiscal_years=[2021, 2022, 2023, 2024, 2025],
    template="standard",
    output_format="xlsx"
)
```

## Quality Checklist
- [ ] All formulas verified
- [ ] Data sources cited
- [ ] Charts labeled correctly
- [ ] Client branding applied
- [ ] Japanese/English consistency

## Related Skills
- `roic-wacc-analysis.md` - Calculation methodology
- `analyst-report.md` - Short-form reporting
