# /consolidate-tasks - Daily Task Consolidation

Consolidate unfinished tasks from `-Now.md` into a dated section with today's timestamp.

## Usage
```
/consolidate-tasks                    # Use default -Now.md location
/consolidate-tasks <path_to_todo_md>  # Use custom todo file path
```

## Default File Location
```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\0200_TODO\todo 1\daily\-Now\-Now.md
```

## Instructions

When this command is invoked:

### Step 0: Archive and Rotate -Now.md

**Before any consolidation**, create a safe backup and rotate the file:

**Paths:**
```
BASE_DIR = G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\0200_TODO\todo 1\daily\-Now\
OLD_DIR  = {BASE_DIR}old\
```

**Procedure:**

1. **Create `old/` folder** if it doesn't exist:
   ```powershell
   mkdir "{BASE_DIR}old" -Force
   ```

2. **Copy `-Now.md` → `-Now-copy.md`** (fresh working copy):
   ```powershell
   Copy-Item "{BASE_DIR}-Now.md" "{BASE_DIR}-Now-copy.md"
   ```

3. **Rename original `-Now.md` → `-Now_YYYY-MM-DD.md`** (dated archive):
   ```powershell
   Rename-Item "{BASE_DIR}-Now.md" "-Now_YYYY-MM-DD.md"
   ```
   If `-Now_YYYY-MM-DD.md` already exists (multiple consolidations same day), use suffix: `-Now_YYYY-MM-DD_02.md`, `_03.md`, etc.

4. **Rename `-Now-copy.md` → `-Now.md`** (copy becomes new current):
   ```powershell
   Rename-Item "{BASE_DIR}-Now-copy.md" "-Now.md"
   ```

5. **Move dated archive to `old/`**:
   ```powershell
   Move-Item "{BASE_DIR}-Now_YYYY-MM-DD.md" "{OLD_DIR}"
   ```

**Result:** After Step 0:
- `{BASE_DIR}-Now.md` = fresh copy (ready for consolidation in Steps 1-8)
- `{OLD_DIR}-Now_YYYY-MM-DD.md` = pre-consolidation snapshot

**Report:** Include in Step 8 summary:
```
**Archive:** old/-Now_YYYY-MM-DD.md (pre-consolidation backup)
```

### Step 1: Determine target file

If `$ARGUMENTS` is provided, use that path. Otherwise use the default:
```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\0200_TODO\todo 1\daily\-Now.md
```

### Step 2: Read the TODO file

Read the entire file and analyze its structure:
- Identify all sections marked with `#` headers (date-based or category-based)
- Identify completed tasks: `[x]` or `- [x]`
- Identify uncompleted tasks: `[ ]` or `- [ ]`
- Preserve nested task hierarchies (indented sub-tasks)

### Step 3: Extract unfinished tasks

For each uncompleted task `[ ]`:
1. Capture the full task text
2. Capture all nested sub-tasks (maintain indentation)
3. Note the original section it came from
4. If a parent task has some completed and some uncompleted sub-tasks, include only the uncompleted sub-tasks

### Step 4: Detect today's timestamp lines (Priority Promotion)

**Purpose:** When the user invokes `/consolidate-tasks` repeatedly within a short interval (minutes to ~1 hour), it signals that they have been actively editing and timestamping tasks. Lines containing today's date should be promoted to the priority section.

**How it works:**

1. **Scan for today's timestamps:** Search the entire file for lines containing today's date in any of these formats:
   - `YYYY-MM-DD` (e.g., `2026-02-07`)
   - `YYYY/MM/DD` (e.g., `2026/02/07`)
   - `MM-DD` or `MM/DD` (e.g., `02-07`, `02/07`)
   - Japanese format: `M月D日` (e.g., `2月7日`)
   - Section headers with today's date (e.g., `# 2026-02-07-work`)

2. **Promote matching lines:** Any uncompleted task `[ ]` that contains today's date (or is under a section header with today's date) gets **automatically promoted** to `本日の優先タスク (Today's Priority)` — even if it would otherwise be categorized as IT Development, Client Work, etc.

3. **Avoid duplicates:** Tasks promoted to Today's Priority should NOT also appear in their original category section. Mark them as "promoted" during categorization.

4. **Include context:** When promoting a task, also include:
   - Its nested sub-tasks (maintain hierarchy)
   - A `← from [Original Section]` suffix on the parent task for traceability

**Example:**
```markdown
# IT develop
1. [ ] 2026-02-07 fix sync command
2. [ ] old command issue

# クライアント
1. [ ] 2月7日 ハーバー研究所 call
2. [ ] 倉元製作所 report
```

After promotion:
```markdown
## 本日の優先タスク (Today's Priority)
1. [ ] fix sync command ← from IT develop
2. [ ] ハーバー研究所 call ← from クライアント

## IT Development
1. [ ] old command issue

## クライアント案件
1. [ ] 倉元製作所 report
```

**Note:** The date string itself is stripped from the promoted task text for cleaner display (e.g., `2026-02-07 fix sync command` → `fix sync command`).

### Step 5: Categorize remaining tasks

Organize unfinished tasks (that were NOT promoted in Step 4) into these categories:

| Category | Japanese | Criteria |
|----------|----------|----------|
| Today's Priority | 本日の優先タスク | Tasks promoted in Step 4, OR from today's dated section, OR marked urgent |
| IT Development | IT開発 | Tech/development related tasks |
| Client Work | クライアント案件 | Company names, stock codes, client projects |
| Communication | 連絡 | Emails, replies, meetings |
| Other | その他 | Everything else |

**Detection patterns:**
- Client Work: Contains stock codes (4-digit numbers), company names, or paths with `営業資料`, `ranking`
- IT Development: Contains keywords like `command`, `script`, `python`, `mac`, `windows`, `sync`, URLs
- Communication: Contains `返信`, `メール`, `連絡`, `ミーティング`, `会議`

### Step 6: Generate consolidated structure

Create the new file structure:

```markdown
# YYYY-MM-DD 統合タスクリスト (Consolidated Unfinished Tasks)

## 本日の優先タスク (Today's Priority)
1. [ ] Task 1
2. [ ] Task 2

## IT Development
1. [ ] Task 1

## クライアント案件
1. [ ] Company/Project
	1. [ ] Sub-task

## 連絡
1. [ ] Communication task

## メモ
- Any standalone notes/memos from original file

---

# Archive: 完了済み & 過去タスク

## [Original Section Name] (Completed)
- [x] Completed task 1
- [x] Completed task 2

## [Date Section] (Original)
[Preserve original content for reference, especially meeting notes]
```

### Step 7: Write the consolidated file

Overwrite the target file with the new consolidated structure.

### Step 8: Report summary

Output a summary table:

```markdown
## Task Consolidation Complete

**File:** [full path]
**Date:** YYYY-MM-DD

| Category | Unfinished | Completed |
|----------|------------|-----------|
| Today's Priority | X | - |
| IT Development | X | Y |
| Client Work | X | Y |
| Communication | X | Y |
| **Total** | **X** | **Y** |
```

## Special Handling

### Meeting Notes
Meeting notes sections (containing `会議メモ`, `ミーティング`, or extensive nested details) should be:
- Preserved in Archive section with original formatting
- NOT flattened into simple task lists
- Kept for reference even if tasks are uncompleted

### Obsidian Links
Preserve Obsidian-style links:
- `[[link]]` - Internal links
- `![[image.png]]` - Embedded images

### File Paths
Long file paths in tasks should be:
- Shortened to filename only in consolidated section
- Full path preserved in Archive section

## Example

**Before:**
```markdown
# It develop
1. [ ] command 祖先問題
2. [x] .claude 同期問題

# 2026-01-31-work
1. [ ] Just do
2. [ ] lastonemile

# その他
1. [x] 倉元製作所
2. [ ] ハーバー研究所
```

**After:**
```markdown
# 2026-01-31 統合タスクリスト (Consolidated Unfinished Tasks)

## 本日の優先タスク (Today's Priority)
1. [ ] Just do
2. [ ] lastonemile

## IT Development
1. [ ] command 祖先問題

## クライアント案件
1. [ ] ハーバー研究所

---

# Archive: 完了済み & 過去タスク

## It develop (Completed)
- [x] .claude 同期問題

## その他 (Completed)
- [x] 倉元製作所
```

## Related Commands
- `/md-prompt` - Analyze any markdown file for its job/purpose
- `/auto-save` - Auto-save session logs
