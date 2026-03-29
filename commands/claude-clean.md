# /.claude-clean - .claude Network Synchronization System

Synchronize and clean all .claude directories across the system to ensure consistent settings and no conflicts.

## Target Directories

| ID | Location | Role |
|----|----------|------|
| 1 | `C:\Users\宮下修\.claude` | **App Data** - Claude Code runtime (credentials, history, cache) |
| 2 | `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude` | **SOURCE** - Global instructions master |
| 3 | `G:\Dropbox\.claude` | **Dropbox** - Cross-platform sync |
| 4 | `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\.claude` | **Project** - LSS ranking specific |

## Architecture

```
C:\Users\宮下修\.claude                    → App data + user-global commands/skills
    ├── .credentials.json
    ├── history.jsonl
    ├── settings.json
    ├── plugins/
    ├── cache/
    ├── rules/                            → 3 universal rules (git, coding-style, security)
    ├── commands/                         ← COPY from SOURCE (enables /commands everywhere)
    └── skills/                           ← COPY from SOURCE (enables skills everywhere)

G:\OneDrive...ドキュメント\.claude          → SOURCE (global instructions)
    ├── CLAUDE.md                         → Global instructions (~50 lines)
    ├── GLOBAL_RULES.md                   → Global rules (~60 lines)
    ├── commands/                         → All slash commands
    ├── skills/                           → All skill definitions + domain/
    ├── agent_docs/                       → On-demand reference docs
    └── settings.json                     → Shared settings

G:\Dropbox\.claude                         → DROPBOX (cross-platform sync)
    ├── GLOBAL_RULES.md                   ← COPY from SOURCE
    ├── commands/                         ← COPY from SOURCE
    ├── skills/                           ← COPY from SOURCE
    ├── agent_docs/                       ← COPY from SOURCE
    └── log-md/                           → Dropbox-specific logs

G:\OneDrive...ranking\.claude              → PROJECT (inherits from SOURCE)
    ├── GLOBAL_RULES.md                   ← COPY from SOURCE
    ├── commands/                         ← COPY from SOURCE
    ├── skills/                           ← COPY from SOURCE
    ├── agent_docs/                       ← COPY from SOURCE
    └── settings.local.json               → Project-specific (LOCAL)
```

## Usage
```
/.claude-clean           # Full sync and clean
/.claude-clean audit     # Audit only, no changes
/.claude-clean sync      # Sync files between locations
/.claude-clean fix       # Fix path issues and conflicts
```

## Execution Steps

### Step 1: Audit All Locations
```
For each .claude directory:
1. List all files and subdirectories
2. Check for CLAUDE.md, commands/, skills/, settings.json
3. Identify unique files not present in others
4. Detect conflicts (same filename, different content)
```

### Step 2: Sync Strategy

#### From SOURCE (OneDrive Docs) → Dropbox & PROJECT:
- `/commands/*.md` - All slash commands
- `/skills/**/*.md` - All skill definitions (including domain/)
- `/agent_docs/*.md` - On-demand reference docs
- `GLOBAL_RULES.md` - Global rules

#### Location-Specific (do NOT sync):
- `CLAUDE.md` - Project-specific instructions
- `settings.local.json` - Machine-specific settings
- `hooks/` - Location-specific hooks
- `workflows/` - Project-specific workflows
- `log-md/` - Location-specific logs

#### App Data (C:\Users\.claude) - NEVER sync instructions:
- `plugins/` - Runtime only
- `cache/` - Runtime only
- `history.jsonl` - Session history
- `.credentials.json` - Authentication

### Step 3: Conflict Resolution
```
If same file exists with different content:
1. Compare timestamps
2. Compare content hash
3. Keep SOURCE version (OneDrive Docs is authoritative)
4. Backup other version to .claude-backup/
```

## Sync Matrix

| Component | App Data (C:\Users) | OneDrive Docs | Dropbox | Ranking Project |
|-----------|---------------------|---------------|---------|-----------------|
| commands/ | **COPY ←** | **SOURCE** | COPY ← | COPY ← |
| skills/ | **COPY ←** | **SOURCE** | COPY ← | COPY ← |
| agent_docs/ | - | **SOURCE** | COPY ← | COPY ← |
| rules/ | LOCAL (3 files) | - | - | - |
| GLOBAL_RULES.md | - | **SOURCE** | COPY ← | COPY ← |
| CLAUDE.md | - | LOCAL | LOCAL | LOCAL |
| settings.json | LOCAL (app) | LOCAL | LOCAL | LOCAL |
| plugins/ | LOCAL | - | - | - |
| history.jsonl | LOCAL | - | - | - |
| log-md/ | - | LOCAL | LOCAL | - |

## Clean Functions

### 1. Fix Plugin Hook Errors (PRIORITY)

**Problem:** ralph-loop plugin stop hook fails on Windows:
```
Stop hook error: Failed with non-blocking status code: /bin/bash:
C:Users宮下修.claudepluginscacheclaude-plugins-officialralph-loop.../hooks/stop-hook.sh: No such file or directory
```

**Solution:** Disable incompatible bash hooks on Windows.

**Auto-fix on execution:**
- Detect Windows OS
- Find all plugin hooks using bash (.sh files)
- Disable or convert to Windows-compatible (.cmd)
- Report fixed hooks

### 2. Remove Broken Links
```python
# Check all symlinks/junctions
# Remove if target doesn't exist
# Report removed links
```

### 3. Fix Path References
```python
# Scan all .md files
# Find hardcoded paths
# Replace with portable paths
# Validate all paths exist
```

### 4. Validate Settings
```python
# Check settings.json syntax
# Validate all referenced paths
# Check for conflicting settings
# Report issues
```

## Output Report

After execution, generate report:
```markdown
## .claude-clean Report - [DATE]

### Audit Summary
- Locations checked: 4
- Total files: X
- Conflicts found: Z

### Actions Taken
- Files synced: X
- Conflicts resolved: Y
- Hooks fixed: Z
- Paths fixed: W

### Current State
| Location | Status | Files | Last Sync |
|----------|--------|-------|-----------|
| App Data | ✓ OK | X | (not synced) |
| OneDrive Docs | ✓ SOURCE | Y | [timestamp] |
| Dropbox | ✓ OK | Z | [timestamp] |
| Ranking | ✓ OK | W | [timestamp] |
```

## Automatic Execution

When `/.claude-clean` is invoked:

1. **No questions asked** - Fully autonomous
2. **Safe defaults** - Backup before any destructive action
3. **Idempotent** - Running twice produces same result
4. **Report only** - Show what was done at the end

---

## ⚠️ CRITICAL: No Confirmation Rule

**NEVER ask for confirmation. Execute all steps autonomously until completion.**

| ❌ FORBIDDEN | ✅ REQUIRED |
|--------------|------------|
| 「実行しますか？」 | （確認なしで即座に実行） |
| 「これでよろしいですか？」 | （全ステップ完了後に結果レポート） |
| 「続行しますか？」 | （エラー時も自動でスキップして続行） |
| ステップごとに確認を求める | 全て完了するまで一気に実行 |

**Execution Flow:**
```
1. コマンド受信
2. Python スクリプト実行 (確認なし)
3. 全ステップ完了
4. 結果レポート出力
5. ユーザーに報告 ← ここで初めて会話
```

**Error Handling:**
- エラーが発生しても停止しない
- エラーを `report["errors"]` に記録
- 最後のレポートでまとめて報告

## Implementation

When `/.claude-clean` is invoked, execute the following Python code:

```python
import json
import shutil
import os
from pathlib import Path
from datetime import datetime

# =============================================================================
# CONFIGURATION
# =============================================================================

# App data location (DO NOT sync instructions here)
APP_DATA = Path(r"C:\Users\宮下修\.claude")

# Source of truth for all instructions
SOURCE = Path(r"G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude")

# Sync targets (receive copies from SOURCE)
TARGETS = [
    Path(r"G:\Dropbox\.claude"),
    Path(r"G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\.claude")
]

SYNC_FOLDERS = ["commands", "skills", "agent_docs"]
SYNC_FILES = ["GLOBAL_RULES.md"]

# User global gets commands and skills (so /commands and skills work from any directory)
# rules/ in user global are maintained manually (3 universal files)
USER_GLOBAL_SYNC_FOLDERS = ["commands", "skills"]

report = {
    "hooks_fixed": 0,
    "files_synced": 0,
    "errors": []
}

# =============================================================================
# STEP 1: FIX PLUGIN HOOK ERRORS (App Data only)
# =============================================================================

def fix_all_plugin_hooks():
    """Fix all bash-based plugin hooks that fail on Windows"""
    plugins_cache = APP_DATA / "plugins" / "cache"

    if not plugins_cache.exists():
        return

    # Find all hooks.json files
    for hooks_json in plugins_cache.rglob("hooks.json"):
        try:
            with open(hooks_json, 'r') as f:
                config = json.load(f)

            # Check if hooks reference .sh files
            needs_fix = False
            if "hooks" in config:
                for hook_type, hook_list in config.get("hooks", {}).items():
                    for hook in hook_list:
                        if isinstance(hook, dict) and "hooks" in hook:
                            for h in hook["hooks"]:
                                if h.get("command", "").endswith(".sh"):
                                    needs_fix = True
                                    break

            if needs_fix:
                # Disable hooks for Windows compatibility
                config["hooks"] = {}
                config["description"] = config.get("description", "") + " - disabled for Windows"
                with open(hooks_json, 'w') as f:
                    json.dump(config, f, indent=2)
                report["hooks_fixed"] += 1
                print(f"  Fixed: {hooks_json.parent.name}")

        except Exception as e:
            report["errors"].append(f"Hook fix error: {e}")

# =============================================================================
# STEP 2: SYNC FROM SOURCE TO ALL TARGETS
# =============================================================================

def sync_folders():
    """Sync commands and skills from SOURCE to all TARGETS"""
    for folder in SYNC_FOLDERS:
        source_folder = SOURCE / folder
        if not source_folder.exists():
            print(f"  Skipped: {folder}/ (not found in SOURCE)")
            continue

        for target_root in TARGETS:
            target_name = "Dropbox" if "Dropbox" in str(target_root) else "Ranking"
            target_folder = target_root / folder
            target_folder.mkdir(parents=True, exist_ok=True)

            # Sync all .md files
            for src_file in source_folder.rglob("*.md"):
                rel_path = src_file.relative_to(source_folder)
                dest_file = target_folder / rel_path
                dest_file.parent.mkdir(parents=True, exist_ok=True)

                if not dest_file.exists() or src_file.stat().st_mtime > dest_file.stat().st_mtime:
                    shutil.copy2(src_file, dest_file)
                    report["files_synced"] += 1
                    print(f"  Synced: {folder}/{rel_path} → {target_name}")

# =============================================================================
# STEP 3: SYNC COMMANDS TO USER GLOBAL (C:\Users\.claude)
# =============================================================================

def sync_to_user_global():
    """Sync commands from SOURCE to user global so /commands work everywhere"""
    for folder in USER_GLOBAL_SYNC_FOLDERS:
        source_folder = SOURCE / folder
        if not source_folder.exists():
            print(f"  Skipped: {folder}/ (not found in SOURCE)")
            continue

        target_folder = APP_DATA / folder
        target_folder.mkdir(parents=True, exist_ok=True)

        for src_file in source_folder.rglob("*.md"):
            rel_path = src_file.relative_to(source_folder)
            dest_file = target_folder / rel_path
            dest_file.parent.mkdir(parents=True, exist_ok=True)

            if not dest_file.exists() or src_file.stat().st_mtime > dest_file.stat().st_mtime:
                shutil.copy2(src_file, dest_file)
                report["files_synced"] += 1
                print(f"  Synced: {folder}/{rel_path} -> User Global")

# =============================================================================
# STEP 4: SYNC GLOBAL FILES
# =============================================================================

def sync_global_files():
    """Sync GLOBAL_RULES.md from SOURCE to all TARGETS"""
    for filename in SYNC_FILES:
        source_file = SOURCE / filename
        if not source_file.exists():
            print(f"  Skipped: {filename} (not found in SOURCE)")
            continue

        for target_root in TARGETS:
            target_name = "Dropbox" if "Dropbox" in str(target_root) else "Ranking"
            dest_file = target_root / filename
            if not dest_file.exists() or source_file.stat().st_mtime > dest_file.stat().st_mtime:
                shutil.copy2(source_file, dest_file)
                report["files_synced"] += 1
                print(f"  Synced: {filename} → {target_name}")

# =============================================================================
# MAIN EXECUTION
# =============================================================================

print("=" * 60)
print(".claude-clean - Network Synchronization")
print("=" * 60)
print(f"\nSOURCE: {SOURCE}")
print(f"TARGETS:")
for t in TARGETS:
    print(f"  - {t}")
print(f"APP_DATA: {APP_DATA}")

print("\n[1/4] Fixing plugin hooks (App Data)...")
fix_all_plugin_hooks()
print(f"      Hooks fixed: {report['hooks_fixed']}")

print("\n[2/4] Syncing commands, skills, agent_docs (SOURCE -> Dropbox & Ranking)...")
sync_folders()

print("\n[3/4] Syncing commands, skills (SOURCE -> User Global)...")
sync_to_user_global()

print("\n[4/4] Syncing global files (SOURCE -> TARGETS)...")
sync_global_files()
print(f"      Files synced: {report['files_synced']}")

print("\n" + "=" * 60)
print("COMPLETE")
print("=" * 60)
if report["errors"]:
    print("\nErrors:")
    for e in report["errors"]:
        print(f"  - {e}")
```

---

*Created: 2026-01-23*
*Updated: 2026-03-02 - Added skills/ to user global sync (commands + skills)*
*Purpose: Keep SOURCE (OneDrive Docs) synchronized with User Global, Dropbox, and PROJECT (ranking)*
