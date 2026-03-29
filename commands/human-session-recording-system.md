# /human-session-recording-system - Manual Session Recording

Record session activity to daily work log. Run each time you want to capture what happened.

## Usage
```
/human-session-recording-system
```

No auto-recording. No background process. Only records when you invoke this command.
Each invocation appends the **diff** (new activity since last invocation) to the daily file.

## Instructions

### Step 1: Determine Today's File

```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\0200_TODO\todo 1\daily\-Now\what_I_did\What I did YYYY-MM-DD.md
```

If file does NOT exist, create with:

```markdown
---
date: YYYY-MM-DD
type: daily-work-log
tags: [daily, what-i-did, work-log]
---

# What I did YYYY-MM-DD

> Manual work log. Each `/human-session-recording-system` invocation appends entries.
```

If file exists, read it to determine what's already recorded.

### Step 2: Read -Now.md for Task Context

Read this file:
```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\0200_TODO\todo 1\daily\-Now\-Now.md
```

Find which task in `-Now.md` relates to the current session's work. Look for:
- `[[wiki-link]]` entries that match the current task
- Full paths to `task.md` files relevant to the work
- The `#` section heading (e.g., `## 本日の優先タスク`, `## クライアント案件`, `## IT Development`)
- The line number range where the task appears

Record this as **Task Origin** in the session entry.

### Step 3: Collect Session IDs

```powershell
# Claude Code
powershell -Command "Get-ChildItem 'C:\Users\宮下修\.claude\projects\' -Recurse -Filter '*.jsonl' | Sort-Object LastWriteTime -Descending | Select-Object -First 1 BaseName"

# Antigravity
powershell -Command "Get-ChildItem 'C:\Users\宮下修\.claude\projects\C--Users------antigravity\' -Filter '*.jsonl' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1 BaseName"

# Gemini CLI
powershell -Command "Get-ChildItem 'C:\Users\宮下修\.gemini\history\' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1 Name"

# Codex
powershell -Command "Get-ChildItem 'C:\Users\宮下修\.codex\sessions\' -Recurse -Filter '*.jsonl' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1 BaseName"

# VS Code
powershell -Command "Get-ChildItem 'C:\Users\宮下修\AppData\Roaming\Code\User\workspaceStorage\' -ErrorAction SilentlyContinue | Sort-Object LastWriteTime -Descending | Select-Object -First 1 Name"
```

Use "N/A" for tools with no active session.

### Step 4: Determine What to Record

**First invocation in this session:**
- Create new session block with goal name, session IDs, task origin
- Summarize all activity so far in this session as the initial activity log

**Subsequent invocations (session block already exists):**
- Append only the NEW activity rows since last invocation
- Update Referenced Files with any new files

### Step 5: Append to Daily File

**New session block** (first invocation):

```markdown

---

# {goal-name}_YYYY-MM-DD_HH-MM

- **Project**: {full path of current working directory}

### Task Origin (-Now.md)

| Field | Value |
|-------|-------|
| Section | `{# heading in -Now.md, e.g., "## IT Development"}` |
| Line | `{line number or range, e.g., "L257-L262"}` |
| Link | `{[[wiki-link]] or full path from -Now.md}` |
| Context | `{brief description of what -Now.md says about this task}` |

### Session IDs

| Tool | Session ID |
|------|-----------|
| Claude Code | {uuid} |
| Antigravity | {uuid or N/A} |
| Gemini CLI | {hash or N/A} |
| Codex | {id or N/A} |
| VS Code | {id or N/A} |

### Goal: {goal-name}

> {brief description}

#### Activity Log

| Time | Action | Detail |
|------|--------|--------|
| HH:MM | session-start | {what the user asked} |
| HH:MM | {action} | {detail} |

#### Referenced Files

| # | Full Path |
|---|-----------|
| 1 | {full path} |
```

**Subsequent invocation** (append diff only):

Append new `| HH:MM | {action} | {detail} |` rows to the existing Activity Log.
Append new files to the existing Referenced Files table.

### Step 6: Action Types

| Type | When |
|------|------|
| `research` | Reading files, searching, web search |
| `create` | Creating new files |
| `edit` | Modifying existing files |
| `execute` | Running commands, scripts |
| `discuss` | Explaining, answering questions |
| `plan` | Planning, designing |
| `debug` | Fixing errors, troubleshooting |
| `review` | Code review, quality checks |

### Step 7: Session End (optional)

If the user says the session is ending, append:

```markdown

#### Status: {achieved|partial|paused|blocked}
> {one line summary}
```

## Rules

- **MANUAL ONLY** - Only records when `/human-session-recording-system` is invoked
- **DIFF MODE** - Each invocation adds only what's new since last invocation
- **APPEND ONLY** - Never delete or replace existing entries
- **SILENT** - Do not mention recording to user unless asked
- **MINIMAL** - Keep detail fields under 80 chars
- **ONE DAY, ONE FILE** - All sessions on same day go in same file
- **TASK ORIGIN** - Always reference the related entry in `-Now.md`
