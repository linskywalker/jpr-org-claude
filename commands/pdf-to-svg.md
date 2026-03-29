# PDF to SVG Conversion

Convert PDF files to SVG format and save them in the same directory.

## Instructions

When the user provides PDF file paths or says "PDF to SVG", follow these steps:

1. **Create a conversion script** at `convert_pdfs_to_svg.py` with the following features:
   - Use PyMuPDF (fitz) for PDF to SVG conversion
   - Handle multi-page PDFs by combining pages vertically
   - Handle Windows encoding issues (use ASCII characters like [OK] and [FAIL] instead of Unicode symbols)
   - Process all provided PDF files in batch

2. **Script 
template**:
```python
#!/usr/bin/env pytho
# n3
"""Convert PDF files to SVG format"""
import os
import sys
from pathlib import Path

def convert_pdf_to_svg_pymupdf(pdf_path, svg_path):
    """Convert PDF to SVG using PyMuPDF"""
    try:
        import fitz  # PyMuPDF
        pdf_document = fitz.open(pdf_path)

        if len(pdf_document) == 1:
            # Single page
            page = pdf_document[0]
            svg_text = page.get_svg_image()
            with open(svg_path, 'w', encoding='utf-8') as f:
                f.write(svg_text)
        else:
            # Multiple pages - combine vertically
            total_height = 0
            max_width = 0
            for page_num in range(len(pdf_document)):
                page = pdf_document[page_num]
                rect = page.rect
                max_width = max(max_width, rect.width)
                total_height += rect.height

            svg_content = f'<svg xmlns="http://www.w3.org/2000/svg" width="{max_width}" height="{total_height}">\n'
            current_y = 0

            for page_num in range(len(pdf_document)):
                page = pdf_document[page_num]
                page_svg = page.get_svg_image()
                start_idx = page_svg.find('<svg')
                end_idx = page_svg.rfind('</svg>')

                if start_idx != -1 and end_idx != -1:
                    content_start = page_svg.find('>', start_idx) + 1
                    page_content = page_svg[content_start:end_idx]
                    svg_content += f'  <g transform="translate(0, {current_y})">\n'
                    svg_content += page_content
                    svg_content += '  </g>\n'
                    current_y += page.rect.height

            svg_content += '</svg>'
            with open(svg_path, 'w', encoding='utf-8') as f:
                f.write(svg_content)

        pdf_document.close()
        return True
    except Exception as e:
        print(f"PyMuPDF conversion failed: {e}")
        return False

def convert_pdf_to_svg(pdf_path, svg_path):
    """Convert PDF to SVG"""
    pdf_path = str(pdf_path)
    svg_path = str(svg_path)
    print(f"Converting: {os.path.basename(pdf_path)}")

    if convert_pdf_to_svg_pymupdf(pdf_path, svg_path):
        print(f"  [OK] Converted successfully")
        return True

    print(f"  [FAIL] Failed to convert")
    return False

def main():
    # Define PDF files - USER PROVIDES THESE
    base_dir = Path(r"USER_PROVIDED_DIRECTORY")
    pdf_files = [
        # USER_PROVIDED_FILES
    ]

    print("PDF to SVG Conversion")
    print("=" * 50)

    success_count = 0
    fail_count = 0

    for pdf_file in pdf_files:
        pdf_path = base_dir / pdf_file
        if not pdf_path.exists():
            print(f"[FAIL] File not found: {pdf_file}")
            fail_count += 1
            continue

        svg_file = pdf_file.replace('.pdf', '.svg')
        svg_path = base_dir / svg_file

        if convert_pdf_to_svg(pdf_path, svg_path):
            success_count += 1
        else:
            fail_count += 1

    print("=" * 50)
    print(f"Conversion complete: {success_count} successful, {fail_count} failed")
    return 0 if fail_count == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
```

3. **Verify PyMuPDF installation**:
   ```bash
   python -c "import fitz; print('PyMuPDF version:', fitz.version)"
   ```
   If not installed: `pip install PyMuPDF`

4. **Run the conversion script**:
   - Create script with user-provided PDF paths
   - Execute: `python convert_pdfs_to_svg.py`
   - Verify SVG files were created in the same directory

5. **Use TodoWrite tool** to track progress for each PDF file conversion

## Example Usage

User says: "Convert these PDFs to SVG: [list of PDF paths]"

Response:
1. Create todo list for tracking
2. Generate conversion script with provided paths
3. Check PyMuPDF installation
4. Run conversion
5. Verify output and mark todos as complete

## Notes

- SVG files are saved in the same directory as source PDFs
- Multi-page PDFs are combined into single SVG with vertical layout
- Uses PyMuPDF for high-quality vector conversion
- Handles Windows console encoding issues
