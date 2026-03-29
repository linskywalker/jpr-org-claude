# /rename-file - File Renaming with Claude Naming Convention

Rename a file according to the Universal File & Source Naming Convention defined in CLAUDE.md.

## Usage
```
/rename-file                        # Interactive mode - asks for file path
/rename-file <full_path_to_file>    # Rename specified file
```

## Naming Convention Reference

### Structure
```
[grandparent-parent-child]_[concept2]_[concept3]_yyyy-mm-dd_v01.ext
```

### Rules
1. **Always lowercase English** - no uppercase, no Japanese in filenames
2. **Hyphen `-`** = hierarchical relationship (same concept tree)
3. **Underscore `_`** = separate independent concepts
4. **Date format** = `yyyy-mm-dd` (creation date)
5. **Version** = `v01`, `v02`, `v03`... (always 2 digits)
6. **Minimum 3-level hierarchy** (grandparent-parent-child)

### Hierarchy Levels
| Level | Role | Examples |
|-------|------|----------|
| Grandparent | Domain/System | `finance`, `ir`, `etl`, `report`, `meeting`, `analysis` |
| Parent | Category/Module | `quarterly`, `investor`, `edinet`, `kuramoto` |
| Child | Specific Item | `revenue`, `mou`, `deye`, `summary` |

## Instructions

When user provides: `$ARGUMENTS`

### Step 0: Get file path (if not provided)
If `$ARGUMENTS` is empty, use AskUserQuestion to ask:
- "What is the full path of the file to rename?"

### Step 1: Analyze current file
1. Read the file path and extract:
   - Current filename
   - File extension
   - Parent directory path
   - File content (if readable) for context

2. Extract context from directory structure:
   - Project name
   - Task type
   - Company/entity involved

### Step 2: Generate new filename
Based on the analysis, generate a compliant filename:

1. **Identify hierarchy** (from path and content):
   - Grandparent: Domain (e.g., `ir`, `meeting`, `report`, `analysis`)
   - Parent: Category (e.g., `investor`, `kuramoto`, `deye`)
   - Child: Specific item (e.g., `mou`, `summary`, `notes`)

2. **Identify concepts** (purpose/action):
   - What is the file about? (e.g., `analysis`, `summary`, `draft`)

3. **Set date**:
   - Use file creation/modification date if available
   - Or use today's date: `yyyy-mm-dd`

4. **Set version**:
   - Check for existing versions in same directory
   - Start with `v01` for new files
   - Increment if similar file exists

5. **Convert Japanese to English**:
   - 修正事項 → `corrections`
   - 業務提携 → `alliance`
   - 蓄電池 → `battery`
   - 機関投資家 → `investor`
   - ミーティング → `meeting`
   - 倉元製作所 → `kuramoto`
   - 無題のファイル → `untitled` or derive from content

### Step 3: Present options to user
Use AskUserQuestion to confirm:
- Show current filename
- Show proposed new filename
- Explain the naming structure
- Allow user to select or provide alternative

Example:
```
Current:  無題のファイル.md
Proposed: ir-investor-kuramoto_deye-mou-summary_2026-01-18_v01.md

Structure breakdown:
- ir-investor-kuramoto (domain-category-company)
- deye-mou-summary (topic hierarchy)
- 2026-01-18 (date)
- v01 (version)
```

### Step 4: Execute rename
After user confirmation:
1. Use Bash to rename the file:
   ```bash
   mv "old_path" "new_path"
   ```
2. Verify the rename was successful
3. Report the result

### Step 5: Update references (optional)
If the file is referenced elsewhere (e.g., in Obsidian links), offer to:
- Search for references to the old filename
- Update them to the new filename

## Common Japanese-to-English Translations

| Japanese | English |
|----------|---------|
| 修正事項 | corrections |
| 業務提携 | alliance, partnership |
| 蓄電池 | battery, bess |
| 機関投資家 | investor, institutional |
| ミーティング | meeting |
| 倉元製作所 | kuramoto |
| 適時開示 | disclosure |
| 決算 | financial, earnings |
| 分析 | analysis |
| 要約 | summary |
| 議事録 | minutes |
| 調査 | research |
| 報告書 | report |
| 資料 | material, doc |
| セッション | session |
| ログ | log |
| 経歴 | career, bio |
| 無題 | untitled |

## Examples

### Example 1: Japanese filename
```
Current:  無題のファイル.md (contains Deye MOU summary)
Proposed: ir-investor-kuramoto_deye-mou-summary_2026-01-18_v01.md
```

### Example 2: Partially compliant filename
```
Current:  修正事項2026-01-16.md
Proposed: ir-investor-kuramoto_corrections_2026-01-16_v01.md
```

### Example 3: Session log
```
Current:  SESSION_LOG_20260118.md
Proposed: session-log-kuramoto_weco-analysis_2026-01-18_v01.md
```

### Example 4: Research file
```
Current:  倉元製作所_渡邉敏行_経歴調査.md
Proposed: research-executive-kuramoto_watanabe-bio_2026-01-18_v01.md
```
