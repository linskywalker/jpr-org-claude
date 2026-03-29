# Resume Day - List Resumable Sessions

List all resumable Claude Code sessions within a specified time range and save to markdown.

## Usage

```
/resume-day
```

## Instructions

### Step 1: Ask User for Time Range

Use the AskUserQuestion tool to ask the user:

**Question:** "How long hours do you want to have resumable session list display?"

**Options:**
- 24 hours (1 day)
- 72 hours (3 days)
- 168 hours (7 days)
- 240 hours (10 days)

### Step 2: Search for Sessions

After getting the user's response, search for session files:

```bash
# Convert hours to days for find command
# hours / 24 = days (round up)

find /c/Users/$USER/.claude/projects -maxdepth 2 -name "*.jsonl" -mtime -[DAYS] 2>/dev/null | grep -v "agent-" | xargs ls -lt 2>/dev/null
```

### Step 3: Create Markdown Table

Create a markdown file with the following structure:

```markdown
# Resumable Sessions List

**Generated:** YYYY-MM-DD HH:MM
**Time Range:** [X] hours
**Total Sessions:** [N]

## Sessions

| # | Date | Time | Repository/Project | Session ID | Size |
|---|------|------|-------------------|------------|------|
| 1 | Jan 15 | 05:00 | project-name | `session-id` | 73KB |
| ... | ... | ... | ... | ... | ... |

## How to Resume

To resume a session, navigate to the project directory and run:
```bash
claude --resume <session-id>
```
```

### Step 4: Save File

Save the markdown file to:
`G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\log-md\00.operation-md\03.10days-resum\`

**File naming convention:**
`resume-list_{HOURS}h_{YYYY-MM-DD-HH-MM}.md`

Example: `resume-list_72h_2026-01-15-05-10.md`

### Step 5: Confirm

Display confirmation message to user:
- Number of sessions found
- File path where the list was saved
- How to use the resume command

## Output Directory

`G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\log-md\00.operation-md\03.10days-resum\`

## Session Data Location

Claude Code stores session data in:
`C:\Users\[USERNAME]\.claude\projects\[PROJECT-PATH]\[SESSION-ID].jsonl`

- Exclude files starting with `agent-` (these are subagent sessions)
- Sort by modification time (most recent first)
- Include file size as activity indicator

---
**Original Path / 元のパス**: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\resume-day.md`
