# /claude-sync - Cross-Platform .claude Settings Synchronization

Synchronize all .claude command settings across all 5 locations on both Mac and Windows.

## What This Does

1. Detects your operating system (Windows or Mac)
2. Copies ALL commands from global `~/.claude/commands/` to all project locations
3. Ensures all 5 .claude directories have identical settings

## Locations Synced

| # | Location | Description |
|---|----------|-------------|
| 1 | `~/.claude/commands/` | Global (source of truth) |
| 2 | `OneDrive/ドキュメント/.claude/commands/` | OneDrive root |
| 3 | `OneDrive/.../LSS/ranking/.claude/commands/` | LSS project |
| 4 | `Dropbox/.claude/commands/` | Dropbox root |
| 5 | `Dropbox/JPR_共有作業/.claude/commands/` | JPR shared |

## Execution

When you run `/claude-sync`, execute the appropriate script:

### Windows (PowerShell)

```powershell
$global = "$env:USERPROFILE\.claude\commands"
$targets = @(
    "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands",
    "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\.claude\commands",
    "G:\Dropbox\.claude\commands",
    "G:\Dropbox\JPR_共有作業\.claude\commands"
)

Write-Host "=== Claude Sync (Windows) ===" -ForegroundColor Cyan
foreach ($target in $targets) {
    if (!(Test-Path $target)) { New-Item -ItemType Directory -Path $target -Force | Out-Null }
    Copy-Item -Path "$global\*.md" -Destination $target -Force
    Write-Host "Synced: $target" -ForegroundColor Green
}
Write-Host "=== Done ===" -ForegroundColor Cyan
```

### Mac/Linux (Bash)

```bash
GLOBAL="$HOME/.claude/commands"
TARGETS=(
    "$HOME/Library/CloudStorage/OneDrive-ジェイ・フェニックス・リサーチ株式会社/ドキュメント/.claude/commands"
    "$HOME/Library/CloudStorage/OneDrive-ジェイ・フェニックス・リサーチ株式会社/ドキュメント/4000_営業資料/LSS/ranking/.claude/commands"
    "$HOME/Dropbox/.claude/commands"
    "$HOME/Dropbox/JPR_共有作業/.claude/commands"
)

echo "=== Claude Sync (Mac) ==="
for target in "${TARGETS[@]}"; do
    mkdir -p "$target"
    cp "$GLOBAL"/*.md "$target/" 2>/dev/null && echo "Synced: $target"
done
echo "=== Done ==="
```

## AI Instructions

When this command is invoked:

1. **Detect OS**: Check if running on Windows or Mac
2. **Run the appropriate script** above
3. **Report results**: Show how many commands were synced to each location
4. **Verify**: Confirm all 5 locations have the same number of .md files

## Related Commands

- `/claude-clean` - Full .claude settings management
- `/suggest-command` - Find the right command
