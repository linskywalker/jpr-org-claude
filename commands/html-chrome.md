---
description: Open HTML file in Chrome browser for live preview
---

# HTML Chrome Command

This command opens an HTML file in Chrome browser for live preview and testing.

## What This Command Does

1. **Locate HTML file** - Find the HTML file to open
2. **Launch Chrome** - Open the file in Chrome browser
3. **Live Preview** - View the rendered HTML with full browser capabilities

## When to Use

Use `/html-chrome` when:
- Testing HTML presentations or reports
- Viewing complex HTML layouts with JavaScript
- Debugging HTML/CSS/JavaScript in browser DevTools
- Testing responsive designs at different viewport sizes
- Previewing HTML before deployment

## How It Works

The command will:

1. **Identify the HTML file** to open (from current file, selection, or prompt)
2. **Resolve the file path** to absolute path
3. **Launch Chrome** with the HTML file
4. **Open DevTools** (optional) for debugging

## Usage

```bash
# Open current HTML file
/html-chrome

# Open specific file
/html-chrome path/to/file.html

# With DevTools open
/html-chrome --devtools
```

## Requirements

- Chrome browser installed at standard location
- HTML file must exist on local filesystem

## Platform Support

- **Windows**: `start chrome "file:///path/to/file.html"`
- **macOS**: `open -a "Google Chrome" "file:///path/to/file.html"`
- **Linux**: `google-chrome "file:///path/to/file.html"`

## Examples

### Finance Report Preview
```bash
# Preview ROIC/WACC analysis HTML
/html-chrome finance-4925-haba_roic-wacc-glossary-page1_2026-01-21_v-latest.html
```

### With Auto-Reload
For development workflow with file watching:
```bash
# Use with live-server or similar tools
# This command just opens Chrome once
/html-chrome index.html
```

## See Also

- `/html-preview` - Preview in VSCode built-in panel
- `/build-fix` - Fix HTML/CSS validation errors
