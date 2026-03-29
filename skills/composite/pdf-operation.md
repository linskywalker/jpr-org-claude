---
name: pdf-operation
version: 2.0.0
type: composite
category: document-processing
description: Complete PDF workflow - extract, OCR, rename with dates
triggers: [PDF処理, PDF workflow, PDF text extraction, rename PDF]
platform: windows
allowed-tools: [Bash, Read, Write, Glob]

dependencies:
  - foundational/pdf-core/extract-text
  - foundational/pdf-core/ocr-process
  - foundational/text-transform/date-format
---

# PDF Operation (Composite Skill)

Complete PDF processing workflow combining multiple atomic skills.

## Workflow

```
PDF Input
    │
    ├── Has selectable text? ─→ extract-text (pdfminer)
    │                               │
    └── Scanned/image? ───────→ ocr-process (Tesseract)
                                    │
                               date-format (parse dates)
                                    │
                               batch-rename (date prefix)
                                    │
                               Output: YYYY-MM-DD_original.pdf
```

## Usage

Import this skill to get full PDF processing capability:

```markdown
@.claude/skills/composite/pdf-operation.md
```

## Sub-Skills (Atomic Components)

| Skill | Purpose |
|-------|---------|
| `extract-text` | pdfminer.six text extraction |
| `ocr-process` | Tesseract OCR for scanned PDFs |
| `date-format` | Parse Japanese/Western dates |

## Quick Commands

```bash
# Install dependencies
pip install pdfminer.six pymupdf pytesseract pillow

# Extract text
python -c "from pdfminer.high_level import extract_text; print(extract_text('input.pdf'))"
```
