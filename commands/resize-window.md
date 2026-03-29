---
description: "Resize any window: /resize-window <anchor> [shape] [window_handle|app_name]"
---

# Resize Window - Universal Window Resizer

Resize any window to a grid-based size with anchor-corner positioning.

## Arguments: $ARGUMENTS

Parse the arguments as: `<anchor> [shape] [window_handle|app_name]`

| Argument | Required | Values | Default |
|----------|----------|--------|---------|
| anchor | Yes | `lt` (left-top), `rt` (right-top), `lb` (left-bottom), `rb` (right-bottom) | - |
| shape | No | `square` (1/16), `wide` (1/8 landscape), `tall` (1/8 portrait), `tall-8` (1/8 full-height strip), `wide-4` (1/4 full-width strip) | `square` |
| target | No | Integer window handle, OR app name (e.g. `chrome`, `slack`, `excel`) | see below |

## Target Resolution

When the 3rd argument is provided:
- **Integer** (e.g. `12345`) → use directly as window handle
- **Text** (e.g. `chrome`, `slack`) → look up the handle via: `(Get-Process -Name <name>).MainWindowHandle`

When the 3rd argument is **omitted**:
1. List all open windows by running:
   ```bash
   powershell.exe -NoProfile -Command "Get-Process | Where-Object { \$_.MainWindowHandle -ne 0 } | Select-Object ProcessName, MainWindowHandle, MainWindowTitle | Sort-Object ProcessName | Format-Table -AutoSize"
   ```
2. Present results as a clean markdown table: **App**, **Handle**, **Title**
3. Ask the user to pick a window (or confirm "foreground window")
4. Then execute the resize with the chosen handle

## Examples

- `/resize-window lt` - List windows, ask which to resize to 1/16 left-top
- `/resize-window rb wide` - List windows, ask which to resize to 1/8 landscape right-bottom
- `/resize-window rb wide chrome` - Resize Chrome to 1/8 landscape, right-bottom
- `/resize-window lt tall 12345` - Resize handle 12345 to 1/8 portrait, left-top
- `/resize-window lb tall-8` - List windows, ask which to resize to full-height strip left-bottom
- `/resize-window rt wide-4 slack` - Resize Slack to full-width strip, right-top

## Resize Execution

Build and run:

```bash
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\scripts\terminal-resize-anchor.ps1" -Anchor "<anchor>" -Shape "<shape>" -WindowHandle <handle>
```

Omit `-WindowHandle` if user chose "foreground window".

Report the before/after dimensions to the user.
