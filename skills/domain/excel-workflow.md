# Excel Workflow Rule

## Reading Open Excel Files

When you need to read content from an open Excel file:

### Use xlwings, NOT openpyxl

**NEVER** use `openpyxl` to read open Excel files - it will fail with "Permission denied" error.

**ALWAYS** use `xlwings` to access open workbooks:

```python
import xlwings as xw

# Get the active workbook
wb = xw.books.active

# Or connect to a specific workbook by name
# wb = xw.Book('filename.xlsm')

# Access sheets
ws = wb.sheets['SheetName']

# Read cell values
value = ws.range('A1').value

# Read multiple cells
values = ws.range('A1:C10').value
```

### Common Pitfalls

1. **Sheet names may have trailing spaces**: Always check actual sheet names first
   ```python
   for sheet in wb.sheets:
       print(f"'{sheet.name}'")  # Print with quotes to see spaces
   ```

2. **OneDrive/SharePoint files**: Use `xw.books.active` instead of file path
   - xlwings may fail to recognize OneDrive URLs
   - Solution: Access the currently active workbook directly

3. **Encoding issues**: Always use UTF-8 for Japanese text
   ```python
   import sys
   if hasattr(sys.stdout, 'reconfigure'):
       sys.stdout.reconfigure(encoding='utf-8')
   ```

## Workflow for Analyst Report Excel Updates

When updating analyst report Excel files (like 3174_Happiness-d_QA_AnalystReport_*.xlsm):

### Step 1: Identify Target Cells

- Document target sheets and cell ranges
- Example: Sheet `0.CO ` cells BD8, BE10, AX14, etc.
- Note: Sheet names may have trailing spaces!

### Step 2: Read Current Content

```python
import xlwings as xw

wb = xw.books.active
ws = wb.sheets['0.CO ']  # Note the space!

cells = ['BD8', 'BE10', 'AX14']
for cell_addr in cells:
    value = ws.range(cell_addr).value
    print(f"{cell_addr}: {value}")
```

### Step 3: Analyze Reference Documents

- Read previous analyst report (if exists)
- Read current additions (e.g., CEO interview, quarterly results)
- Identify key insights to integrate

### Step 4: Create Improved Content

- Maintain consistency with previous content
- Integrate new insights naturally
- Keep length within ±5% of original (or up to -5% reduction)
- Preserve formal names, dates, and numerical data

### Step 5: Update Excel

**Option A: Manual update** (Recommended for reviewed content)
- Provide improved text in markdown format
- User manually updates Excel cells
- Ensures quality control

**Option B: Automated update** (Use with caution)
```python
import xlwings as xw

wb = xw.books.active
ws = wb.sheets['0.CO ']

# Update cells
ws.range('BD8').value = "新しいテキスト"
wb.save()
```

## Integration with /md-prompt Command

When using `/md-prompt` for analyst report improvement tasks:

1. Task file should specify:
   - Excel file path (full path)
   - Target sheets and cell ranges
   - Reference markdown files
   - Length constraints

2. Output should include:
   - AI-Friendly Prompt section
   - Improved content for each cell
   - Rationale for each change
   - Length comparison

3. Follow naming conventions for output files:
   - `improved_cell_content.md` for the enhanced text
   - `read_target_cells.py` for the extraction script
   - Include in project directory, not in .claude folder

## Best Practices

1. **Always read before write**: Never modify Excel cells without first reading current content
2. **Preserve formatting**: When updating, maintain Excel cell formatting
3. **Document changes**: Create markdown files with before/after comparison
4. **Version control**: Include date in Excel filename (e.g., `_20260130a.xlsm`)
5. **Test in isolation**: Test xlwings scripts in the project directory first
6. **Error handling**: Wrap xlwings operations in try-except blocks

## Example Complete Workflow

```python
# -*- coding: utf-8 -*-
import xlwings as xw
import sys

# UTF-8 output
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

try:
    # Connect to active workbook
    wb = xw.books.active
    print(f"Connected to: {wb.name}")

    # List all sheets (check for trailing spaces!)
    print("\nAvailable sheets:")
    for i, sheet in enumerate(wb.sheets, 1):
        print(f"{i}. '{sheet.name}'")

    # Read target cells
    ws = wb.sheets['0.CO ']  # Note the space!
    cells = {
        'BD8': 'Title',
        'BE10': 'Stock Outlook',
        'AX14': 'Subtitle'
    }

    print("\n=== Current Content ===")
    for cell_addr, label in cells.items():
        value = ws.range(cell_addr).value
        print(f"\n[{cell_addr}] {label}:")
        print(value)
        print("-" * 80)

except Exception as e:
    print(f"Error: {e}")
    import traceback
    traceback.print_exc()
```

## Related Commands

- `/md-prompt`: Analyze markdown files and execute improvement tasks
- `/claude-sync`: Synchronize .claude rules across projects
