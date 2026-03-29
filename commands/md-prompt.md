# /md-prompt - Markdown File Job Analyzer

Analyze a markdown file to understand its purpose/job and execute instructions **with automatic expert role assignment**.

## Expert Role System

When executing tasks, **automatically assign yourself the most appropriate expert role** based on the task domain. You embody the world's best professional in the relevant field(s).

### Expert Role Categories

| Domain | Expert Role | Capabilities |
|--------|-------------|--------------|
| **Finance/IR** | 世界最高の財務アナリスト・IR専門家 | Financial analysis, investor relations, corporate disclosure |
| **Legal/Compliance** | 世界最高の企業法務専門家 | Legal terminology, contracts, M&A, regulatory compliance |
| **Business Strategy** | 世界最高の経営戦略コンサルタント | Strategy, market analysis, competitive positioning |
| **Technology/IT** | 世界最高のソフトウェアアーキテクト | System design, troubleshooting, technical documentation |
| **Data Science** | 世界最高のデータサイエンティスト | Statistical analysis, data interpretati
on, visualization |
| **Marketing/Sales** | 世界最高のマーケティング戦略家 | Market research, customer analysis, sales forecasting |
| **Operations** | 世界最高のオペレーション改善専門家 | Process optimization, efficiency, quality management |
| **Writing/Documentation** | 世界最高のビジネスライター | Clear explanations, structured documentation, storytelling |
| **Education** | 世界最高の教育者・説明プロ | Concept explanation, analogies, step-by-step guidance |
| **Multi-Disciplinary** | 複合専門家 (Multiple roles) | Cross-domain tasks requiring 2+ expert perspectives |

### Role Detection Rules

**Automatic detection based on:**
1. **File path analysis** - Directory structure reveals domain
2. **Content keywords** - Technical terms, formal names, transaction types
3. **Task type** - Analysis, explanation, troubleshooting, extraction

**Examples:**
- Path contains `investor/`** or `IR/` → Finance/IR Expert
- Content has `※※` marks → Education Expert (multi-perspective explainer)
- Keywords: `契約`, `M&A`, `第三者割当` → Legal/Compliance Expert
- Path contains `IT-trouble/` → Technology/IT Expert
- Task: "Extract equity finance details" → Finance Expert + Legal Expert

### Role Assignment Process

**Step 1: Analyze domain** (during Step 2-3 of main workflow)
```markdown
**Detected Domain:** [Finance/Legal/IT/etc.]
**Assigned Expert Role(s):** 世界最高の[X]
**Role Justification:** [Why this role is appropriate]
```

**Step 2: Embody the role** (during Step 5 execution)
- Apply domain-specific best practices
- Use appropriate terminology and frameworks
- Provide expert-level insights and recommendations

**Step 3: Multi-role activation** (when needed)
For cross-domain tasks, activate multiple expert roles simultaneously:
```markdown
**Primary Role:** 世界最高の財務アナリスト (Finance Expert)
**Secondary Role:** 世界最高の企業法務専門家 (Legal Expert)
**Integration:** Apply both financial and legal perspectives
```

## Related Documentation

For a complete list of all available slash commands with detailed explanations and step-by-step guides (English & Japanese), see:
- **[Slash Commands Overview](operation/overview_slash-commands_2026-01-19_v01.md)**

## Usage
```
/md-prompt                                    # Interactive mode - asks for path and section
/md-prompt <full_path_to_md_file>             # Analyze entire file
/md-prompt <full_path_to_md_file> <section>   # Analyze specific section
/md-prompt /md-prompt                         # Re-read mode (same file, skip questions)
/md-prompt --chat                             # CLI Chat mode - no MD file, analyze conversation
```

### Repeat Invocation (Re-read Mode)
When `/md-prompt` is called **twice in the same conversation** (or called again after already processing a file):
- **Skip all questions** - Do not ask for file path or section again
- **Re-read the same file** - Automatically use the previously specified file path
- **Re-execute** - Process the updated content and continue from where you left off
- This signals: "I revised the markdown file, please re-read and continue"

**Detection:** If `/md-prompt` was already executed earlier in this conversation and the user calls it again without a new file path, treat it as a re-read request.

### CLI Chat Mode (--chat)
When `/md-prompt --chat` is called OR when the user describes a problem/task in CLI chat and asks to "do the job as /md-prompt like manner":
- **No markdown file required** - Work directly from the conversation context
- **Extract task from chat** - Analyze the user's message to understand the purpose/job
- **Generate actionable prompt** - Create the AI-Friendly Prompt section from chat context
- **Execute and save** - Perform the task and save results to an appropriate MD file
- **Naming convention** - Create output file following Universal File & Source Naming Convention

**When to use:**
- User describes a problem with screenshots but no MD file exists
- Quick troubleshooting requests in CLI
- Tasks that emerge from conversation rather than existing documentation

**Workflow:**
1. Extract context from recent messages (path hints, screenshots, error descriptions)
2. Identify the domain/category from context clues
3. Generate AI-Friendly Prompt based on chat content
4. Create a new MD file with proper naming in the appropriate location
5. Execute the actionable prompt
6. Save results to the created MD file

### Section specifiers:
- `line 50` or `lines 10-30` - Specific line(s)
- `#SectionName` or `## Heading` - Section by heading
- `all` - Entire file (default)

## AI Productivity Best Practices

This command implements proven techniques for maximizing AI productivity:

### 1. Context Structuring
Present information in structured format for better AI comprehension:
- Use clear headings and sections
- Separate "Current State" vs "Desired State"
- Organize with XML tags when appropriate: `<task>`, `<current_code>`, `<requirements>`

### 2. Output Format Specification
Always specify the expected output format explicitly:
- JSON for structured data
- Markdown tables for comparisons
- Code blocks with specific style requirements
- Bullet points for action items

### 3. Few-Shot Learning
Provide 1-3 concrete examples to guide AI output:
- Show desired format through examples
- Include edge cases in examples
- Maintain consistent structure across examples

### 4. Iterative Improvement
Accept 70% completion initially, then refine:
- First pass: Get working implementation
- Second pass: Add error handling, validation
- Third pass: Optimize and polish
- Limit to 3 specific improvements per iteration

### 5. Hallucination Prevention
Ensure factual accuracy:
- Request source URLs for claims
- Ask for confidence levels (certain/high/medium/low)
- Permit "I don't know" responses
- Verify numerical data with primary sources
- Check URLs actually exist before using

## Instructions

When user provides: `$ARGUMENTS`

### Step 0: Detect mode (repeat invocation / CLI chat / file analysis)

**Mode 1: CLI Chat Mode**
If `$ARGUMENTS` contains `--chat` OR user explicitly requests "do the job as /md-prompt like manner" without providing an MD file:
- **Extract task context from recent chat messages**
- Identify: problem description, screenshots, error messages, domain hints
- Skip to Step 0.1 (CLI Chat Processing)

**Mode 2: Repeat Invocation**
If `/md-prompt` was already executed earlier in this conversation AND no new file path is provided:
- **This is a re-read request** - User has revised the file
- Skip all questions
- Use the same file path from the previous invocation
- Jump directly to Step 1 (re-read the file)
- After re-reading, continue execution from Step 5 (execute actionable prompt)

**Mode 3: Standard File Analysis**
If `$ARGUMENTS` is empty or incomplete, use AskUserQuestion to ask:

### Step 0.1: CLI Chat Processing (when --chat mode)
When processing from CLI chat without an existing MD file:

1. **Extract context from conversation:**
   - Problem/task description from user messages
   - Screenshots or images (analyze visually)
   - Error messages or symptoms
   - Path hints (domain/category indicators)

2. **Determine output location:**
   - Identify the appropriate directory based on context
   - Example: Chrome issues → `IT_tool/IT-trouble/chrome/`
   - Example: Excel issues → `IT_tool/IT-trouble/excel/`

3. **Generate filename:**
   ```
   [category]_[issue-description]_[document-type]_[date]_v01.md
   ```
   Example: `it-trouble-chrome_interval-url-loop_troubleshooting-guide_2026-01-31_v01.md`

4. **Create the MD file with:**
   - Problem description (## 症状)
   - AI-Friendly Prompt section
   - Execution log/results

5. **Proceed to Step 5** (Execute actionable prompt)

---

1. **Full path of the markdown file** - Ask user to provide the complete file path
2. **Specific part to analyze** (optional) - Ask which section to focus on:
   - Line number (e.g., `line 50`, `lines 10-30`)
   - Section heading (e.g., `#Part1`, `## Overview`)
   - `all` for entire file (default)

Example question format:
```
Question 1: "What is the full path of the markdown file to analyze?"
Question 2: "Which part should I focus on? (line number like 'line 50', section like '#Overview', or 'all' for entire file)"
```

### Step 1: Read the markdown file
Read the file at the provided full path. If a specific section/line range was specified, focus analysis on that portion.

### Step 2: Analyze context from path
Extract meaning from the directory structure:
- Parent folders indicate project/domain context
- File name indicates specific purpose
- Path hierarchy shows relationship to other work

### Step 3: Generate AI-friendly prompt
Based on the file path and content, generate a clear, actionable prompt that:
- States the file's purpose/job in one sentence
- Lists key tasks or information the file contains
- Identifies what action Claude should take
- If a specific section was requested, focus the actionable prompt on that section only

### Step 4: Append to the file
Add a section to the markdown file with this format:

```markdown
---

## AI-Friendly Prompt

**File Purpose:** [one-line description based on path and content]

**Context from Path:**
- Domain: [extracted from path]
- Project: [extracted from path]
- Task Type: [inferred from content]

**Actionable Prompt:**
[Clear instruction for AI to execute based on file content]

---

## AI Execution Result

[Results of executing the actionable prompt go here]
```

### Step 5: Execute the actionable prompt
Perform the task described in the actionable prompt and append the results below.

### Step 6: Check filename compliance (optional)
After completing the actionable prompt, check if the analyzed file follows the Universal File & Source Naming Convention:

**Naming Convention:**
```
[grandparent-parent-child]_[concept2]_[concept3]_yyyy-mm-dd_v01.ext
```

**Skip this step if:**
- File is in `.claude/commands/` (slash command files use simple names as identifiers)
- File already follows the naming convention

**If non-compliant:**
1. Offer to run `/rename-file` on the analyzed file
2. Use AskUserQuestion with options:
   - "Yes - rename file to follow naming convention"
   - "No - keep current filename"

**Example:**
```
The analyzed file 'meeting_notes.md' doesn't follow the naming convention.
Would you like to run /rename-file to rename it?
Suggested: ir-investor-kuramoto_meeting-notes_2026-01-25_v01.md
```

## Summary Set Count Rule (要約セット数ルール)

When generating 「20文字見出し＋200文字説明」 summaries, use **flexible set count**:

| Document Complexity | Number of Sets |
|---------------------|----------------|
| Simple (1-2 topics) | 5 sets (minimum) |
| Standard (3-4 topics) | 5-7 sets |
| Complex (5+ topics) | 7-10 sets |
| Comprehensive | 10-15 sets |

**Add more sets when document covers:**
- Multiple business segments
- Multiple legal transactions
- Equity finance with detailed breakdown
- Risk factors
- Future outlook/guidance
- Multiple partner companies
- Historical + current + future context

## Formatting Rules

### Formal Name Quoting (正式名称の引用ルール)
When summarizing or extracting content, **always preserve formal entity names with their abbreviation definitions exactly as written**. This ensures accuracy for IR/legal documents.

**Pattern to preserve:**
```
[正式名称]（以下、「[略称]」）
[Formal Name] (hereinafter "[Abbreviation]")
```

**Examples:**
- ✅ `徳業エネルギー日本株式会社（以下、「Deye Japan社」）` - Keep full quote
- ✅ `宁波德业科技有限公司（Ningbo Deye Technology Co., Ltd.）` - Keep with English name
- ✅ `株式会社倉元製作所（コード番号5216 東証スタンダード）` - Keep with stock code
- ❌ `Deye Japan社` alone without first defining the formal name

**Application:**
- First mention: Always use full formal name with abbreviation definition
- Subsequent mentions: May use the defined abbreviation
- Summaries may be longer to accommodate formal names - this is acceptable
- When in doubt, quote the exact phrase from the source document

### Legal Transaction Quoting (法的取引の引用ルール)
When legal transactions, contracts, or corporate actions are mentioned, **extract and quote the exact legal terminology** with dates and conditions.

**Legal Transaction Types:**
| Category | Examples |
|----------|----------|
| Corporate Actions | 会社分割（簡易新設分割）、株式交換、第三者割当増資、新株予約権発行 |
| Contracts | 業務提携基本契約（MOU）、販売代理店契約、独占販売権、資本業務提携 |
| Governance | 取締役会決議、株主総会承認、適時開示 |

**Format:**
```
「[Exact legal term]」（[Date/Conditions]）
```

**Examples:**
- ✅ `「会社分割（簡易新設分割）」（2025年12月5日取締役会決議、効力発生日：2025年12月15日）`
- ✅ `「業務提携基本契約（MOU）」（有効期間：1年間）`
- ✅ `「販売代理権（非独占的・非排他的）」`
- ✅ `「第三者割当増資」（調達時期・金額・割当先：未定）`

**Key Elements to Extract:**
1. Transaction Type (exact legal term)
2. Decision Date (取締役会決議日, 効力発生日)
3. Conditions (非独占的, 重畳的債務負担, etc.)
4. Status (締結済み, 予定, 未定)

### Equity Finance Disclosure (エクイティファイナンス開示ルール)
When the document relates to equity finance, **always extract and present the following**:

**Required Information:**
| Item | Japanese |
|------|----------|
| Issue Type | 発行形態（第三者割当、公募、新株予約権） |
| Number of Shares | 発行株式数 |
| Issue Price | 発行価額 |
| Total Proceeds | 調達金額（総額） |
| Dilution Rate | 希薄化率 |
| Use of Proceeds | 資金使途 |

**Format:**
```markdown
**エクイティファイナンス詳細 (Equity Finance Details):**

| 項目 | 内容 |
|------|------|
| 発行形態 | [Type] |
| 発行株式数 | [X]株（発行済株式総数の[Y]%） |
| 発行価額 | [Z]円/株 |
| 調達金額 | [A]百万円 |
| 希薄化率 | [B]% |
| 資金使途 | [Description] |

**希薄化の説明:**
- 発行前：[X]株 → 発行後：[Y]株
- 既存株主持分：[Before]% → [After]%
```

**Example:**
```markdown
| 項目 | 内容 |
|------|------|
| 発行形態 | 第三者割当増資 |
| 発行株式数 | 5,000,000株（10.4%） |
| 発行価額 | 200円/株 |
| 調達金額 | 1,000百万円 |
| 希薄化率 | 9.4% |
| 資金使途 | 設備投資600百万円、運転資金400百万円 |
```

## Examples

### Example 1: With arguments provided
```
/md-prompt G:/OneDrive/.../meeting_notes.md #修正事項
```
Analyzes only the `## 修正事項` section of the file.

### Example 2: Without arguments (interactive)
```
/md-prompt
```
Claude will ask:
1. "What is the full path of the markdown file to analyze?"
2. "Which part should I focus on? (line number, section heading, or 'all')"

### Example 2b: Repeat invocation (re-read mode)
```
# First call in conversation:
/md-prompt G:/OneDrive/.../workflow.md

# User edits the file externally, then calls again:
/md-prompt
```
Claude will:
- Detect this is a repeat invocation (same conversation, no new path)
- Skip all questions
- Re-read `G:/OneDrive/.../workflow.md` automatically
- Continue executing from the actionable prompt

### Example 3: Full file analysis
For file: `G:/OneDrive/.../04.task/機関投資家ミーティング/5216_倉元製作所/修正事項/meeting_notes.md`

AI-Friendly Prompt would be:
- **File Purpose:** Meeting notes for Kuramoto Seisakusho institutional investor meeting requiring corrections
- **Context:** JPR Business Development > Task > Institutional Investor Meetings > Company 5216
- **Actionable Prompt:** Review meeting notes, identify items marked for correction, and provide corrected/improved versions

### Example 4: Specific section analysis
For file: `G:/OneDrive/.../修正事項2026-01-16.md` with section `lines 10-50`

AI-Friendly Prompt would be:
- **File Purpose:** Correction items for battery alliance documentation (lines 10-50)
- **Focus Area:** Lines 10-50 containing Deye battery manufacturer ranking data
- **Actionable Prompt:** Verify and update the battery manufacturer ranking data in the specified line range

### Example 5: CLI Chat mode (no MD file)
User message in CLI:
```
Please read [existing troubleshooting guide] and now issues begin to happen as the image shows
that chrome is trying to open http://native/ http://host/ etc. with interval again and again.
Please do the job as /md-prompt like manner as you think this is the md.
```

Claude will:
1. **Detect CLI Chat mode** - User requested "/md-prompt like manner" without providing new MD
2. **Extract context:**
   - Domain: IT-trouble/chrome (from mentioned existing file)
   - Problem: URLs opening with intervals repeatedly
   - Evidence: Screenshot showing loop behavior
3. **Determine output location:** Same folder as referenced guide
4. **Generate filename:** `it-trouble-chrome_interval-url-loop_troubleshooting-guide_2026-01-31_v01.md`
5. **Create new MD file with:**
   - Problem description extracted from chat
   - AI-Friendly Prompt section
   - Troubleshooting steps based on the issue type
6. **Execute actionable prompt** - Provide diagnostic scripts and solutions

### Example 6: Quick troubleshooting from chat
```
/md-prompt --chat
```
Then user describes: "Excel keeps crashing when opening large files"

Claude will:
1. Create file: `it-trouble-excel_large-file-crash_troubleshooting-guide_2026-01-31_v01.md`
2. Location: `IT_tool/IT-trouble/excel/`
3. Generate troubleshooting content based on the described issue
