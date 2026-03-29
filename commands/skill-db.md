# Skill Database Creator

Create a new skill and save it to both the current directory and the global skill-db.

## Usage

```
/skill-db [skill-name] [description]
```

Example: `/skill-db word-com-handler "Access open Word files via COM automation"`

## What This Command Does

1. Creates a new subfolder with the skill name in the **current working directory**
2. Creates the same subfolder in the **global skill-db**:
   `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\obsidian\obsidian_db\obsidian_md_only\IT_tool\cli\claude_CLI\Claude-Docs\esc.claude-setting\skill-db\`
3. Generates a skill documentation markdown file with:
   - Overview and purpose
   - Prerequisites (pip packages, etc.)
   - Core functions with code examples
   - Complete example script
   - Common use cases
   - Error handling patterns

## Instructions for Claude

When this command is invoked:

### Step 1: Parse Arguments
- Extract `skill-name` (required) - Use kebab-case (e.g., `word-com-handler`)
- Extract `description` (optional) - Brief description of the skill

If no arguments provided, ask user:
- What should the skill be named?
- What does this skill do?

### Step 2: Analyze Context
Look at the recent conversation to understand:
- What tool/script was created
- What problem it solves
- Key code patterns used
- Dependencies required

### Step 3: Create Folder Structure

**Location 1 - Current Directory:**
```
{current_working_directory}/{skill-name}/
├── {skill-name}.md           # Skill documentation
└── {skill-name}_example.py   # Example script (if applicable)
```

**Location 2 - Global skill-db:**
```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\obsidian\obsidian_db\obsidian_md_only\IT_tool\cli\claude_CLI\Claude-Docs\esc.claude-setting\skill-db\{skill-name}/
├── {skill-name}.md
└── {skill-name}_example.py
```

### Step 4: Generate Skill Documentation

Create `{skill-name}.md` with this structure:

```markdown
# {Skill Name} Skill

{Brief description of what this skill does}

## Overview

{Detailed explanation of the skill's purpose and capabilities}

## Prerequisites

```bash
pip install {required-packages}
```

## Core Functions

### 1. {Function Name}

```python
{Code example}
```

### 2. {Function Name}

```python
{Code example}
```

## Complete Example Script

```python
{Full working example}
```

## Key Features

| Feature | Description |
|---------|-------------|
| {Feature 1} | {Description} |
| {Feature 2} | {Description} |

## Common Use Cases

1. **{Use Case 1}** - {Description}
2. **{Use Case 2}** - {Description}

## Error Handling

```python
{Error handling patterns}
```

## Related Skills

- {related-skill-1}
- {related-skill-2}
```

### Step 5: Copy Example Script
If there's a Python script in the conversation that implements this skill:
- Copy it to both locations as `{skill-name}_example.py`

### Step 6: Confirm Creation
Report to user:
```
Skill "{skill-name}" created successfully!

Locations:
1. {current_dir}/{skill-name}/
2. skill-db/{skill-name}/

Files created:
- {skill-name}.md
- {skill-name}_example.py
```

## Global Skill-db Path

```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\obsidian\obsidian_db\obsidian_md_only\IT_tool\cli\claude_CLI\Claude-Docs\esc.claude-setting\skill-db\
```

## Notes

- Always use kebab-case for folder and file names
- Include Japanese comments in code when appropriate
- Ensure all code examples are complete and runnable
- Link to related skills when applicable


---
**Original Path / 元のパス**: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\skill-db.md`
