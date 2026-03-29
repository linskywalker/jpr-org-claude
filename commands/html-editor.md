---
description: Render HTML directly in VSCode editor panel with live preview
---

# HTML Editor Preview Command

This command renders HTML directly in the VSCode editor panel, showing the visual output side-by-side with your code.

## What This Command Does

1. **Open HTML in editor** - Render HTML visually in VSCode
2. **Side-by-side view** - Code on left, rendered preview on right
3. **Live updates** - Preview refreshes as you save
4. **Integrated experience** - No need to switch to browser

## When to Use

Use `/html-editor` when:
- Editing HTML and want immediate visual feedback
- Working on layouts, styling, or content
- Need to see changes without leaving VSCode
- Prefer integrated workflow over browser switching
- Testing simple HTML/CSS without complex JavaScript

## How It Works

The command will:

1. **Read the HTML file** from current editor or specified path
2. **Create VSCode webview panel** with rendered HTML
3. **Position side-by-side** with source code
4. **Enable live refresh** on file save (optional)

## Usage

```bash
# Preview current HTML file
/html-editor

# Preview specific file
/html-editor path/to/file.html

# With auto-refresh on save
/html-editor path/to/file.html --watch

# Open in specific position
/html-editor path/to/file.html --position beside
```

## Features

✅ **Visual rendering** in editor panel
✅ **Side-by-side editing** - see code and output together
✅ **Live refresh** - updates when you save (with --watch)
✅ **Full CSS support** - all styles render correctly
✅ **Basic JavaScript** - simple scripts work
✅ **No browser needed** - everything in VSCode
✅ **Syntax highlighting** - code remains editable

## Comparison

| Feature | /html-editor | /html-chrome | /html-preview |
|---------|-------------|--------------|---------------|
| Runs in VSCode | ✅ | ❌ | ✅ |
| Visual rendering | ✅ | ✅ | ⚠️ Limited |
| Side-by-side | ✅ | ❌ | ✅ |
| Full JavaScript | ⚠️ Basic | ✅ | ❌ |
| DevTools | ❌ | ✅ | ❌ |
| Live refresh | ✅ | ❌ | ✅ |
| No browser switch | ✅ | ❌ | ✅ |

## Examples

### Finance Report Editing
```bash
# Edit and preview ROIC/WACC analysis side-by-side
/html-editor finance-4925-haba_roic-wacc-glossary-page1_2026-01-21_v-latest.html --watch
```

### Template Development
```bash
# Develop email template with live preview
/html-editor templates/newsletter-2026-01.html --watch
```

### Documentation Writing
```bash
# Edit docs with instant visual feedback
/html-editor docs/user-guide.html --position beside
```

## Implementation Options

### Option 1: VSCode Webview (Recommended)
Uses VSCode's built-in webview API to render HTML with full styling support.

### Option 2: Live Server Integration
Spawns a local server and opens preview in embedded browser.

### Option 3: HTML Preview Extension
Leverages existing VSCode HTML preview extensions if installed.

## Tips

1. **For complex JavaScript**: Still use `/html-chrome` with DevTools
2. **For quick edits**: Use `/html-editor` with `--watch` flag
3. **For presentations**: Use `/html-chrome` for full-screen viewing
4. **For debugging**: Use `/html-chrome --devtools` for console access

## Keyboard Shortcuts

Suggested VSCode keybindings:

```json
{
  "key": "ctrl+shift+h",
  "command": "html-editor.preview",
  "when": "editorLangId == html"
}
```

## See Also

- `/html-chrome` - Full browser preview with DevTools
- `/html-preview` - Basic VSCode preview
- [HTML Preview Guide](../docs/html-preview-guide.md) - Complete documentation
