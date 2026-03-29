# /word-style-analyzer - Word Document Style Analyzer

Analyze the style structure of an open Microsoft Word document using win32com.

## Usage
```
/word-style-analyzer                    # Analyze currently active Word document
/word-style-analyzer <output_path>      # Save analysis to specified markdown file
```

## Instructions

When user invokes this command with: `$ARGUMENTS`

### Step 0: Check for output path (optional)
If `$ARGUMENTS` contains a file path, use it as the output location for the analysis report.
If empty, display results in the conversation only.

### Step 1: Connect to Open Word Application

Create and execute a Python script using win32com to connect to the active Word document:

```python
# -*- coding: utf-8 -*-
import win32com.client
import sys

sys.stdout.reconfigure(encoding='utf-8')

word = win32com.client.GetActiveObject('Word.Application')
doc = word.ActiveDocument

print(f'Document: {doc.Name}')
print(f'Path: {doc.FullName}')
```

### Step 2: Extract Style Information

Analyze all paragraphs in the document to identify:
1. **Unique styles used** - List all style names
2. **Style properties** - Font name, size, bold/italic status
3. **Usage count** - How many paragraphs use each style
4. **Document structure** - Map styles to document sections

### Step 3: Generate Style Report

Create a comprehensive report with:

#### Style Inventory Table
| Style Name | Font | Size | Bold | Count | Purpose |
|------------|------|------|------|-------|---------|

#### Document Structure Pattern
Show how styles are used in sequence (e.g., Heading → Body → List)

#### Key Observations
- Font consistency
- Size hierarchy
- Bold usage patterns
- Custom vs. built-in styles

#### Recommendations
- Typos in style names
- Consolidation opportunities
- Template suggestions

### Step 4: Output Results

If output path provided:
- Write analysis to the specified markdown file
- Include AI-friendly prompt section

If no output path:
- Display results directly in conversation

## Python Script Template

```python
# -*- coding: utf-8 -*-
import win32com.client
import sys

sys.stdout.reconfigure(encoding='utf-8')

word = win32com.client.GetActiveObject('Word.Application')
doc = word.ActiveDocument

print('=' * 60)
print('WORD DOCUMENT STYLE ANALYSIS')
print('=' * 60)
print()
print(f'Document: {doc.Name}')
print(f'Path: {doc.FullName}')
print()

# Collect style information
styles_used = {}
for para in doc.Paragraphs:
    style_name = para.Style.NameLocal
    if style_name not in styles_used:
        try:
            font = para.Style.Font
            styles_used[style_name] = {
                'count': 0,
                'font_name': font.Name if font else 'N/A',
                'font_size': font.Size if font else 'N/A',
                'bold': font.Bold if font else 'N/A',
            }
        except:
            styles_used[style_name] = {
                'count': 0,
                'font_name': 'N/A',
                'font_size': 'N/A',
                'bold': 'N/A',
            }
    styles_used[style_name]['count'] += 1

# Print style summary
print('STYLES USED IN DOCUMENT')
print('-' * 60)
for style_name, info in sorted(styles_used.items(), key=lambda x: -x[1]['count']):
    bold_status = 'Yes' if info['bold'] == -1 else 'No'
    print(f'{style_name}')
    print(f'  Count: {info["count"]} | Font: {info["font_name"]} | Size: {info["font_size"]}pt | Bold: {bold_status}')
    print()

# Print document structure (first N paragraphs)
print('DOCUMENT STRUCTURE (first 50 paragraphs with content)')
print('-' * 60)
count = 0
for para in doc.Paragraphs:
    text = para.Range.Text.strip()
    if text:
        style = para.Style.NameLocal
        preview = text[:80] + '...' if len(text) > 80 else text
        print(f'[{style}] {preview}')
        count += 1
        if count >= 50:
            break
```

## Output Format (Markdown)

```markdown
# Word Document Style Analysis

**Document:** [filename]
**Analyzed:** [date]

## Style Inventory

### Custom Styles
| Style Name | Font | Size | Bold | Count | Purpose |
|------------|------|------|------|-------|---------|

### Built-in Styles
| Style Name | Font | Size | Bold | Count | Purpose |
|------------|------|------|------|-------|---------|

## Document Structure Pattern
[Diagram of style usage flow]

## Observations
1. [Finding 1]
2. [Finding 2]

## Recommendations
1. [Recommendation 1]
2. [Recommendation 2]
```

## Error Handling

If Word is not open:
```
Error: Microsoft Word is not running or no document is open.
Please open Word with a document and try again.
```

If win32com is not installed:
```
Error: pywin32 package not installed.
Run: pip install pywin32
```

## Examples

### Example 1: Quick analysis
```
/word-style-analyzer
```
Displays style analysis of the currently open Word document.

### Example 2: Save to file
```
/word-style-analyzer G:/Documents/style-analysis.md
```
Saves the analysis report to the specified markdown file.
