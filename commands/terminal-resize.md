---
description: Resize standalone terminal window to 1/16 of screen (4x4 grid)
---

# Terminal Resize Command

Resize the current standalone terminal window to 1/16 of the screen size.

## Usage

```
/terminal-resize              # Default: 1/16 screen, top-left corner
/terminal-resize bottom-right  # 1/16 screen, bottom-right corner
/terminal-resize center        # 1/16 screen, centered
```

## Position Options

| Position | Description |
|----------|-------------|
| `top-left` | Top-left corner (default) |
| `top-right` | Top-right corner |
| `bottom-left` | Bottom-left corner |
| `bottom-right` | Bottom-right corner |
| `center` | Center of screen |

## Instructions

When the user invokes `/terminal-resize`, execute the PowerShell resize script.

### Step 1: Run the resize script

Parse the user's position argument from `$ARGUMENTS` (default: `top-left`).

Run via Bash:

```bash
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\scripts\terminal-resize.ps1" -Position "<position>"
```

Replace `<position>` with the argument provided by the user, or `top-left` if none given.

### Step 2: Report result

After executing, report to the user:
- Screen work area detected
- Window size applied (width x height in pixels)
- Position placed

## How It Works

- PowerShell script at: `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\scripts\terminal-resize.ps1`
- Uses Windows `user32.dll` API (`GetForegroundWindow` + `MoveWindow`)
- Uses `Screen.WorkingArea` to exclude the taskbar
- 4x4 grid = each cell is 25% width x 25% height = 1/16 of screen

## Requirements

- Windows OS
- Standalone terminal window (not embedded in VS Code integrated terminal)
- PowerShell available

## Notes

- If running inside VS Code's integrated terminal, the entire VS Code window gets resized (not recommended)
- The command targets the **foreground window** at execution time
- Taskbar area is excluded from the grid calculation
