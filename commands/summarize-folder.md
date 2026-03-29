# /summarize-folder - Batch MD File Summarizer

Process all markdown files in a folder and generate investor-friendly summaries.

## Usage
```
/summarize-folder                     # Interactive mode - asks for folder path
/summarize-folder <folder_path>       # Process specified folder
```

## Output Format

For each MD file, generate:
```
「20文字見出し＋200文字説明」×5セット
```

## Instructions

When user provides: `$ARGUMENTS`

### Step 0: Get folder path (if not provided)
If `$ARGUMENTS` is empty, use AskUserQuestion to ask:
- "What is the full path of the folder containing MD files to summarize?"

### Step 1: Scan folder for MD files
1. Use Glob to find all `*.md` files in the specified folder
2. List files found and ask user to confirm processing
3. Exclude files that already have `## AI Execution Result` section (already processed)

### Step 2: Process each MD file
For each MD file:

#### 2a. Read and analyze
- Read file content
- Extract key information
- Identify formal names (company names, product names, etc.)

#### 2b. Apply 正式名称引用ルール (Formal Name Quoting)
Preserve formal entity names with abbreviation definitions:
```
[正式名称]（以下、「[略称]」）
```

Examples:
- ✅ `徳業エネルギー日本株式会社（以下、「Deye Japan社」）`
- ✅ `株式会社倉元製作所（コード番号5216 東証スタンダード）`

#### 2b-2. Apply 法的取引引用ルール (Legal Transaction Quoting)
When legal transactions, contracts, or corporate actions are mentioned, **extract and quote the exact legal terminology** as stated in the document.

**Legal Transaction Types to Capture:**
| Category | Japanese Term | English |
|----------|---------------|---------|
| Corporate Actions | 会社分割（簡易新設分割） | Company split (simplified incorporation-type split) |
| | 株式交換 | Share exchange |
| | 第三者割当増資 | Third-party allotment |
| | 新株予約権発行 | Stock acquisition rights issuance |
| Contracts | 業務提携基本契約（MOU） | Basic business alliance agreement (MOU) |
| | 販売代理店契約 | Sales agency agreement |
| | 独占販売権 | Exclusive sales rights |
| | 資本業務提携 | Capital and business alliance |
| Governance | 取締役会決議 | Board of Directors resolution |
| | 株主総会承認 | Shareholders meeting approval |
| | 適時開示 | Timely disclosure |

**Format for Legal Transaction Quote:**
```
「[Exact legal term as written in document]」（[Date if specified]）
```

**Examples:**
- ✅ `「会社分割（簡易新設分割）による子会社設立」（2025年12月5日取締役会決議）`
- ✅ `「業務提携基本契約（MOU）」（効力発生日：2025年10月17日、有効期間：1年間）`
- ✅ `「第三者割当増資」（調達時期・金額・割当先：未定）`
- ✅ `「販売代理権（非独占的・非排他的）」`

**Key Elements to Extract:**
1. **Transaction Type**: Exact legal term (e.g., 簡易新設分割, 株式交換)
2. **Decision Date**: 取締役会決議日, 効力発生日
3. **Conditions**: 非独占的, 重畳的債務負担, etc.
4. **Status**: 締結済み, 予定, 未定

#### 2b-3. Apply エクイティファイナンス開示ルール (Equity Finance Disclosure Rule)
When the IR document relates to equity finance (株式発行、新株予約権、第三者割当増資 etc.), **always extract and calculate the following information**:

**Required Information for Equity Finance:**

| Item | Japanese | Description |
|------|----------|-------------|
| Issue Type | 発行形態 | 第三者割当、公募増資、株式交換、新株予約権 |
| Number of Shares | 発行株式数 | New shares to be issued |
| Issue Price | 発行価額 | Price per share |
| Total Proceeds | 調達金額（総額） | Total amount raised |
| Net Proceeds | 手取金概算額 | After deducting expenses |
| Dilution Rate | 希薄化率 | % dilution to existing shareholders |
| Use of Proceeds | 資金使途 | Planned use of funds |
| Payment Date | 払込期日 | Payment deadline |

**Format for Equity Finance Section:**
```markdown
**エクイティファイナンス詳細 (Equity Finance Details):**

| 項目 | 内容 |
|------|------|
| 発行形態 | [Type] |
| 発行株式数 | [X]株（発行済株式総数の[Y]%） |
| 発行価額 | [Z]円/株 |
| 調達金額（総額） | [A]百万円 |
| 手取金概算額 | [B]百万円 |
| 希薄化率 | [C]%（潜在株式含む場合：[D]%） |
| 資金使途 | [Description] |
| 払込期日 | [Date] |

**希薄化の説明:**
- 発行前株式数：[X]株
- 発行株式数：[Y]株
- 発行後株式数：[X+Y]株
- 既存株主持分比率：[Before]% → [After]%
```

**Examples:**

For 第三者割当増資:
```markdown
**エクイティファイナンス詳細 (Equity Finance Details):**

| 項目 | 内容 |
|------|------|
| 発行形態 | 第三者割当増資 |
| 発行株式数 | 5,000,000株（発行済株式総数の10.4%） |
| 発行価額 | 200円/株 |
| 調達金額（総額） | 1,000百万円 |
| 手取金概算額 | 980百万円 |
| 希薄化率 | 9.4% |
| 資金使途 | 設備投資600百万円、運転資金400百万円 |
| 払込期日 | 2025年12月15日 |

**希薄化の説明:**
- 発行前株式数：47,998,575株
- 発行株式数：5,000,000株
- 発行後株式数：52,998,575株
- 既存株主持分比率：100% → 90.6%
```

For 新株予約権:
```markdown
**エクイティファイナンス詳細 (Equity Finance Details):**

| 項目 | 内容 |
|------|------|
| 発行形態 | 第3回新株予約権 |
| 新株予約権の数 | 50,000個 |
| 潜在株式数 | 5,000,000株（1個あたり100株） |
| 行使価額 | 250円/株 |
| 調達金額（行使時最大） | 1,250百万円 |
| 行使期間 | 2025年4月1日～2027年3月31日 |
| 潜在希薄化率 | 10.4% |

**希薄化の説明:**
新株予約権が全て行使された場合、発行済株式総数47,998,575株に対して5,000,000株（10.4%）が新規発行され、既存株主の持分比率は90.6%に低下する可能性があります。
```

#### 2c. Generate summary
Create **minimum 5 sets, maximum as needed** based on document complexity:
- **見出し (20文字)**: Concise headline capturing the key point
- **説明 (200文字)**: Detailed explanation for investors

**Flexible Set Count Rule:**
| Document Complexity | Number of Sets |
|---------------------|----------------|
| Simple disclosure (1-2 topics) | 5 sets (minimum) |
| Standard disclosure (3-4 topics) | 5-7 sets |
| Complex disclosure (5+ topics) | 7-10 sets |
| Comprehensive report (many topics) | 10-15 sets |

**When to add more sets:**
- Multiple business segments discussed
- Multiple legal transactions in one document
- Equity finance with detailed use of proceeds
- Risk factors section included
- Future outlook/guidance provided
- Multiple partner companies involved
- Historical context + current status + future plans

**Topic Coverage Checklist:**
1. Main announcement/headline
2. Background/reason for transaction
3. Transaction details (legal terms, dates)
4. Financial impact (if applicable)
5. Equity finance details (if applicable)
6. Partner/counterparty information
7. Risk factors (if mentioned)
8. Future outlook/next steps
9. Timeline/schedule
10. Additional context (market data, industry info)

Format:
```markdown
### 1. [20文字見出し]
[200文字説明 - include formal names on first mention]

### 2. [20文字見出し]
[200文字説明]

... (minimum 5 sets, add more as needed)
```

#### 2d. Append to file
Add section to each MD file:
```markdown
---

## AI-Friendly Summary (Investor Format)

**正式名称定義 (Formal Name Definitions):**
- [List all formal names found in document]

**法的取引定義 (Legal Transaction Definitions):**
- [List all legal transactions with exact quotes, dates, and conditions]

**エクイティファイナンス詳細 (Equity Finance Details):** ← Include only if applicable
| 項目 | 内容 |
|------|------|
| 発行形態 | [Type] |
| 発行株式数 | [X]株（発行済株式総数の[Y]%） |
| 発行価額 | [Z]円/株 |
| 調達金額 | [A]百万円 |
| 希薄化率 | [B]% |
| 資金使途 | [Description] |

**希薄化の説明:** ← Include only if applicable
[Explanation of dilution impact on existing shareholders]

---

### 1. [見出し]
[説明]

### 2. [見出し]
[説明]

### 3. [見出し]
[説明]

### 4. [見出し]
[説明]

### 5. [見出し]
[説明]

### 6. [見出し] ← Add if more topics exist
[説明]

... (continue as needed, minimum 5, no maximum limit)
[説明]
```

### Step 3: Create summary file with naming rule
For each processed file, create a NEW summary file in a subfolder (do not modify original):

**Folder Structure:**
```
[source_folder]/
├── original_file1.md
├── original_file2.md
└── investor-summary/          ← NEW subfolder (create if not exists)
    ├── original_file1_investor-summary.md
    └── original_file2_investor-summary.md
```

**Naming Rule:**
```
[source_folder]/investor-summary/[original_filename_without_ext]_investor-summary.md
```

**Examples:**
- Original: `web-ir/20260113_主要株主の異動.md`
- Summary: `web-ir/investor-summary/20260113_主要株主の異動_investor-summary.md`

- Original: `web-ir/20251023_徳業エネルギー日本との業務提携.md`
- Summary: `web-ir/investor-summary/20251023_徳業エネルギー日本との業務提携_investor-summary.md`

**Note:**
- Original files are NOT modified
- Create `investor-summary` subfolder if it doesn't exist
- All summaries are collected in one subfolder for easy access

### Step 4: Generate summary report
Create a summary report of all processed files:
```markdown
## Processing Report

| Original File | Status | Summary Generated |
|---------------|--------|-------------------|
| file1.md | ✅ Completed | Yes |
| file2.md | ✅ Completed | Yes |
| file3.md | ⏭️ Skipped (already processed) | - |

### Files Renamed:
- old_name.md → new_name.md
```

## Summary Writing Guidelines

### For 見出し (20 characters):
- Use impactful, action-oriented language
- Include key entity or metric when possible
- Examples:
  - `Deye社との業務提携で蓄電池事業本格展開`
  - `世界初オールインワン型蓄電池を日本展開`
  - `マイクログリッドで地産地消電力網構築`

### For 説明 (200 characters):
- Start with formal company name on first mention
- Include specific numbers/metrics when available
- Explain significance for investors
- Keep technical terms but explain if needed

## Common Domain Mappings

| Folder Context | Domain | Typical Content |
|----------------|--------|-----------------|
| web-ir | IR materials | Press releases, disclosures |
| meeting | Meeting notes | Discussion points, action items |
| analysis | Research | Financial analysis, market research |
| report | Reports | Formal reports, summaries |

## Example Output

### Example 1: Business Alliance (MOU)

For a file about Deye MOU:

```markdown
---

## AI-Friendly Summary (Investor Format)

**正式名称定義 (Formal Name Definitions):**
- 株式会社倉元製作所（コード番号5216 東証スタンダード）
- 徳業エネルギー日本株式会社（以下、「Deye Japan社」）
- 宁波德业科技有限公司（Ningbo Deye Technology Co., Ltd.）

**法的取引定義 (Legal Transaction Definitions):**
- 「業務提携基本契約（MOU）」（2025年10月23日取締役会決議、効力発生日：2025年10月17日、有効期間：1年間）
- 「販売代理権（非独占的・非排他的）」（日本市場における蓄電池システム販売権）

---

### 1. Deye Japan社との業務提携で蓄電池事業本格展開
株式会社倉元製作所（コード番号5216 東証スタンダード）は2025年10月23日、「業務提携基本契約（MOU）」を締結...
```

### Example 2: Corporate Split

For a file about company split:

```markdown
**法的取引定義 (Legal Transaction Definitions):**
- 「会社分割（簡易新設分割）」（2025年12月5日取締役会決議、効力発生日：2025年12月15日予定）
- 「第三者割当増資」（新設会社にて実施予定、調達時期・金額・割当先：未定、当社持株比率：過半数維持予定）
- 「重畳的債務負担」（本新設分割に伴う債務承継方式）
```

### Example 3: Share Transfer

```markdown
**法的取引定義 (Legal Transaction Definitions):**
- 「株式交換による完全子会社化」（2024年11月1日効力発生）
- 「独占販売代理店契約」（締結予定、条件交渉中）
```
