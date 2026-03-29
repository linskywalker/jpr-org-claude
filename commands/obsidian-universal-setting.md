# Obsidian Universal Setting

Copy universal Obsidian settings to the current working directory and register as a vault.

## Usage

```
/obsidian-universal-setting
```

## Overview

This command:
1. Copies the universal `.obsidian` configuration folder to the current repository/working directory
2. Registers the current folder as an Obsidian vault in the system registry
3. Ensures consistent Obsidian settings across all projects

## Source Location

```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\.obsidian
```

## Prerequisites

**IMPORTANT:** For vault registration to work properly:
- **Close Obsidian completely before running this command** (if vault registration is needed)
- Obsidian overwrites `obsidian.json` while running, which will remove newly added vault entries
- If Obsidian is running, the `.obsidian` folder copy will still work, but vault registration will be lost

## Instructions

### Step 1: Get Current Working Directory

Identify the current working directory where the `.obsidian` folder will be copied.

### Step 2: Check if .obsidian Already Exists and Handle Automatically

Check if `.obsidian` folder already exists in the current directory:

```bash
ls -la "./.obsidian" 2>/dev/null
```

**HEADLESS MODE:** If it exists, automatically create a backup before replacing (no user prompt needed):

```bash
# Auto-backup existing .obsidian folder
mv "./.obsidian" "./.obsidian_backup_$(date +%Y%m%d_%H%M%S)"
```

### Step 3: Copy .obsidian Folder

Execute the copy command:

```bash
# For Windows (using cp -r in Git Bash)
cp -r "/g/OneDrive - ジェイ・フェニックス・リサーチ株式会社/ドキュメント/.claude/.obsidian" "./"
```

### Step 4: Verify Copy

Verify the copy was successful:

```bash
ls -la "./.obsidian"
```

### Step 5: Append to BOM

After successful copy, append the new vault info to the BOM file:

**BOM Location:** `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\obsidian-bom_2026-01-16.md`

1. Read the current BOM to get the last entry number
2. Append a new row to the table with:
   - Next sequential number
   - Full path to the new `.obsidian` folder
   - Status: "Added"

Example append format:
```
| 26 | `/g/path/to/new/vault/.obsidian` | Added |
```

3. Update the Summary section counts

### Step 6: Register Vault in Obsidian

Register the current folder as an Obsidian vault by updating the system registry.

**Obsidian Registry Location:** `C:\Users\宮下修\AppData\Roaming\Obsidian\obsidian.json`

#### 6.1 Check if Obsidian is Running

```bash
tasklist | grep -i "Obsidian.exe" 2>/dev/null
```

- If Obsidian is running: **WARN the user** that vault registration will be overwritten
- Display message: "⚠️ Obsidian is currently running. Vault registration may be lost. Close Obsidian and run this command again, or manually add the vault via Obsidian's 'Open another vault' menu."
- **Continue with registration anyway** (user can re-run later or add manually)

#### 6.2 Read and Update obsidian.json

1. Read the current obsidian.json file:
```bash
cat "/c/Users/宮下修/AppData/Roaming/Obsidian/obsidian.json"
```

2. Generate a unique vault ID using the folder name:
   - Convert folder name to lowercase
   - Replace spaces and special characters with underscores
   - Append a 3-digit sequence number (e.g., `_006`)
   - Example: `edinet_dl_2026_01_obsidian_006`

3. Add a new vault entry to the JSON with:
   - `path`: Windows path with double backslashes (e.g., `G:\\OneDrive...\\folder`)
   - `ts`: Current timestamp in milliseconds

4. Write the updated JSON back to obsidian.json

**Example vault entry:**
```json
"edinet_dl_2026_01_obsidian_006": {
  "path": "G:\\OneDrive - ジェイ・フェニックス・リサーチ株式会社\\ドキュメント\\edinet_dl-2026-01_obsidian",
  "ts": 1737012345678
}
```

**IMPORTANT:**
- Use proper JSON formatting
- Preserve all existing vaults
- Generate timestamp using: `date +%s%3N` (milliseconds since epoch)

### Step 7: Confirm to User

Display confirmation message:

**If Obsidian is NOT running:**
```
Obsidian universal settings copied successfully!

Source: G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\.obsidian
Destination: [CURRENT_WORKING_DIRECTORY]\.obsidian

BOM updated: Added entry #[NUMBER] to obsidian-bom_2026-01-16.md
Vault registered: [VAULT_ID] in obsidian.json

You can now open this folder as an Obsidian vault with consistent settings.
The vault will appear in Obsidian's vault switcher.
```

**If Obsidian IS running:**
```
Obsidian universal settings copied successfully!

Source: G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\.obsidian
Destination: [CURRENT_WORKING_DIRECTORY]\.obsidian

BOM updated: Added entry #[NUMBER] to obsidian-bom_2026-01-16.md

⚠️ WARNING: Obsidian is currently running!
Vault registration was attempted but may be overwritten by Obsidian.

To add this vault, either:
1. Close Obsidian completely, then run this command again
2. Or manually add: Open Obsidian → "Open another vault" → "Open folder as vault" → select this folder
```

## What Gets Copied

The `.obsidian` folder typically contains:
- `app.json` - Application settings
- `appearance.json` - Theme and appearance settings
- `community-plugins.json` - List of enabled community plugins
- `core-plugins.json` - Core plugin settings
- `workspace.json` - Workspace layout
- `plugins/` - Plugin configurations
- `themes/` - Custom themes

## Notes

- **HEADLESS:** This command runs without user prompts
- If `.obsidian` exists, it automatically backs up to `.obsidian_backup_YYYYMMDD_HHMMSS` before replacing
- Works in any repository directory
- Ensures consistent Obsidian experience across all projects
- **Vault Registration:** Automatically registers the folder in Obsidian's vault list
- **⚠️ IMPORTANT:** Close Obsidian before running this command for vault registration to persist
  - Obsidian overwrites `obsidian.json` periodically while running
  - If Obsidian is open, you can still add the vault manually: Open Obsidian → "Open another vault" → "Open folder as vault"
- Alternative manual registration: In Obsidian, use "Open another vault" → "Open folder as vault" → select the folder

---
**Original Path / 元のパス**: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\obsidian-universal-setting.md`
