# /investorQ&A_style_2026-01-19 - Apply Investor Q&A Document Styles

Apply the standardized 2026-01 style set to institutional investor meeting Q&A documents.

## Usage
```
/investorQ&A_style_2026-01-19
```

## Style Definitions (2026-01 Standard)

### Custom Project Styles
| Style Name | Font | Size | Bold | Purpose |
|------------|------|------|------|---------|
| list-2026-01 | Meiryo UI | 12pt | No | Annotated list items with references |
| midashi-2026-01 | Meiryo UI | 12pt | Yes | Subheadings within answer sections |
| 注釈2026-01 | Meiryo UI | 7pt | No | Small reference notes and annotations |
| normal-2026-01 | Meiryo UI | 12pt | No | Standard paragraph text |
| danraku-2026-01 | Meiryo UI | 12pt | No | Paragraph style |

### Standard Word Styles (to be configured)
| Style Name | Font | Size | Bold | Purpose |
|------------|------|------|------|---------|
| 標準 | Meiryo UI | 11pt | No | Normal body text, answers (A:) |
| リスト段落 | Meiryo UI | 11pt | No | Bullet/list items |
| 見出し 1 | Meiryo UI | 14pt | Yes | Main document title |
| 見出し 2 | Meiryo UI | 14pt | Yes | Theme headings (テーマ1, テーマ2...) |
| 見出し 3 | Meiryo UI | 12pt | Yes | Questions (Q:) |
| 目次 1 | Meiryo UI | 12pt | Yes | TOC level 1 |
| 目次 2 | Meiryo UI | 11pt | Yes | TOC level 2 |
| 目次 3 | Meiryo UI | 11pt | No | TOC level 3 |
| 図表 タイトル | Meiryo UI | 11pt | Yes | Table/figure captions |
| 強調太字1 | Meiryo UI | 11pt | Yes | Bold emphasis for section numbers |

## Instructions

When user invokes this command:

### Step 1: Ask for Word Document Path

Use AskUserQuestion to ask:
```
"What is the full path of the Word document to apply styles to?"
```

Options:
- "Currently open document" - Use the active Word document
- "Type path manually" - User provides full path in 'Other'

### Step 2: Connect to Word and Open Document

```python
# -*- coding: utf-8 -*-
import win32com.client
import sys

sys.stdout.reconfigure(encoding='utf-8')

# Connect to Word
word = win32com.client.GetActiveObject('Word.Application')

# If path provided, open that document; otherwise use active document
# doc = word.Documents.Open(r"<full_path>")  # If path provided
doc = word.ActiveDocument  # If using active document
```

### Step 3: Create/Update Custom Styles

Create or update the 2026-01 custom styles:

```python
def create_or_update_style(doc, style_name, font_name, font_size, bold):
    """Create style if not exists, or update if exists"""
    try:
        style = doc.Styles(style_name)
        print(f'Updating existing style: {style_name}')
    except:
        # Style doesn't exist, create it
        # wdStyleTypeParagraph = 1
        style = doc.Styles.Add(style_name, 1)
        print(f'Created new style: {style_name}')

    # Configure style properties
    style.Font.Name = font_name
    style.Font.Size = font_size
    style.Font.Bold = bold
    return style

# Apply custom styles
styles_config = [
    ('list-2026-01', 'Meiryo UI', 12, False),
    ('midashi-2026-01', 'Meiryo UI', 12, True),
    ('注釈2026-01', 'Meiryo UI', 7, False),
    ('normal-2026-01', 'Meiryo UI', 12, False),
    ('danraku-2026-01', 'Meiryo UI', 12, False),
]

for style_name, font, size, bold in styles_config:
    create_or_update_style(doc, style_name, font, size, bold)
```

### Step 4: Update Built-in Styles

```python
# Update built-in styles to match standard
builtin_styles = [
    ('標準', 'Meiryo UI', 11, False),
    ('リスト段落', 'Meiryo UI', 11, False),
    ('見出し 1', 'Meiryo UI', 14, True),
    ('見出し 2', 'Meiryo UI', 14, True),
    ('見出し 3', 'Meiryo UI', 12, True),
    ('目次 1', 'Meiryo UI', 12, True),
    ('目次 2', 'Meiryo UI', 11, True),
    ('目次 3', 'Meiryo UI', 11, False),
    ('図表 タイトル', 'Meiryo UI', 11, True),
]

for style_name, font, size, bold in builtin_styles:
    try:
        style = doc.Styles(style_name)
        style.Font.Name = font
        style.Font.Size = size
        style.Font.Bold = bold
        print(f'Updated built-in style: {style_name}')
    except Exception as e:
        print(f'Could not update {style_name}: {e}')
```

### Step 5: Save Document

```python
doc.Save()
print(f'Document saved: {doc.FullName}')
```

### Step 6: Report Results

Display summary of:
- Styles created
- Styles updated
- Any errors encountered

## Complete Python Script

```python
# -*- coding: utf-8 -*-
"""
Investor Q&A Style Applicator (2026-01-19 Standard)
Applies standardized styles to institutional investor meeting Q&A documents
"""
import win32com.client
import sys

sys.stdout.reconfigure(encoding='utf-8')

def create_or_update_style(doc, style_name, font_name, font_size, bold):
    """Create style if not exists, or update if exists"""
    try:
        style = doc.Styles(style_name)
        action = 'Updated'
    except:
        style = doc.Styles.Add(style_name, 1)  # 1 = wdStyleTypeParagraph
        action = 'Created'

    style.Font.Name = font_name
    style.Font.Size = font_size
    style.Font.Bold = bold
    return action, style_name

def apply_investor_qa_styles(doc_path=None):
    """Apply 2026-01 standard styles to Word document"""

    # Connect to Word
    word = win32com.client.GetActiveObject('Word.Application')

    # Get document
    if doc_path:
        doc = word.Documents.Open(doc_path)
    else:
        doc = word.ActiveDocument

    print('=' * 60)
    print('INVESTOR Q&A STYLE APPLICATOR (2026-01-19)')
    print('=' * 60)
    print(f'Document: {doc.Name}')
    print()

    results = []

    # Custom 2026-01 styles
    custom_styles = [
        ('list-2026-01', 'Meiryo UI', 12, False),
        ('midashi-2026-01', 'Meiryo UI', 12, True),
        ('注釈2026-01', 'Meiryo UI', 7, False),
        ('normal-2026-01', 'Meiryo UI', 12, False),
        ('danraku-2026-01', 'Meiryo UI', 12, False),
    ]

    print('Custom Styles (2026-01):')
    print('-' * 40)
    for style_name, font, size, bold in custom_styles:
        action, name = create_or_update_style(doc, style_name, font, size, bold)
        print(f'  [{action}] {name} - {font} {size}pt {"Bold" if bold else ""}')
        results.append((action, name))
    print()

    # Built-in styles
    builtin_styles = [
        ('標準', 'Meiryo UI', 11, False),
        ('リスト段落', 'Meiryo UI', 11, False),
        ('見出し 1', 'Meiryo UI', 14, True),
        ('見出し 2', 'Meiryo UI', 14, True),
        ('見出し 3', 'Meiryo UI', 12, True),
        ('目次 1', 'Meiryo UI', 12, True),
        ('目次 2', 'Meiryo UI', 11, True),
        ('目次 3', 'Meiryo UI', 11, False),
        ('図表 タイトル', 'Meiryo UI', 11, True),
        ('強調太字1', 'Meiryo UI', 11, True),
    ]

    print('Built-in Styles:')
    print('-' * 40)
    for style_name, font, size, bold in builtin_styles:
        try:
            style = doc.Styles(style_name)
            style.Font.Name = font
            style.Font.Size = size
            style.Font.Bold = bold
            print(f'  [Updated] {style_name} - {font} {size}pt {"Bold" if bold else ""}')
            results.append(('Updated', style_name))
        except Exception as e:
            print(f'  [Skipped] {style_name} - {e}')
            results.append(('Skipped', style_name))
    print()

    # Save document
    doc.Save()
    print('=' * 60)
    print(f'Document saved: {doc.FullName}')
    print(f'Total styles processed: {len(results)}')
    print('=' * 60)

    return results

# Execute
if __name__ == '__main__':
    # Use None for active document, or provide path
    # apply_investor_qa_styles(r"C:\path\to\document.docx")
    apply_investor_qa_styles()
```

## Document Structure Reference

After applying styles, use them as follows:

```
[標準] ← Header info (date, company, contact)
[強調太字1] ← Section numbers ("1. ミーティングのハイライト")
[リスト段落] ← Standard bullet points
[list-2026-01] ← Annotated list items with【参考開示】
[見出し 1] ← Main document titles
[見出し 2] ← Theme headings (テーマ1：xxx, テーマ2：xxx)
[見出し 3] ← Questions (Q：xxx)
[標準] ← Answers (A：xxx)
[midashi-2026-01] ← Subheadings within answers (事業ポートフォリオの抜本改革:)
[注釈2026-01] ← Reference notes【用語解説】【参考開示】
[図表 タイトル] ← Table/figure captions
```

## Example

```
/investorQ&A_style_2026-01-19
```

Claude will ask for the document path, then apply all 15 standardized styles to the document.
