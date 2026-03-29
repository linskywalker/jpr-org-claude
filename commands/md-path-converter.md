# /md-path-converter - Windows to Mac Path Converter for MD Files

Convert all Windows absolute paths in a Markdown file to Mac absolute paths AND relative paths, saving the result as a new file.

## Purpose

Read a Markdown file and create a new version where:
- All Windows absolute paths (`G:\...`, `C:\...`) are converted to:
  1. **Mac absolute path** (`/Users/.../...`)
  2. **Relative path** from the MD file's location

Output: `[original-name]_mac-relpath.md` in the same folder as the original.

## Workflow

### Step 1: Get Source MD File
Ask user: "What is the full path of the MD file to convert?"

User provides the full path (e.g., `G:\OneDrive\...\document.md`)

### Step 2: Read and Analyze the MD File
1. Read the entire content of the MD file
2. Extract the MD file's directory location (this becomes the "source" for relative path calculation)
3. Identify all Windows absolute paths in the content

**Path Detection Patterns:**
```regex
[A-Z]:\\[^\s\`\"\'\)\]]+
```
Matches: `G:\OneDrive\Documents\file.txt`, `C:\Users\name\data`, etc.

### Step 3: Convert Each Path

For each detected Windows path, generate two versions:

#### 3a. Windows to Mac Absolute Path Conversion

**Mapping Rules:**
| Windows Pattern | Mac Equivalent |
|-----------------|----------------|
| `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\` | `/Users/[username]/Library/CloudStorage/OneDrive-ジェイ・フェニックス・リサーチ株式会社/ドキュメント/` |
| `C:\Users\[username]\` | `/Users/[username]/` |
| `D:\` | `/Volumes/D/` |
| `\` (backslash) | `/` (forward slash) |

**Default Mac username:** Ask user or use `$USER`

#### 3b. Calculate Relative Path (Reusing cd-relpath-generator Algorithm)

**Algorithm (from cd-relpath-generator.md):**
1. Split both paths by `\` (Windows) or `/` (Unix)
2. Find common ancestor (longest matching prefix)
3. Count levels to go UP from MD file location (`..` count)
4. Append remaining path to go DOWN to target

**Example:**
```
MD file location: G:\OneDrive\Documents\learning\notes
Target path in MD: G:\OneDrive\Documents\projects\data\file.csv

Common: G:\OneDrive\Documents
Up from MD: 2 levels → ../..
Down to target: projects/data/file.csv

Relative: ../../projects/data/file.csv
```

### Step 4: Replace in Content

For each Windows path found, replace with formatted output:

**Format Options:**

**Option A - Inline replacement:**
```markdown
Original: G:\OneDrive\Documents\file.txt
Replaced: /Users/username/.../file.txt (relative: ../../file.txt)
```

**Option B - Table format (at end of file):**
```markdown
## Path Conversion Table

| Original (Windows) | Mac Absolute | Relative |
|--------------------|--------------|----------|
| `G:\...\file.txt` | `/Users/.../file.txt` | `../../file.txt` |
```

### Step 5: Save New File

**Output filename:** `[original-name]_mac-relpath.md`

**Location:** Same folder as the original MD file

**Example:**
```
Original: G:\OneDrive\...\document.md
Output:   G:\OneDrive\...\document_mac-relpath.md
```

## Output Format

The new MD file contains:
1. Original content with paths annotated/replaced
2. Path conversion summary table at the end

```markdown
[Original content with converted paths]

---

## Path Conversion Summary

**Source MD Location:** [original MD path]
**Mac Username Used:** [username]
**Conversion Date:** [YYYY-MM-DD]

### Converted Paths

| # | Original (Windows) | Mac Absolute | Relative from MD |
|---|--------------------|--------------|--------------------|
| 1 | `G:\...\file1.txt` | `/Users/.../file1.txt` | `../file1.txt` |
| 2 | `C:\...\data.csv` | `/Users/.../data.csv` | `../../data.csv` |

---
```

## Interactive Mode

When invoked without arguments:

```
Question 1: "What is the full path of the MD file to convert?"

Question 2: "What is your Mac username? (for path conversion)"
Options:
  - "Use default: miyashita" (Recommended)
  - "Specify different username"

Question 3: "How should paths be displayed in the output?"
Options:
  - "Inline annotation (path → mac | relative)"
  - "Table at end of file"
  - "Replace with relative paths only"
```

## Examples

### Example 1: Simple conversion
**Input MD content:**
```markdown
See the data at G:\OneDrive\Documents\data\report.xlsx
```

**Output (inline):**
```markdown
See the data at /Users/miyashita/.../data/report.xlsx (relative: ../data/report.xlsx)
```

### Example 2: Multiple paths
**Input:** `notes.md` in `G:\OneDrive\Documents\learning\`
```markdown
# My Notes
- Config: G:\OneDrive\Documents\config\settings.json
- Data: G:\OneDrive\Documents\data\input.csv
- Script: C:\Users\宮下修\scripts\run.py
```

**Output:** `notes_mac-relpath.md`
```markdown
# My Notes
- Config: ../config/settings.json
- Data: ../data/input.csv
- Script: /Users/miyashita/scripts/run.py (no common path - absolute only)

---
## Path Conversion Summary
[table with all conversions]
```

## Edge Cases

| Scenario | Handling |
|----------|----------|
| No common ancestor | Use Mac absolute path only, note "no relative path available" |
| Path doesn't exist | Convert anyway, add warning comment |
| URL (http://) | Skip - not a file path |
| UNC path (\\server\) | Convert to `/Volumes/server/...` |
| Already relative | Skip - already portable |

## Dependencies

This command reuses the relative path algorithm from:
`/cd-relpath-generator` (cd-relpath-generator.md)

## Notes

- Windows `\` → Mac `/`
- Drive letters are mapped to Mac equivalents
- OneDrive paths have special mapping for cloud storage location
- Japanese characters in paths are preserved
- Output file uses UTF-8 encoding
