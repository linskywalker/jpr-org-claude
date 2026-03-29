# /cd-relpath-generator - Relative Path CD Command Generator

Generate a one-line `cd` command using relative paths to navigate between two directories.

## Purpose

Automatically calculate the relative path between:
- **Source**: Current working directory OR a specified full path
- **Target**: A destination full path

Output a ready-to-use `cd` command with relative path notation (`..`, `..\..`, etc.)

## Workflow

### Step 1: Get Source Directory
Ask user: "Use current working directory or specify a full path?"

Options:
1. **Use current directory** - Use the current `cd` (working directory)
2. **Specify full path** - User provides source path manually

### Step 2: Get Target Directory
Ask user: "What is the target directory full path?"

User provides the destination path (e.g., `G:\OneDrive\...\target_folder`)

### Step 3: Calculate Relative Path

**Algorithm:**
1. Split both paths by `\` (Windows) or `/` (Unix)
2. Find common ancestor (longest matching prefix)
3. Count levels to go UP from source (`..` count)
4. Append remaining path to go DOWN to target

**Example Calculation:**
```
Source: G:\OneDrive\Documents\ProjectA\SubFolder1\Deep
Target: G:\OneDrive\Documents\ProjectB\Data

Common: G:\OneDrive\Documents
Up from source: 3 levels (ProjectA\SubFolder1\Deep) → ..\..\..
Down to target: ProjectB\Data

Result: ..\..\..\ProjectB\Data
```

### Step 4: Output Result

Generate and display:

```
cd [relative_path]
```

**Output Format:**
```markdown
---
## Relative Path CD Command

**Source:** [source_path]
**Target:** [target_path]

**Generated Command:**
```
cd [calculated_relative_path]
```

**Breakdown:**
- Go UP: [X] levels (`..` × [X])
- Go DOWN: [remaining_path]

**Copy-paste ready:**
`cd [calculated_relative_path]`
---
```

## Examples

### Example 1: Simple navigation
```
Source: G:\OneDrive\Documents\A\B\C
Target: G:\OneDrive\Documents\A\X\Y

Result: cd ..\..\X\Y
```

### Example 2: Deep to shallow
```
Source: G:\OneDrive\Documents\Project\src\components\ui\buttons
Target: G:\OneDrive\Documents\Project

Result: cd ..\..\..\..
```

### Example 3: Cross-branch navigation
```
Source: G:\OneDrive\Documents\learning\cd-related_command
Target: G:\OneDrive\Documents\windows_setting\00.overview\md\master

Result: cd ..\windows_setting\00.overview\md\master
```

## Interactive Mode

When invoked without arguments, ask questions using AskUserQuestion:

```
Question 1: "Source directory - use current working directory or specify path?"
Options:
  - "Use current directory (Recommended)"
  - "Specify full path manually"

Question 2: "Enter the TARGET directory full path:"
(Free text input for destination path)
```

## Edge Cases

| Scenario | Handling |
|----------|----------|
| Same directory | Output: `echo "Already in target directory"` |
| Invalid path | Ask user to re-enter valid path |
| Different drives | Output: Absolute path required (relative not possible) |
| Unix vs Windows | Detect OS and use appropriate separator |

## Notes

- Windows uses `\` (backslash)
- Unix/Mac uses `/` (forward slash)
- The command auto-detects based on input path format
- Output is copy-paste ready for terminal use
