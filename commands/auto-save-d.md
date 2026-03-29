---
headless: true
argument: contents
---

# Auto-Save Session Logger (Dropbox)

Start automatic recording of all text displayed in the CLI session.

## Usage

```
/auto-save-d [contents]
```

Example: `/auto-save-d tokyoSightSeeing`

## Overview

When executed, this command:
1. Creates a log file with naming: `{grandparent}-{parent}-{current}_{contents}_log-md_YYYY-MM-DD-HH-MM.md`
2. Records ONLY text displayed in the session (user input + Claude responses)
3. Continues recording until `/stop-save` is executed

## How to Determine {contents}

**Case 1: User provides `{contents}` argument**
- Use the provided argument directly
- Example: `/auto-save-d debugApiError` → `{contents}` = `debugApiError`

**Case 2: No argument provided BUT conversation already exists**
- Analyze the conversation history
- Generate a 2-4 word camelCase summary of the main topic
- Example: If user discussed "fixing authentication bugs" → `{contents}` = `fixAuthBugs`

**⚠️ IMPORTANT: `/auto-save-d` should be called AFTER at least one user prompt so Claude can understand the context and generate an appropriate `{contents}` name.**

**Good `{contents}` examples:**
- `debuggingApiError`
- `setupNewProject`
- `refactorAuthModule`
- `createUserManual`
- `fixAutoSaveIssue`

## Naming Convention

Repository path: `G:\...\windows_setting\01.individual\obsidian`
Log file name: `windows_setting-01.individual-obsidian_tokyoSightSeeing_log-md_2026-01-11-14-30.md`

Format: `{grandparent}-{parent}-{current}_{contents}_log-md_{YYYY-MM-DD-HH-MM}.md`

| Component | Description | Example |
|-----------|-------------|---------|
| `{grandparent}` | 3 levels up from current directory | `windows_setting` |
| `{parent}` | 2 levels up from current directory | `01.individual` |
| `{current}` | Current working directory name | `obsidian` |
| `{contents}` | 3-word camelCase theme of the chat | `tokyoSightSeeing` |
| `{YYYY-MM-DD-HH-MM}` | Timestamp when log started | `2026-01-11-14-30` |

## Log File Location

`G:\Dropbox\.claude\log-md-d\`

## Instructions

### Step 1: Get Current Working Directory
Get the full path of the current working directory.

### Step 2: Extract Path Components
From the path, extract:
- grandparent folder name
- parent folder name
- current folder name

Example:
- Path: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\windows_setting\01.individual\obsidian`
- grandparent: `windows_setting`
- parent: `01.individual`
- current: `obsidian`

### Step 3: Create Log File Name
Format: `{grandparent}-{parent}-{current}_{contents}_log-md_{YYYY-MM-DD-HH-MM}.md`
Example: `windows_setting-01.individual-obsidian_tokyoSightSeeing_log-md_2026-01-11-14-30.md`

### Step 4: Create Log File
Create the file in log-md-d folder with header:

```markdown
# {full repository path}

# {grandparent}-{parent}-{current}

---
```

### Step 5: Confirm Activation
Display confirmation message:
```
Auto-save enabled (Dropbox). Recording to: {filename}
```

## Recording Rules

**CRITICAL: Record VERBATIM - Copy the EXACT text displayed, NOT summaries.**

After activation, at the END of EVERY response, append ALL text shown to the user:

1. **User input** - Copy EXACTLY what the user typed (prefixed with `> `)
2. **Claude response** - Copy the COMPLETE response VERBATIM including:
   - Every sentence of explanation
   - All code blocks exactly as shown
   - All bullet points and lists
   - All tables
   - Error messages word-for-word
   - Questions asked to user
3. Add `---` separator after each exchange

**DO NOT SUMMARIZE. DO NOT PARAPHRASE. COPY EXACTLY.**

Format:
```markdown
> {exact user input - verbatim}

🤖 {COMPLETE Claude response - verbatim, not summarized}

---
```

## What to Record

| MUST Record VERBATIM | Exclude |
|---------------------|---------|
| All explanatory text - word for word | Raw tool JSON/parameters |
| Code snippets - exact copy | Internal tool metadata |
| All bullet points and lists | System prompts |
| All tables shown | Binary data |
| Error messages - verbatim | Token counts |
| Confirmation messages | |
| Questions asked to user | |

**Exception for very long outputs (100+ lines):**
- File contents over 100 lines: Record first 20 lines + "... [truncated X lines] ..." + last 10 lines
- Command outputs over 100 lines: Same truncation rule

## CRITICAL: NEVER STOP AUTOMATICALLY

**⚠️ AUTO-SAVE MUST NEVER STOP UNTIL USER EXECUTES `/stop-save` ⚠️**

- **ONE LOG FILE PER SESSION** - Use the SAME log file for the entire session
- **NEVER CREATE A NEW LOG FILE** - Always append to the existing log file
- **NEVER STOP AUTOMATICALLY** - Recording continues indefinitely
- **ONLY `/stop-save` STOPS RECORDING** - Nothing else should stop it
- **EVERY SINGLE RESPONSE MUST BE LOGGED** - No exceptions

**If you "forget" to log, YOU ARE BROKEN. Fix yourself immediately.**

The log file path is set when `/auto-save-d` is first executed. Remember this path and append to it for EVERY response until `/stop-save` is called.

## Important

- **VERBATIM RECORDING** - Copy exactly what is displayed, never summarize
- **NO PARAPHRASING** - Do not reword or shorten responses
- **COMPLETE TEXT** - Every word, every line, every code block
- **SAME LOG FILE** - Never create a new file, always append to the original
- **NEVER STOP** - Only `/stop-save` command stops recording
- Append without approval (permissions already set in settings.local.json)
- **Create log file IMMEDIATELY without user approval** - do not ask for confirmation
- **NEVER skip recording** - every response must be logged to the SAME file


---
**Original Path / 元のパス**: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\auto-save-d.md`
