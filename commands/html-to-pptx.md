# /html-to-pptx - HTML to SVG to PPTX Converter

Convert multiple HTML files to SVG format and combine them into a single PPTX presentation.

## Usage
```
/html-to-pptx                      # Interactive mode - asks for paths
/html-to-pptx <html_file1> <html_file2> ...  # Direct mode with file paths
```

## Quick Input Format

User can provide all variables in one message:
```
1.[HTML_FILES], 2.[OUTPUT_DIR], 3.[OUTPUT_NAME]
```

**Example:**
```
1. G:\...\page1.html, G:\...\page2.html
2. same as input (default)
3. presentation_2026-01-21.pptx
```

## Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `$HTML_FILES` | Comma-separated list of HTML file paths | Required |
| `$OUTPUT_DIR` | Output directory for SVG/PNG/PPTX | Same as first HTML file |
| `$OUTPUT_NAME` | Name for output PPTX file | Auto-generated from first HTML |

## Complete Workflow

### Step 1: Initialize Todo List
```
TodoWrite:
1. Validate HTML files exist
2. Check/install required Python packages (playwright, python-pptx, Pillow)
3. Convert HTML files to PNG using Playwright
4. Create SVG wrappers for each PNG
5. Combine all into single PPTX file
6. Clean up or keep intermediate files (user choice)
```

### Step 2: Ask User for Variables (if not provided)

Use AskUserQuestion to collect:
1. **HTML file paths** - Full paths to HTML files (comma-separated)
2. **Output directory** - Where to save results (default: same as input)
3. **Keep intermediate files?** - Keep PNG/SVG files? (Yes/No)

### Step 3: Validate and Install Dependencies

```python
# Check required packages
required = ['playwright', 'python-pptx', 'Pillow']
for pkg in required:
    try:
        __import__(pkg.replace('-', '_'))
    except ImportError:
        # Install missing package
        subprocess.run([sys.executable, '-m', 'pip', 'install', pkg])

# Ensure Playwright browsers are installed
subprocess.run(['playwright', 'install', 'chromium'])
```

### Step 4: Create Conversion Script

Generate and run the following Python script:

```python
#!/usr/bin/env python3
"""
HTML to SVG to PPTX Converter
Converts HTML files to SVG then embeds them in a single PPTX file.
"""

import asyncio
import base64
import os
import sys
from pathlib import Path

from PIL import Image
from playwright.async_api import async_playwright
from pptx import Presentation
from pptx.util import Inches


async def html_to_png(html_path: str, output_path: str, width: int = 1123, height: int = 794) -> str:
    """Convert HTML file to PNG using Playwright (A4 landscape at 96 DPI)."""
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={"width": width, "height": height})

        file_url = f"file:///{html_path.replace(os.sep, '/')}"
        await page.goto(file_url)
        await page.wait_for_load_state("networkidle")
        await asyncio.sleep(0.5)  # Font rendering time

        await page.screenshot(path=output_path, full_page=False)
        await browser.close()

    return output_path


def png_to_svg(png_path: str, svg_path: str) -> str:
    """Embed PNG as base64 in SVG wrapper."""
    with Image.open(png_path) as img:
        width, height = img.size

    with open(png_path, "rb") as f:
        png_data = base64.b64encode(f.read()).decode("utf-8")

    svg_content = f'''<?xml version="1.0" encoding="UTF-8"?>
<svg xmlns="http://www.w3.org/2000/svg" xmlns:xlink="http://www.w3.org/1999/xlink"
     width="{width}" height="{height}" viewBox="0 0 {width} {height}">
    <image width="{width}" height="{height}"
           xlink:href="data:image/png;base64,{png_data}"/>
</svg>'''

    with open(svg_path, "w", encoding="utf-8") as f:
        f.write(svg_content)

    return svg_path


def create_pptx_with_images(image_paths: list, output_path: str):
    """Create PPTX with images on each slide (16:9 widescreen)."""
    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    blank_layout = prs.slide_layouts[6]

    for img_path in image_paths:
        slide = prs.slides.add_slide(blank_layout)
        png_path = img_path.replace(".svg", ".png")

        if os.path.exists(png_path):
            # Calculate centered position
            img_aspect = 1123 / 794
            slide_width, slide_height = 13.333, 7.5

            if img_aspect > slide_width / slide_height:
                img_width = slide_width
                img_height = slide_width / img_aspect
            else:
                img_height = slide_height
                img_width = slide_height * img_aspect

            left = (slide_width - img_width) / 2
            top = (slide_height - img_height) / 2

            slide.shapes.add_picture(
                png_path,
                Inches(left), Inches(top),
                Inches(img_width), Inches(img_height)
            )

    prs.save(output_path)
    return output_path


async def main(html_files: list, output_dir: str, output_name: str):
    output_path = Path(output_dir)
    png_files = []
    svg_files = []

    print("Converting HTML to PNG...")
    for i, html_file in enumerate(html_files, 1):
        png_path = str(output_path / f"page{i}.png")
        svg_path = str(output_path / f"page{i}.svg")

        print(f"  Processing page {i}: {Path(html_file).name}")
        await html_to_png(html_file, png_path)
        png_files.append(png_path)

        print(f"  Creating SVG wrapper for page {i}")
        png_to_svg(png_path, svg_path)
        svg_files.append(svg_path)

    pptx_path = str(output_path / output_name)
    print(f"\nCreating PPTX: {output_name}")
    create_pptx_with_images(svg_files, pptx_path)

    print(f"\nPPTX created successfully: {pptx_path}")
    print(f"SVG files: {', '.join([Path(f).name for f in svg_files])}")

    return pptx_path


if __name__ == "__main__":
    # Variables will be replaced by Claude
    HTML_FILES = $HTML_FILES  # List of HTML file paths
    OUTPUT_DIR = "$OUTPUT_DIR"
    OUTPUT_NAME = "$OUTPUT_NAME"

    asyncio.run(main(HTML_FILES, OUTPUT_DIR, OUTPUT_NAME))
```

### Step 5: Execute Conversion

1. Save the script to a temporary location
2. Run with Python
3. Report results to user

### Step 6: Report Results

Output to user:
```
Conversion Complete:
- Input: [number] HTML files
- Output:
  - PNG files: page1.png, page2.png, ...
  - SVG files: page1.svg, page2.svg, ...
  - PPTX: [output_name].pptx

Files saved to: [output_dir]
```

## Output Specifications

### PNG Dimensions
- Width: 1123px (A4 landscape at 96 DPI)
- Height: 794px

### PPTX Specifications
- Slide size: 16:9 widescreen (13.333" x 7.5")
- Images: Centered on each slide
- Layout: Blank slide template

### SVG Format
- Base64-embedded PNG for best quality
- Full dimensions preserved
- UTF-8 encoding

## Required Python Packages

| Package | Purpose |
|---------|---------|
| `playwright` | HTML rendering with headless Chrome |
| `python-pptx` | PPTX file creation |
| `Pillow` | Image dimension reading |

Install with:
```bash
pip install playwright python-pptx Pillow
playwright install chromium
```

## Examples

### Example 1: Two HTML files
```
/html-to-pptx
> HTML files: G:\docs\page1.html, G:\docs\page2.html
> Output name: presentation.pptx
```

### Example 2: Financial report pages
```
/html-to-pptx G:\...\roic-page1.html G:\...\roic-page2.html
```
Creates: `roic-page1_presentation.pptx` with 2 slides

## Notes

- HTML files should be self-contained (inline CSS, no external resources)
- Japanese fonts (Meiryo, Hiragino) render correctly with Playwright
- A4 landscape layout is optimized for financial reports
- PPTX uses PNG images (not SVG) for maximum compatibility
