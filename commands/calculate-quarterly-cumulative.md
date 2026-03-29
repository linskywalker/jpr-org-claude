---
skill: calculate-quarterly-cumulative
description: Calculate quarterly standalone and cumulative P/L figures from financial analysis PDFs and populate Excel analyst report
---

# /calculate-quarterly-cumulative - Quarterly & Cumulative Financial Calculator

## Purpose
Automates the extraction of income statement data from PDF financial analysis files, calculates quarterly standalone (単独) figures from cumulative (累積) data, and populates the analyst report Excel workbook.

## Usage
```
/calculate-quarterly-cumulative <excel_file_path>
/calculate-quarterly-cumulative                    # Interactive mode - asks for file path
```

## Parameters
- `excel_file_path` (optional): Full path to the analyst report Excel file (*.xlsm)
- If not provided, command will ask interactively using AskUserQuestion

## Process Flow

### 1. Extract Company Information
- Parse Excel filename to extract company code (e.g., `3174` from `3174_Happiness-d_QA_AnalystReport_*.xlsm`)
- Parse company name

### 2. Locate PDF Source Data
- Construct path to financial analysis PDFs:
  ```
  G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\
  4000_営業資料\LSS\ranking\web_search_listed_companies\
  [company_code]_[company_name]\data\pdf\kessantanshin\financial_analysis\
  ```
- Find PDFs containing 損益計算書 (Income Statement) data

### 3. Extract Financial Data from PDFs
- Use PDF text extraction or OCR to read income statement data
- Extract cumulative P/L figures for 8 periods
- Typical line items:
  - 売上高 (Revenue)
  - 売上原価 (Cost of Sales)
  - 売上総利益 (Gross Profit)
  - 販売費及び一般管理費 (SG&A)
  - 営業利益 (Operating Income)
  - 経常利益 (Ordinary Income)
  - 当期純利益 (Net Income)
  - その他 P/L items

### 4. Calculate Quarterly Standalone Figures
Apply subtraction method to convert cumulative to quarterly:
```python
quarterly[0] = cumulative[0]  # Q1
for i in range(1, 8):
    quarterly[i] = cumulative[i] - cumulative[i-1]
```

### 5. Write to Excel
- Open Excel workbook (preserve VBA macros with `keep_vba=True`)
- Write calculated quarterly data to range `H20:O31`
- Reference range `F2:O31` for source data structure
- Save workbook

## Technical Implementation

### Python Script: `.claude/scripts/calculate_quarterly_cumulative.py`

Required libraries:
- `openpyxl` - Excel manipulation
- `pypdf2` or `pdfplumber` - PDF text extraction
- `pathlib` - Path handling
- `re` - Regular expressions for parsing

### Command Execution
```bash
# Get Excel file path (interactive or from argument)
excel_file="$1"

if [ -z "$excel_file" ]; then
    # Ask user for Excel file path using AskUserQuestion
    echo "Please provide the Excel file path"
    exit 1
fi

# Execute Python script
python "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\scripts\calculate_quarterly_cumulative.py" "$excel_file"
```

## Example

### Input
- Excel: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\1000_company_report_consulting\3174_ハピネス・アンド・ディ\1100_Excel\3174_Happiness-d_QA_AnalystReport_LangChange2_20260127.xlsm`
- PDF source: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\web_search_listed_companies\3174_ハピネス・アンド・デイ\data\pdf\kessantanshin\financial_analysis\`

### Process
1. Extract company code: `3174`
2. Locate PDFs in financial_analysis directory
3. Extract cumulative income statement data (8 periods)
4. Calculate quarterly: `[Q1, Q2-Q1, Q3-Q2, Q4-Q3, Q5-Q4, Q6-Q5, Q7-Q6, Q8-Q7]`
5. Write to Excel `Sheet1!H20:O31`

### Output
```
✓ Found 2 PDFs in financial_analysis directory
✓ Extracted income statement data (12 line items × 8 periods)
✓ Calculated quarterly standalone figures
✓ Wrote data to Excel range H20:O31
✓ Saved: 3174_Happiness-d_QA_AnalystReport_LangChange2_20260127.xlsm
```

## Error Handling

### File Not Found Errors
- Excel file doesn't exist → Prompt for correct path
- PDF directory doesn't exist → Report missing directory path
- No PDFs found → List expected directory location

### Data Extraction Errors
- PDF text unreadable → Suggest OCR or manual input
- Income statement format unrecognized → Report PDF structure
- Missing periods → Report which periods are missing

### Calculation Errors
- Non-numeric values → Report row/column with issue
- Negative quarterly values → Warn (may indicate data issue)

### Excel Writing Errors
- Invalid range → Report cell reference issue
- File locked → Ask user to close Excel
- Macro compatibility → Verify .xlsm format preserved

## Data Validation

Before writing to Excel, validate:
1. **Period count**: Exactly 8 periods extracted
2. **Line item count**: At least 10-15 P/L line items
3. **Numeric values**: All extracted values are numbers
4. **Quarterly logic**: Q1 ≥ 0, subsequent quarters reasonable
5. **Cumulative consistency**: cumulative[i] ≥ cumulative[i-1] for revenue/profit items

## Notes

- Excel files are `.xlsm` format (macro-enabled), must preserve VBA project
- Source PDFs may be in Japanese, requires proper encoding handling
- Financial analysis PDFs follow standard 決算短信 (kessan tanshin) format
- The calculation converts cumulative (累積) to quarterly standalone (単独)
- 8-period calculation typically represents 2 fiscal years (8 quarters)
- Cell range H20:O31 = 12 rows × 8 columns for P/L line items

## Related Commands

- `/pdf-to-narrative` - Extract narrative text from PDFs
- `/general-pdf-creation` - Create PDF reports
- `/tse-ir-evaluation` - Generate IR evaluation HTML

## Future Enhancements

1. **Auto-detect company code** from current directory or context
2. **Support multiple template formats** (QA, Short, Long analyst reports)
3. **Interactive mode** with progress reporting for each step
4. **Data preview** before writing to Excel
5. **Backup** original Excel file before modification
6. **Undo capability** to revert changes
