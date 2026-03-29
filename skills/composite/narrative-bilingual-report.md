# Narrative Bilingual Report Generator

## Overview

Generate professional bilingual (Japanese/English) HTML reports with narrative stories for each data table. Designed for JICA reports, cost estimation documents, and other formal Japanese-English business documents.

## When to Use

- JICA project reports requiring detailed explanations
- Cost estimation documents with tables needing context
- Financial analysis reports for Japanese-Indian projects
- Any formal bilingual report where tables need narrative explanation

## Requirements

Each table in the report MUST have:
- **Minimum 150 Japanese words** of narrative explanation
- **English translation** of the narrative
- Context explaining the significance of the data
- Connection to the overall project story

## HTML Structure

### Narrative CSS Class

```css
.narrative {
    background: linear-gradient(135deg, #f8fafc 0%, #edf2f7 100%);
    border: 1px solid var(--border-color);
    border-left: 4px solid var(--secondary-color);
    padding: 15px 18px;
    margin: 15px 0;
    font-size: 9.5pt;
    line-height: 1.9;
}

.narrative-jp {
    margin-bottom: 12px;
    padding-bottom: 12px;
    border-bottom: 1px dashed #cbd5e0;
}

.narrative-en {
    color: #4a5568;
    font-style: italic;
}
```

### Narrative Block Template

```html
<div class="narrative">
    <div class="narrative-jp">
        [Japanese narrative - minimum 150 words]
        本プロジェクトの費用構造は、明確な3つの柱で構成されている。第一の柱である基礎インフラ（USD 4,460万）は、道路、上下水道、電力供給など、工業団地として機能するための必須要素を含む...
    </div>
    <div class="narrative-en">
        [English translation of the narrative]
        The project's cost structure rests on three distinct pillars. The first pillar—Basic Infrastructure (USD 44.6M)—covers essential elements for industrial park functionality: roads, water supply and drainage, and power distribution...
    </div>
</div>
```

## Narrative Content Guidelines

### What Each Narrative Should Include

1. **Context** - Why this data matters in the project
2. **Key Insights** - What the numbers reveal
3. **Implications** - What this means for stakeholders
4. **Connections** - How it relates to other sections

### Narrative Types by Section

| Section Type | Focus Areas |
|--------------|-------------|
| **Financial Summary** | Budget interpretation, currency conversions, risk ranges |
| **Cost Breakdown** | Major cost drivers, percentage analysis, comparisons |
| **Source Reliability** | Documentation quality, verification status, gaps |
| **Coverage Assessment** | Requirements mapping, uncovered items, priorities |
| **Risk Analysis** | Impact quantification, mitigation strategies |
| **Action Items** | Timeline urgency, dependencies, responsibilities |

## A4 Page Layout

```css
:root {
    --page-width: 210mm;
    --page-height: 297mm;
    --margin-top: 25mm;
    --margin-bottom: 25mm;
    --margin-left: 25mm;
    --margin-right: 25mm;
}

.page {
    width: var(--page-width);
    min-height: var(--page-height);
    background: white;
    margin: 20px auto;
    padding: var(--margin-top) var(--margin-right) var(--margin-bottom) var(--margin-left);
    box-shadow: 0 4px 20px rgba(0, 0, 0, 0.15);
    page-break-after: always;
}
```

## Workflow

### Step 1: Read Source Materials
- Read CODEBASE_INDEX.md or project documentation
- Read session logs for context
- Understand the project story

### Step 2: Identify Tables
- List all tables in the existing HTML
- Note the purpose of each table
- Plan narrative content for each

### Step 3: Write Narratives
For each table:
1. Write Japanese narrative (150+ words)
2. Translate to English
3. Place narrative before or after table as appropriate

### Step 4: Apply Styling
- Add `.narrative` class to containers
- Separate JP/EN with `.narrative-jp` and `.narrative-en`
- Ensure proper page breaks

## Example Output

```html
<h2>2.1 Cost Structure / 費用構造</h2>

<div class="narrative">
    <div class="narrative-jp">
        本プロジェクトの費用構造は、明確な3つの柱で構成されている。第一の柱である基礎インフラ（USD 4,460万）は、道路、上下水道、電力供給など、工業団地として機能するための必須要素を含む。第二の柱である建物・施設（USD 690万）は、レンタル工場や倉庫といった入居企業向けの施設を整備するものである。そして第三の柱である環境サービス（USD 3,410万）は、本プロジェクトを通常の工業団地から差別化する最大の特徴である。廃棄物発電プラント（WtE）を中心に、プラスチック、E-waste、食品廃棄物、汚泥、自動車など多様なリサイクル施設を配置し、まさに「都市鉱山」として機能する循環型経済拠点を形成する。
    </div>
    <div class="narrative-en">
        The project's cost structure rests on three distinct pillars. The first pillar—Basic Infrastructure (USD 44.6M)—covers essential elements for industrial park functionality: roads, water supply and drainage, and power distribution. The second pillar—Buildings & Facilities (USD 6.9M)—provides tenant-oriented facilities including rental factories and warehouses. The third pillar—Environmental Services (USD 34.1M)—represents the key differentiator setting this project apart from conventional industrial parks.
    </div>
</div>

<table>
    <tr>
        <th>Category / カテゴリ</th>
        <th class="text-right">USD</th>
        <th class="text-right">Share</th>
    </tr>
    <tr>
        <td>A. Basic Infrastructure / 基礎インフラ</td>
        <td class="text-right">44,566,266</td>
        <td class="text-right">52.1%</td>
    </tr>
    <!-- ... more rows ... -->
</table>
```

## Version Naming Convention

When creating narrative editions:
```
[original-name]_v[N+1]_A4.html
```

Example:
- Original: `report_v03_A4.html`
- Narrative: `report_v04_A4.html`

## Dependencies

- Noto Sans JP / Noto Serif JP fonts (Google Fonts)
- A4 print-ready CSS
- Bilingual content expertise

## Related Skills

- `foundational/text-transform/date-format.md` - Japanese date formatting
- `composite/pdf-operation.md` - PDF processing for source materials

---

**Created:** 2026-02-06
**Use Case:** Indo Eco-Town JICA Report
**Author:** J-Phoenix Research (Claude AI支援)
