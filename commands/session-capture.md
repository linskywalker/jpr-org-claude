# /session-capture - Session Knowledge Capture

Capture learnings, commands, and documentation from the current session before closing.

## Usage
```
/session-capture
```

## Purpose

At the end of any productive session, this command helps you:
1. Identify reusable patterns from the work done
2. Create new slash commands from specific workflows
3. Document troubleshooting steps for future reference
4. Update CLAUDE.md files with new learnings

## Workflow

### Step 1: Analyze Current Session

Review the conversation history and identify:
- **New workflows created** - Multi-step processes that could be reused
- **Tools/scripts written** - Python scripts, shell commands, etc.
- **Problems solved** - Troubleshooting steps that others might need
- **Patterns discovered** - Reusable approaches or templates

### Step 2: Ask User What to Capture

Use AskUserQuestion to ask:

```
Based on this session, I can help you capture:

1. What type of artifact should I create?
   - [ ] New slash command (/command-name)
   - [ ] CLAUDE.md documentation update
   - [ ] Troubleshooting guide
   - [ ] Script/tool for reuse
   - [ ] Workflow template

2. What was the main accomplishment?
   (Free text describing what was done)

3. Where should I save it?
   - [ ] Global: ドキュメント\.claude\commands\
   - [ ] Project: Current project's .claude\
   - [ ] Both locations
```

### Step 3: Generate Artifacts

Based on user selection, create:

#### For New Slash Commands:
```markdown
# /[command-name] - [Brief Description]

[One-line description of what this command does]

## Usage
```
/[command-name]                    # Interactive mode
/[command-name] <args>             # Direct mode
```

## Variables

| Variable | Description | Default |
|----------|-------------|---------|
| `$VAR1` | Description | Required/Optional |

## Workflow

### Step 1: [First Step]
[Details]

### Step 2: [Second Step]
[Details]

## Examples

### Example 1: [Use Case]
```
/[command-name] [example args]
```

## Dependencies

- [Package/tool required]

## Notes

- [Important considerations]
```

#### For CLAUDE.md Updates:
Append new section to relevant CLAUDE.md:
```markdown
## [New Section Title]

### [Subsection]
[Content learned from session]
```

#### For Troubleshooting Guides:
```markdown
# [Problem Title] Troubleshooting Guide

## Symptoms
- [What went wrong]

## Root Cause
[Why it happened]

## Solution
1. [Step 1]
2. [Step 2]

## Prevention
[How to avoid in future]
```

### Step 4: Save and Confirm

1. Write the artifact to the specified location(s)
2. If creating a slash command, also copy to ranking/.claude/commands/ if relevant
3. Report what was created and where

## Auto-Detection Patterns

The command should automatically detect and suggest based on session content:

| Session Pattern | Suggested Artifact |
|-----------------|-------------------|
| Multiple file conversions | Conversion command |
| Repeated troubleshooting | Troubleshooting guide |
| New Python script created | Script + command wrapper |
| Complex multi-step task | Workflow command |
| Configuration changes | CLAUDE.md update |

## Example Session Captures

### Example 1: HTML to PPTX Conversion (This Session)
**Detected:** Python script for HTML→SVG→PPTX conversion
**Created:** `/html-to-pptx` command
**Saved to:** Both global and project .claude/commands/

### Example 2: Database Migration
**Detected:** Multi-step PostgreSQL migration process
**Created:** `/db-migrate` command + troubleshooting guide
**Saved to:** Project .claude/commands/

### Example 3: WSL Fix
**Detected:** WSL path resolution troubleshooting
**Created:** Troubleshooting guide in CLAUDE.md
**Saved to:** Global CLAUDE.md

## Integration

This command should be suggested (or auto-run) when:
- Session has been active for 30+ minutes
- Multiple tools/scripts were created
- User says "done", "finished", "that's all", etc.
- Complex problem was solved

## Reminder Text

When triggered, show:
```
Before closing this session, would you like to capture any learnings?

This session included:
- [List of main activities detected]

I can create:
- Slash commands for reusable workflows
- Documentation updates
- Troubleshooting guides
- Script templates

Would you like to capture anything? (Yes/No/Skip)
```
