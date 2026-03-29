---
name: pdf-extract-text
version: 1.0.0
type: foundational
category: pdf-core
description: Extract text from PDF using pdfminer.six
triggers: [PDF text, テキスト抽出, extract PDF, PDF読み取り]
platform: any
allowed-tools: [Bash, Read, Write]
inputs:
  pdf_path: string
outputs:
  text: string
  success: boolean
dependencies: []
---

# PDF Text Extraction

Extract text content from PDF files using pdfminer.six.

## Requirements

```bash
pip install pdfminer.six
```

## Command

```python
from pdfminer.high_level import extract_text

text = extract_text(pdf_path)
```

## Full Script

```python
import sys
from pdfminer.high_level import extract_text

def extract_pdf_text(pdf_path):
    try:
        text = extract_text(pdf_path)
        return {"success": True, "text": text}
    except Exception as e:
        return {"success": False, "error": str(e)}

if __name__ == "__main__":
    result = extract_pdf_text(sys.argv[1])
    print(result["text"] if result["success"] else result["error"])
```

## Fallback

If text extraction returns empty or garbled text, use OCR skill instead:
`@../pdf-core/ocr-process.md`
