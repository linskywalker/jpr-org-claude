# /pdf-to-narrative - PDF to Narrative Markdown Converter

Convert PDF documents into structured markdown files with RAW TEXT extraction and narrative summaries.

## Usage
```
/pdf-to-narrative
```

## Quick Input Format

User can provide all variables in a single line:
```
1.[PDF_PATH], 2.[STOCK_CODE], 3.4.[refer to EDINET CSV], 5.[OUTPUT_DIR and COPY_DEST]
```

**Example:**
```
1.G:\...\会社案内.pdf, 2.5216, 3.4. Please refer EDINET CSV, 5.same and copy it to G:\...\修正事項\
```

## Variables

| Variable | Description | Source |
|----------|-------------|--------|
| `$PDF_PATH` | Full path to the PDF file | User input |
| `$STOCK_CODE` | Company stock code (e.g., 5216) | User input |
| `$ENTITY_NAME` | Lowercase hyphenated name (e.g., `kuramoto-seisakusho`) | Derived or EDINET CSV |
| `$FORMAL_NAME` | `株式会社XX（コード番号XXXX 東証スタンダード）` | EDINET CSV |
| `$OUTPUT_DIR` | Directory to save files (default: same as PDF) | User input |
| `$COPY_DEST` | Optional destination to copy final MD | User input |
| `$NARRATIVE_REF_DIR` | Reference MDs directory | Auto: `web-ir` folder for stock code |

## Complete Workflow

### Step 1: Initialize Todo List
```
TodoWrite:
1. Read EDINET CSV to get formal company name
2. Read reference MDs from web-ir folder for narrative style
3. Extract text using pdfminer.six
4. Extract text using OCR (Tesseract + PyMuPDF)
5. Create narrative markdown with 300-400 char summaries
6. Copy output to destination folder (if specified)
```

### Step 2: Get Company Info from EDINET CSV (if stock code provided)
```python
import csv
edinet_path = r'G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\edinet-dl-2026-01\data\all_csv\Edinetcode_20260119\EdinetcodeDlInfo.csv'
# Search for stock code in column index 4 (証券コード)
# Get company name from column index 6 (提出者名)
```

If CSV has encoding issues, derive from folder path or use known mappings.

### Step 3: Read Narrative Reference MDs
Default reference directory (based on stock code):
```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\web_search_listed_companies\{CODE}_{COMPANY_NAME}_web_search\data\pdf\web-ir\
```

- Glob `**/*.md` to find all reference MDs
- Read 2-3 recent MDs (sorted by date in filename)
- Extract patterns for formal IR disclosure language style

### Step 4: Extract Text with pdfminer.six

```python
from pdfminer.high_level import extract_text
from pdfminer.layout import LAParams
import os

pdf_path = r'$PDF_PATH'
output_dir = r'$OUTPUT_DIR'
output_path = os.path.join(output_dir, '$ENTITY_NAME_pdfminer_extracted.txt')

laparams = LAParams()
text = extract_text(pdf_path, laparams=laparams)

with open(output_path, 'w', encoding='utf-8') as f:
    f.write('=== pdfminer.six Text Extraction ===\n\n')
    f.write(text)

print(f'Saved to: {output_path}')
print(f'Total characters: {len(text)}')
```

Save to: `$OUTPUT_DIR/$ENTITY_NAME_pdfminer_extracted.txt`

### Step 5: Extract Text with OCR (Tesseract + PyMuPDF)

```python
import fitz  # PyMuPDF
import pytesseract
from PIL import Image
import io
import os

# Set Tesseract path for Windows
pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'

pdf_path = r'$PDF_PATH'
output_dir = r'$OUTPUT_DIR'
output_path = os.path.join(output_dir, '$ENTITY_NAME_ocr_extracted.txt')

doc = fitz.open(pdf_path)
all_text = []

for page_num in range(len(doc)):
    page = doc[page_num]
    # Render page to image at 2.5x zoom for better OCR
    mat = fitz.Matrix(2.5, 2.5)
    pix = page.get_pixmap(matrix=mat)

    # Convert to PIL Image
    img_data = pix.tobytes('png')
    img = Image.open(io.BytesIO(img_data))

    # OCR with Japanese + English
    text = pytesseract.image_to_string(img, lang='jpn+eng')

    all_text.append(f'=== Page {page_num + 1} ===\n{text}')
    print(f'Processed page {page_num + 1}/{len(doc)}')

doc.close()

full_text = '\n\n'.join(all_text)
with open(output_path, 'w', encoding='utf-8') as f:
    f.write('=== Tesseract OCR Text Extraction ===\n\n')
    f.write(full_text)

print(f'Saved to: {output_path}')
```

Save to: `$OUTPUT_DIR/$ENTITY_NAME_ocr_extracted.txt`

### Step 6: Create Narrative Markdown

Generate markdown file with this structure:

```markdown
# $FORMAL_NAME [Document Title]

---

# RAW TEXT

## Source 1: pdfminer.six Extraction
[Full extracted text from pdfminer]

---

## Source 2: OCR Extraction (Tesseract)
[Page-by-page OCR text with === Page N === headers]

---

# NARRATIVE SUMMARY

## $FORMAL_NAME [Summary Title]

### 1. [20文字以内の見出し]
[300～400文字の説明文 - extracted content only, IR disclosure narrative style]

### 2. [20文字以内の見出し]
[300～400文字の説明文]

... (10-15 sets based on document complexity)

---

*出典：[Source document info with date]*
```

### Step 7: Save and Copy Output

**Primary Output:**
```
$OUTPUT_DIR/$ENTITY_NAME-profile_narrative_yyyy-mm-dd_v01.md
```

**Copy to Destination (if specified):**
```python
import shutil
import os

src = r'$OUTPUT_DIR\$ENTITY_NAME-profile_narrative_yyyy-mm-dd_v01.md'
dest_dir = r'$COPY_DEST'

os.makedirs(dest_dir, exist_ok=True)
dest = os.path.join(dest_dir, '$ENTITY_NAME-profile_narrative_yyyy-mm-dd_v01.md')
shutil.copy2(src, dest)
print(f'Copied to: {dest}')
```

## Rules

### Narrative Reference Rules
- **MUST read reference MDs** from web-ir folder before creating narrative
- Match the formal IR disclosure language style (である調)
- Use similar sentence patterns and terminology
- Preserve exact legal/financial terms from reference documents

### Text Extraction Rules
- Use ONLY text extracted from the PDF
- Never add external information
- Additional words allowed only for narrative flow conversion
- Preserve formal names exactly as written

### Summary Format Rules
- Use 「20文字以内見出し＋**300～400文字**説明」format
- **10-15 summary sets** based on document complexity
- Each summary must be based on extracted text
- Apply narrative style learned from reference MDs
- Include relevant numbers, dates, and specifications from source

### Naming Convention
Follow Universal Naming Convention:
```
[entity-name]-profile_narrative_yyyy-mm-dd_v01.md
```

## Example Execution

**User Input:**
```
1.G:\...\会社案内251025 (2).pdf, 2.5216, 3.4. Please refer EDINET CSV, 5.same and copy to G:\...\修正事項\
```

**Derived Variables:**
- Entity: `kuramoto-seisakusho`
- Formal: `株式会社倉元製作所（コード番号5216 東証スタンダード）`
- Ref Dir: `.../5216_倉元製作所_web_search/data/pdf/web-ir/`

**Output Files:**
1. `kuramoto-seisakusho_pdfminer_extracted.txt`
2. `kuramoto-seisakusho_ocr_extracted.txt`
3. `kuramoto-seisakusho-profile_narrative_2026-01-19_v01.md` (original + copy)

## Typical Narrative Sections for 会社案内

| # | Section Title | Content Focus |
|---|--------------|---------------|
| 1 | 会社概要と基本情報 | 社名、証券コード、代表者、所在地、資本金、従業員数 |
| 2 | 技術開発の歴史と沿革 | 創業から現在までの技術発展の歴史 |
| 3 | 経営理念と企業ビジョン | 企業理念、ミッション、ビジョン |
| 4 | 事業拠点と生産体制 | 工場所在地、敷地面積、生産能力 |
| 5 | 事業領域の概要 | 展開している事業分野の一覧 |
| 6-10 | 各事業の詳細 | 製品仕様、技術的特徴、市場性 |
| 11-15 | 追加事業・技術的強み | その他事業、コア技術、差別化要因 |

## Dependencies

| Tool | Purpose | Install |
|------|---------|---------|
| pdfminer.six | Text extraction from PDF | `pip install pdfminer.six` |
| PyMuPDF (fitz) | PDF rendering for OCR | `pip install pymupdf` |
| pytesseract | OCR processing | `pip install pytesseract` |
| Tesseract OCR | OCR engine (jpn+eng) | Windows: `C:\Program Files\Tesseract-OCR\` |
| PIL/Pillow | Image processing | `pip install pillow` |

## Default Paths

**EDINET CSV:**
```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\edinet-dl-2026-01\data\all_csv\Edinetcode_20260119\EdinetcodeDlInfo.csv
```

**Narrative Reference (by stock code):**
```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\web_search_listed_companies\{CODE}_{COMPANY_NAME}_web_search\data\pdf\web-ir\
```

**Reference MDs contain:**
- 決算短信 (Earnings reports)
- 株主総会招集通知 (Shareholder meeting notices)
- 業務提携のお知らせ (Business alliance announcements)
- 適時開示資料 (Timely disclosure documents)
- 年次報告書 (Annual reports)
