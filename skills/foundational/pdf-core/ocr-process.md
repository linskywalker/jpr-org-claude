---
name: pdf-ocr-process
version: 1.0.0
type: foundational
category: pdf-core
description: OCR text extraction from scanned PDFs using Tesseract
triggers: [OCR, scanned PDF, 画像PDF, tesseract]
platform: windows
allowed-tools: [Bash, Read, Write]
inputs:
  pdf_path: string
  language: string  # jpn, eng, jpn+eng
outputs:
  text: string
  success: boolean
dependencies: []
---

# PDF OCR Processing

Extract text from scanned/image PDFs using Tesseract OCR.

## Requirements

- Tesseract OCR: `C:\Program Files\Tesseract-OCR\tesseract.exe`
- Language pack: `jpn` (Japanese)

```bash
pip install pymupdf pytesseract pillow
```

## Command

```python
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io

pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

def ocr_pdf(pdf_path, lang='jpn+eng'):
    doc = fitz.open(pdf_path)
    text = []
    for page in doc:
        pix = page.get_pixmap(dpi=300)
        img = Image.open(io.BytesIO(pix.tobytes()))
        text.append(pytesseract.image_to_string(img, lang=lang))
    return '\n'.join(text)
```

## Common Issues

| Issue | Solution |
|-------|----------|
| Garbled output | Increase DPI to 300+ |
| Empty output | Verify Tesseract language pack |
| Slow processing | Reduce DPI or page range |
