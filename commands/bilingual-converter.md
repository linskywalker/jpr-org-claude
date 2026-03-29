# /bilingual-converter - Sentence-by-Sentence Bilingual MD Converter

Convert a monolingual markdown file into a bilingual (English + Japanese) document, inserting the translated sentence after each original sentence.

## Usage
```
/bilingual-converter                          # Interactive mode - asks for file path
/bilingual-converter <full_path_to_md_file>   # Convert specified file
```

## Instructions

When user provides: `$ARGUMENTS`

### Step 0: Get file path (if not provided)
If `$ARGUMENTS` is empty, use AskUserQuestion to ask:
- "What is the full path of the markdown file to convert to bilingual?"

### Step 1: Read the source file
1. Read the file at the provided full path
2. Detect the primary language:
   - If the majority of content is **Japanese** → translate each sentence to **English**
   - If the majority of content is **English** → translate each sentence to **Japanese**
   - If mixed → ask user which direction to convert

### Step 2: Parse into translatable units
Split the document into logical units for translation:

**Preserve as-is (do NOT translate):**
- Markdown headers (`#`, `##`, `###`, etc.) — translate these too but keep the markdown syntax
- Code blocks (``` ... ```) — keep original
- URLs and links — keep original
- File paths — keep original
- Tables — translate cell content but preserve table structure
- Front matter (YAML between `---`) — keep original
- HTML tags — keep original, translate inner text

**Translate sentence by sentence:**
- Each sentence in a paragraph (split by `.` `。` `！` `!` `？` `?`)
- List items (each bullet/numbered item is one unit)
- Header text (keep `##` prefix, translate content)

### Step 3: Convert to bilingual format

For each translatable unit, output both languages with visual separation.

**Format pattern:**

For **Japanese source → bilingual**:
```markdown
## 事業概要
## Business Overview

当社は2025年に蓄電池事業を開始しました。
Our company started the battery storage business in 2025.

主要パートナーはDeye Japan社です。
The main partner is Deye Japan.
```

For **English source → bilingual**:
```markdown
## Business Overview
## 事業概要

Our company started the battery storage business in 2025.
当社は2025年に蓄電池事業を開始しました。

The main partner is Deye Japan.
主要パートナーはDeye Japan社です。
```

**Rules:**
1. Original sentence comes first, translation immediately below
2. One blank line between each bilingual pair
3. Preserve all markdown formatting (bold, italic, links, etc.)
4. Keep proper nouns, company names, product names consistent
5. For financial/IR terms, use standard translations (see reference table)
6. Keep numbers, dates, and codes identical in both languages

### Step 4: Write the bilingual file
1. Create the bilingual version by appending `_bilingual` before the extension:
   - Original: `document.md` → Bilingual: `document_bilingual.md`
   - Place in the same directory as the original
2. Write the full bilingual content to the new file
3. The original file is NOT modified

### Step 5: Report completion
Display:
```
Bilingual conversion complete:
- Source: [full path of original]
- Output: [full path of bilingual file]
- Direction: [Japanese → English / English → Japanese]
- Sentences converted: [count]
```

## Financial/IR Term Reference

| Japanese | English |
|----------|---------|
| 売上高 | Revenue / Net Sales |
| 営業利益 | Operating Profit |
| 経常利益 | Ordinary Profit |
| 当期純利益 | Net Income |
| 自己資本利益率 | Return on Equity (ROE) |
| 投下資本利益率 | Return on Invested Capital (ROIC) |
| 加重平均資本コスト | Weighted Average Cost of Capital (WACC) |
| 株価純資産倍率 | Price-to-Book Ratio (PBR) |
| 第三者割当増資 | Third-Party Allotment |
| 業務提携 | Business Alliance |
| 資本業務提携 | Capital and Business Alliance |
| 取締役会 | Board of Directors |
| 株主総会 | General Meeting of Shareholders |
| 適時開示 | Timely Disclosure |
| 有価証券報告書 | Annual Securities Report |
| 決算短信 | Earnings Summary (Tanshin) |
| 統合報告書 | Integrated Report |
| 中期経営計画 | Medium-Term Management Plan |

## Translation Quality Guidelines

1. **Accuracy over fluency**: Preserve the exact meaning, especially for financial/legal content
2. **Formal tone**: Use formal business language in both languages
3. **Consistent terminology**: Use the same translation for recurring terms throughout the document
4. **Context awareness**: IR documents require precise, regulated language
5. **Numbers**: Keep all numerical values identical (do not convert units unless explicitly asked)

## Examples

### Example 1: Japanese IR document
Input:
```markdown
# 業績ハイライト

当社の2025年度第3四半期の売上高は前年同期比15%増の500億円となりました。
営業利益率は12.5%に改善しました。
```

Output (`_bilingual.md`):
```markdown
# 業績ハイライト
# Financial Highlights

当社の2025年度第3四半期の売上高は前年同期比15%増の500億円となりました。
Our revenue for Q3 FY2025 increased 15% year-over-year to 50 billion yen.

営業利益率は12.5%に改善しました。
The operating profit margin improved to 12.5%.
```

### Example 2: English analysis document
Input:
```markdown
## Market Analysis

The Japanese battery storage market is expected to grow at a CAGR of 20% through 2030.
Key drivers include government subsidies and rising electricity costs.
```

Output (`_bilingual.md`):
```markdown
## Market Analysis
## 市場分析

The Japanese battery storage market is expected to grow at a CAGR of 20% through 2030.
日本の蓄電池市場は2030年まで年平均成長率（CAGR）20%で成長すると予測されています。

Key drivers include government subsidies and rising electricity costs.
主な成長要因は政府補助金と電力コストの上昇です。
```
