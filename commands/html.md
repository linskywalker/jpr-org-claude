---
description: Display HTML with flexible preview modes - panel only, chrome only, or both
---

# HTML Preview Command

Unified command for HTML preview with three modes: editor panel only, Chrome browser only, or both simultaneously.

## Quick Usage

```bash
# Mode 1: Panel only (default) - Shows in VSCode editor
/html path/to/file.html

# Mode 2: Chrome only - Opens in browser
/html path/to/file.html --chrome

# Mode 3: Both - Panel + Chrome simultaneously
/html path/to/file.html --both
```

## Modes

### Mode 1: Panel Only (Default)

Shows HTML rendered in VSCode editor panel - perfect for quick edits without leaving the editor.

```bash
/html finance-report.html
/html finance-report.html --panel
```

**Features:**
- ✅ Stays in editor
- ✅ Side-by-side view
- ✅ Quick feedback
- ✅ Basic CSS/JS support
- ⚠️ Limited JavaScript

**Best for:**
- Quick HTML edits
- Template development
- Documentation review
- Simple layouts

### Mode 2: Chrome Only

Opens HTML in Chrome browser with full capabilities.

```bash
/html finance-report.html --chrome
/html finance-report.html --chrome --devtools
```

**Features:**
- ✅ Full JavaScript execution
- ✅ Chrome DevTools
- ✅ Responsive testing
- ✅ Network inspection
- ✅ Console debugging

**Best for:**
- Complex JavaScript apps
- Production testing
- Debugging with DevTools
- Performance profiling

### Mode 3: Both

Opens in both panel AND Chrome simultaneously - best of both worlds!

```bash
/html finance-report.html --both
/html finance-report.html --both --devtools
```

**Features:**
- ✅ Edit in VSCode with preview
- ✅ Debug in Chrome DevTools
- ✅ Compare rendering
- ✅ Maximum flexibility

**Best for:**
- Active development
- Cross-reference checking
- Debugging while editing
- Complex workflows

## All Options

```bash
/html <file.html> [options]

Options:
  --panel         Panel only (default)
  --chrome        Chrome only
  --both          Panel + Chrome
  --devtools      Open Chrome DevTools (with --chrome or --both)
  --watch         Auto-refresh on save
  --position      Panel position: beside|active|one|two|three
```

## Examples

### Example 1: Quick Template Edit
```bash
# Panel only for quick feedback
/html templates/email-newsletter.html
```

### Example 2: Complex Dashboard Development
```bash
# Both modes for comprehensive development
/html dashboard/performance-metrics.html --both --devtools
```

### Example 3: Production Testing
```bash
# Chrome only for real-world testing
/html reports/annual-analysis.html --chrome
```

### Example 4: Finance Report with Live Editing
```bash
# Panel with auto-refresh
/html finance-4925-haba_roic-wacc_2026-01-21.html --panel --watch
```

## Keyboard Shortcuts

Suggested VSCode keybindings:

```json
{
  "key": "ctrl+shift+h",
  "command": "html.previewPanel",
  "when": "editorLangId == html"
},
{
  "key": "ctrl+alt+h",
  "command": "html.previewChrome",
  "when": "editorLangId == html"
},
{
  "key": "ctrl+shift+alt+h",
  "command": "html.previewBoth",
  "when": "editorLangId == html"
}
```

## Comparison Table

| Feature | Panel Only | Chrome Only | Both |
|---------|-----------|-------------|------|
| Runs in VSCode | ✅ | ❌ | ✅ |
| Full JavaScript | ⚠️ Basic | ✅ | ✅ |
| DevTools | ❌ | ✅ | ✅ |
| Side-by-side editing | ✅ | ❌ | ✅ |
| No browser switch | ✅ | ❌ | ⚠️ Partial |
| Live refresh | ✅ | ❌ | ✅ Panel only |
| Best for | Quick edits | Production testing | Active development |

## Workflow Recommendations

### Iterative Development
```bash
1. Start with: /html file.html --panel
2. Make changes, save, see updates
3. When ready to test JS: /html file.html --both
4. Debug in Chrome, edit in VSCode
5. Final check: /html file.html --chrome
```

### Quick Fixes
```bash
1. Open: /html file.html
2. Edit in panel view
3. Save and verify
4. Done!
```

### Complex Features
```bash
1. Start with: /html file.html --both --devtools
2. Write code in VSCode (left)
3. See preview in panel (center)
4. Debug in Chrome (right)
5. Three-panel workflow!
```

## Tips

1. **Default is panel** - Just `/html file.html` opens in panel
2. **Add --chrome when needed** - For full browser capabilities
3. **Use --both for active development** - Best of both worlds
4. **Add --watch for live updates** - Auto-refresh on save
5. **Use --devtools for debugging** - Opens Chrome DevTools automatically

## Integration with Scripts

```bash
# Direct script usage
node scripts/html-unified.js file.html --panel
node scripts/html-unified.js file.html --chrome
node scripts/html-unified.js file.html --both --devtools
```

## See Also

- [HTML Preview Guide](../docs/html-preview-guide.md) - Comprehensive documentation
- `/build-fix` - Fix HTML validation errors
- `/code-review` - Review HTML best practices
