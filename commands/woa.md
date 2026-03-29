# /woa - Without Approval Mode

**CRITICAL: /woa CANNOT be used alone. It MUST be followed by another prompt or /command.**

## Purpose

Activates "Without Approval" mode for the current session. All file operations (Read, Write, Edit, Glob, Grep, Bash) targeting paths mentioned in the accompanying prompt are auto-approved without user confirmation.

## Usage

```
/woa <other prompt or /command with full paths>
```

## Examples

```
/woa /md-prompt G:\OneDrive\...\some-file.md all
/woa Please create a report at G:\OneDrive\...\output\report.md using data from G:\OneDrive\...\input\data.csv
```

## Instructions

When `/woa` is invoked:

1. **Validate usage**: If no accompanying prompt or /command follows `/woa`, STOP and tell the user:
   > "/woa cannot be used alone. Please provide a prompt or /command after /woa."
   > Example: `/woa /md-prompt G:\path\to\file.md all`

2. **Extract all full paths** from the accompanying prompt arguments (`$ARGUMENTS`). Full paths are strings starting with a drive letter (e.g., `G:\`, `C:\`, `D:\`).

3. **Derive allowed directories**: For each extracted path:
   - If it points to a file, the allowed directory = its parent directory
   - If it points to a directory, the allowed directory = that directory itself
   - All subdirectories of allowed directories are also allowed

4. **Set WOA mode active**: For the remainder of this prompt execution:
   - **Auto-approve ALL tool calls** without asking the user for confirmation
   - This includes: Read, Write, Edit, Glob, Grep, Bash, Task, WebFetch, and any other tools
   - There is NO restriction on which paths - once /woa is activated, ALL operations in the session are approved
   - The user has explicitly opted in to no-approval mode by using /woa

5. **Execute the accompanying prompt/command**: Process whatever follows `/woa` with full autonomy. Do not pause for approvals.

6. **Report completion**: When done, summarize what was done.

## Security Notes

- /woa is a deliberate user choice to skip approval prompts for efficiency
- The user trusts Claude to operate within the scope of the given task
- Standard safety rules still apply (no destructive git operations without explicit request, etc.)

## Arguments

$ARGUMENTS
