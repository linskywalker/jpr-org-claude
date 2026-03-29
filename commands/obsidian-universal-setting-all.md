# Obsidian Universal Setting All

Apply universal Obsidian settings to ALL .obsidian folders listed in the BOM.

## Usage

```
/obsidian-universal-setting-all
```

## Overview

This command copies the universal `.obsidian` configuration folder to ALL Obsidian vaults listed in the BOM (Bill of Materials), ensuring consistent settings across all projects.

## Source & BOM Locations

- **Source:** `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\.obsidian`
- **BOM:** `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\obsidian-bom_2026-01-16.md`

## Instructions

### Step 1: Read BOM File

Read the BOM file to get all .obsidian folder paths:

```bash
cat "/g/OneDrive - ジェイ・フェニックス・リサーチ株式会社/ドキュメント/.claude/obsidian-bom_2026-01-16.md"
```

### Step 2: Confirm with User

Use AskUserQuestion to confirm:

**Question:** "This will overwrite ALL .obsidian folders listed in the BOM (24 folders). Proceed?"

**Options:**
- Yes (overwrite all)
- Cancel (do nothing)

### Step 3: Execute Batch Update

If confirmed, execute the following script:

```bash
SOURCE="/g/OneDrive - ジェイ・フェニックス・リサーチ株式会社/ドキュメント/.claude/.obsidian"

# Extract all paths from BOM (excluding Master source)
# For each folder in BOM that is not the Master:
#   rm -rf "$folder" && cp -r "$SOURCE" "$(dirname $folder)/"

# Report success/failure count
```

### Step 4: Update BOM

Update the BOM file with new timestamp showing last sync date.

### Step 5: Report Results

Display summary:
- Number of folders updated
- Any failures
- Last sync timestamp

## Notes

- Skips the Master source folder (never overwrites itself)
- Updates existing folders only (does not create new vaults)
- Use `/obsidian-universal-setting` to add new individual vaults

---
**Original Path / 元のパス**: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\obsidian-universal-setting-all.md`
