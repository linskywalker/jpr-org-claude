# IR Web Analyze Command

Analyze IR-related websites, check existing downloads, and download new files following naming conventions.

## Usage

```
/ir-web-analyze <web_url> <local_folder_path> [stock_code] [company_name]
```

## Parameters

| Parameter | Required | Description |
|-----------|----------|-------------|
| `web_url` | Yes | The IR website URL to analyze |
| `local_folder_path` | Yes | Local folder for IR PDF storage |
| `stock_code` | No | Stock code (e.g., 3174) for filename prefix |
| `company_name` | No | Company name slug (e.g., happiness&d) for filename |

## Instructions

### Step 1: Analyze the Web URL

1. **Fetch Web Content**: Use WebFetch to retrieve the page content
2. **Identify IR Resources**: Extract all downloadable resources:
   - PDF files (決算短信, 有価証券報告書, IR資料)
   - Excel files (財務データ)
   - Presentation files (決算説明会資料)
3. **Create Resource List**: Document all available files with:
   - File name
   - File type
   - Estimated date (from filename or page context)
   - Download URL

### Step 2: Check Existing Downloaded Files

1. **Locate Local Folder**:
   - If `local_folder_path` provided, use it
   - Otherwise, auto-detect based on URL pattern:
     - Look for `{company_code}_{company_name}/` folder structure
     - Check `web/`, `pdf_disclosed/`, `Web_search/` subfolders
2. **List Existing Files**: Use Glob to find all files in the target folder
3. **Extract Naming Pattern**: Analyze existing filenames to determine:
   - Date format used (`YYYYMMDD_` or `YYYY-MM-DD_`)
   - Naming structure (`{date}_{description}.{ext}`)
   - Any company-specific prefixes

### Step 3: Compare and Identify New Files

1. **Match Files**: Compare web resources with local files by:
   - Original filename match
   - Date extraction from both sources
   - File size comparison (if available)
2. **Identify New Files**: List files available on web but not downloaded:
   - Mark as `[NEW]` in output
   - Estimate importance (決算短信 > 補足資料)

### Step 4: Download New Files

1. **Apply Naming Convention**:
   - Use existing folder's naming pattern if detected
   - Fall back to root `.claude` rules: `YYYYMMDD_{source_description}_extracted.{ext}`
   - Preserve original Japanese filenames in the description part
2. **Download Files**: Use appropriate method based on file type:
   - PDF: Direct download with WebFetch
   - For files requiring JavaScript: Note for manual download
3. **Verify Downloads**: Confirm file integrity after download

### Step 5: Create Summary MD

Create a summary markdown file with this structure:

```markdown
# IR Web Analysis Report

**分析日**: YYYY-MM-DD
**対象URL**: {web_url}
**ローカルフォルダ**: {local_folder_path}

## 1. Webサイト資料一覧

| No. | ファイル名 | 種類 | 推定日付 | ステータス |
|-----|-----------|------|---------|-----------|
| 1 | {name} | PDF | YYYY-MM-DD | [既存]/[NEW]/[更新] |

## 2. ダウンロード結果

### 新規ダウンロード
- `YYYYMMDD_{name}.pdf` - {description}

### スキップ（既存）
- `YYYYMMDD_{name}.pdf` - 既にダウンロード済み

### 要手動確認
- {name} - {reason}

## 3. 命名規則

**検出パターン**: `{detected_pattern}`
**適用ルール**: {rule_source}

## 4. 次のアクション

- [ ] {action_item}
```

### Step 6: Save Summary

Save the summary file to:
- Primary: `{local_folder_path}/YYYYMMDD_ir_web_analysis.md`
- Secondary: Same folder as downloaded files

## Naming Convention Fallback Hierarchy

1. **Existing folder pattern** (highest priority)
   - Analyze existing files in the target folder
   - Match the detected pattern exactly

2. **Project-level CLAUDE.md rules**
   - Check for `CLAUDE.md` in parent directories
   - Apply project-specific naming rules

3. **Root .claude rules** (fallback)
   - `YYYYMMDD_{source_description}_extracted.{ext}`
   - Japanese descriptions preserved
   - No emojis in filenames

## Quality Standards

### File Naming
- ✓ Timestamp at beginning
- ✓ Descriptive suffix in Japanese
- ✓ Original filename reference preserved
- ✗ No spaces (use underscores)
- ✗ No special characters except `_` and `-`

### Documentation
- ✓ All analysis documented in MD
- ✓ Download status tracked
- ✓ Naming decisions explained
- ✓ Manual action items listed

## Example

### Input
```
/ir-web-analyze https://www.example-corp.co.jp/ir/library/
```

### Output
```
# IR Web Analysis Report

**分析日**: 2026-01-26
**対象URL**: https://www.example-corp.co.jp/ir/library/
**ローカルフォルダ**: G:\...\1234_example_corp\web\

## 1. Webサイト資料一覧

| No. | ファイル名 | 種類 | 推定日付 | ステータス |
|-----|-----------|------|---------|-----------|
| 1 | 2026Q3決算短信.pdf | PDF | 2026-01-15 | [NEW] |
| 2 | 2026Q2決算説明資料.pdf | PDF | 2025-10-30 | [既存] |

## 2. ダウンロード結果

### 新規ダウンロード
- `20260115_2026Q3決算短信.pdf` - 第3四半期決算短信

### スキップ（既存）
- `20251030_2026Q2決算説明資料.pdf` - 既にダウンロード済み
```

## Error Handling

| Error | Action |
|-------|--------|
| URL not accessible | Report error, suggest manual check |
| No naming pattern detected | Use root .claude fallback rules |
| Download blocked | Note for manual download |
| Folder not found | Ask user to specify path |

## Related Commands

- `/extract-web` - Extract and structure web content
- `/create-ir` - Create IR disclosure draft
- `/quality-check` - Validate IR documents
