---
description: Preview HTML file in VSCode editor panel (side-by-side with code)
---

# HTML Preview Command

This command opens an HTML file in VSCode's built-in preview panel for side-by-side editing and preview.

## What This Command Does

1. **Open HTML preview** - Show rendered HTML in VSCode panel
2. **Side-by-side view** - Code on left, preview on right
3. **Live sync** - Preview updates when you save changes (depending on VSCode settings)

## When to Use

Use `/html-preview` when:
- Editing HTML and want immediate visual feedback
- Working on HTML templates or documentation
- Need quick preview without leaving editor
- Comparing code and output side-by-side
- Making incremental HTML/CSS changes

## How It Works

The command will:

1. **Identify the HTML file** to preview (from current file or prompt)
2. **Execute VSCode command** `vscode.open` with `beside` option
3. **Open in preview mode** using VSCode's built-in HTML renderer
4. **Arrange panels** for optimal side-by-side view

## Usage

```bash
# Preview current HTML file
/html-preview

# Preview specific file
/html-preview path/to/file.html

# Open to the side
/html-preview --beside
```

## VSCode Command

The underlying VSCode command used:
```javascript
// Simple preview
vscode.commands.executeCommand('vscode.open', fileUri);

// Preview to the side
vscode.commands.executeCommand('vscode.open', fileUri, vscode.ViewColumn.Beside);
```

## Limitations

- VSCode's HTML preview has limited JavaScript execution
- External resources may not load (depending on security settings)
- For full browser capabilities, use `/html-chrome` instead

## Examples

### Quick Documentation Preview
```bash
# Preview README or documentation HTML
/html-preview docs/api-reference.html
```

### Template Development
```bash
# Preview email template while editing
/html-preview templates/email-newsletter.html
```

## Tips

1. **For complex HTML**: Use `/html-chrome` for full browser rendering
2. **For simple HTML**: Use this command for quick feedback
3. **Combine with live server**: For advanced dev workflows, combine with Live Server extension

## See Also

- `/html-chrome` - Open in Chrome browser with full capabilities
- `/build-fix` - Fix HTML validation errors
