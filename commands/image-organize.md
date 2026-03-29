# PDF Image Organizer

Organize extracted images from PDF documents: deduplicate, categorize, and generate metadata.

## Instructions

When the user says "image organize", "organize images", or mentions organizing/categorizing PDF images, follow this workflow:

### 1. Locate Image Directory
Find the target image directory. Common locations:
```
web_search_listed_companies/{code}_{company}/data/pdf/extracted_images/all_images_flat/
```

Ask user for company code or path if not clear.

### 2. Run Deduplication
```bash
cd [image_directory]
python dedupe_images.py
```

This script:
- Calculates MD5 hash for each image
- Identifies duplicate groups
- Moves unique representative to `important/` folder
- Reports statistics (total, unique, duplicates)

### 3. Update Metadata Table
```bash
cd important
python update_md_with_properties.py
```

Generates `images.md` with columns:
- UUID, Image Name, Source PDF
- Doc Type, Page, Size, Format
- Color Space, Tags, Context

### 4. Category Recognition
Check DuckDB for image metadata:
```python
import duckdb
conn = duckdb.connect('../images_database.duckdb', read_only=True)
conn.execute("SELECT DISTINCT doc_type, COUNT(*) FROM extracted_images GROUP BY doc_type").fetchall()
```

Common categories:
- `決算短信` - Earnings summary charts/tables
- `有価証券報告書` - Securities report images
- `IR資料` - Investor relations materials
- `株主総会` - Shareholder meeting materials

### 5. Visual Verification
Open `index.html` in browser to visually confirm organization.

### 6. Manual Categorization (Optional)
Create category subfolders in `organization/`:
```
organization/
├── charts/      # グラフ・チャート
├── tables/      # 表・テーブル
├── photos/      # 写真
├── logos/       # ロゴ
└── diagrams/    # 図解
```

## Quick Commands

### One-liner (全自動)
```bash
cd [image_directory] && python dedupe_images.py && cd important && python update_md_with_properties.py
```

### Check image count
```bash
ls -1 *.png *.jpeg 2>/dev/null | wc -l
```

### View unique images
```bash
ls important/
```

### Query metadata
```bash
python -c "import duckdb; print(duckdb.connect('../images_database.duckdb').execute('SELECT COUNT(*) FROM extracted_images').fetchone())"
```

## Output Structure

```
all_images_flat/
├── *.png, *.jpeg          # Original extracted images
├── dedupe_images.py       # Deduplication script
├── index.html             # Visual gallery
├── CLAUDE.md              # This folder's instructions
├── important/             # Curated unique images
│   ├── *.png, *.jpeg      # Unique images
│   ├── images.md          # Metadata table
│   └── update_md_with_properties.py
└── organization/          # Category folders (optional)
```

## Data Sources

Image metadata stored in:
- `../images_database.duckdb` - Full metadata database
- `../master_index_*.json` - JSON index

Fields available:
- `image_uuid` - Unique identifier
- `source_pdf_name` - Original PDF filename
- `page_number` - Page in PDF
- `image_width`, `image_height` - Dimensions
- `tags` - Content tags (auto-generated)
- `context_text` - Surrounding text from PDF

## Important Notes

1. **UUID Naming**: Images use `{8-char-uuid}_copy.{ext}` format
2. **Duplicates**: Original duplicates remain in place after deduplication
3. **DuckDB**: Read-only access to avoid corruption
4. **Large Folders**: May take time with 100+ images

## Troubleshooting

### Script not found
```bash
# Check parent directories for scripts
ls ../  # cleanup_small_images.py, copy_images_to_flat_folder.py
```

### DuckDB connection error
```bash
# Verify database exists
ls ../images_database.duckdb
```

### No images found
```bash
# Check file extensions (case-sensitive on some systems)
ls *.PNG *.JPEG *.png *.jpeg 2>/dev/null
```

## Integration

This command works with:
- `/kabutan-download` - Downloads source PDFs
- `/pdf-to-svg` - PDF conversion tools
- Manual image review workflows
