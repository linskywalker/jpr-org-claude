# /general-pdf-creation - MD-Based PDF Creation Agent

Autonomous agent for creating professional PDF documents from markdown outlines or reference files.

## Overview

This agent creates A4-formatted PDFs with proper page numbers, without requiring any user confirmation or questions during the process.

## Usage
```
/general-pdf-creation <outline_or_reference_path> <output_directory>
```

### Parameters
- `outline_or_reference_path`: Path to markdown file with document outline OR reference documents
- `output_directory`: Target directory for the generated PDF

## Workflow

### Phase 1: Input Analysis
1. Read the provided outline/reference file
2. Extract:
   - Document type (contract, report, memo, etc.)
   - Required sections and content
   - Context information (parties, dates, terms)
   - Any reference files mentioned

### Phase 2: Content Generation
1. Generate document content in markdown format
2. Apply proper structure based on document type:
   - **Contracts**: Articles, clauses, signature blocks
   - **Reports**: Sections, tables, summaries
   - **Memos**: Header, body, action items

### Phase 3: HTML Conversion
1. Convert markdown to styled HTML
2. Apply A4 page formatting
3. Include professional styling:
   - Proper fonts (Yu Gothic for Japanese)
   - Margins: 20mm top/bottom, 18mm left/right
   - Page breaks at appropriate locations

### Phase 4: PDF Generation
1. Use Chrome headless with `--no-pdf-header-footer` flag
2. Generate clean PDF without URL headers
3. File naming follows `.claude` naming convention:
   ```
   [category]-[subcategory]-[item]_[purpose]_[yyyy-mm-dd]_v01.pdf
   ```

## Naming Convention

Files are named according to the global `.claude` rules:
```
[grandparent-parent-child]_[concept2]_[concept3]_yyyy-mm-dd_v01.ext
```

### Examples:
- `nda-individual-kaji_jpr-tool-sales_2026-01-23_v01.pdf`
- `report-quarterly-finance_analysis_2026-01-23_v01.pdf`
- `memo-internal-meeting_action-items_2026-01-23_v01.pdf`

## Output Files

For each generation, creates:
1. `.md` - Source markdown
2. `.html` - Styled HTML for PDF conversion
3. `.pdf` - Final A4 PDF (primary output)

## Features

### Automatic Handling
- No questions asked during process
- No confirmation required
- Automatic version numbering
- Automatic date stamping

### Document Types Supported
| Type | Template Applied |
|------|------------------|
| NDA/Contract | Legal format with articles, signature blocks |
| Report | Business format with sections, tables |
| Memo | Internal format with header, body |
| Letter | Formal letter format |
| Proposal | Business proposal format |

### Special Clauses (Auto-included based on type)
- **Contracts**: Electronic signature clause, anti-organized crime clause
- **Reports**: Disclaimer, confidentiality notice
- **All**: Page numbers in "X / Y" format

## Example Execution

### Input (outline file):
```markdown
NDA for tool sales
- Counterparty: Individual (Kaji Ryosuke)
- Address: Tokyo, Nerima-ku
- Term: 1 year
- Include: Anti-organized crime, Personal info protection
- Reference: Existing NDA templates in legal folder
```

### Output:
```
G:\...\NDA\加治様\nda-individual-kaji_jpr-tool-sales_2026-01-23_v01.pdf
```

## Integration

This command integrates with:
- `/md-prompt` - For analyzing input files
- Naming convention from `CLAUDE.md`
- PDF generation pipeline (Chrome headless)

## No-Interaction Mode

This agent operates in **fully autonomous mode**:
- Reads input → Generates content → Creates PDF
- Zero questions to user
- Zero permission requests
- Completes end-to-end without interruption

## Error Handling

If critical information is missing:
1. Use reasonable defaults
2. Note assumptions in output
3. Continue to completion
4. Report what was assumed in final summary

---

*Created: 2026-01-23*
*Purpose: Streamlined PDF document generation from outlines*
