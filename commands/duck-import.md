# /duck-import - Import Excel/CSV to DuckDB

Import Excel spreadsheets or CSV files into DuckDB database.

## Usage

```
/duck-import <excel_path>                      # Import to new DuckDB
/duck-import <excel_path> <duckdb_path>        # Import to existing DuckDB
/duck-import <csv_path> --table <name>         # Import CSV with table name
```

## Instructions

### Step 1: Analyze Source File

```python
import pandas as pd
from pathlib import Path

source_path = Path("<provided_path>")

if source_path.suffix in ['.xlsx', '.xlsm', '.xls']:
    # Excel: List all sheets
    xl = pd.ExcelFile(source_path)
    print(f"Excel file: {source_path.name}")
    print(f"Sheets: {xl.sheet_names}")

    for sheet in xl.sheet_names:
        df = pd.read_excel(xl, sheet_name=sheet, nrows=5)
        print(f"\n=== {sheet} ===")
        print(f"Columns: {list(df.columns)}")
        print(df.head(3).to_string())

elif source_path.suffix == '.csv':
    df = pd.read_csv(source_path, nrows=5)
    print(f"CSV file: {source_path.name}")
    print(f"Columns: {list(df.columns)}")
    print(df.head(3).to_string())
```

### Step 2: Create/Connect DuckDB

```python
import duckdb
from datetime import datetime

# Default output path
output_db = source_path.with_suffix('.duckdb')
# Or use provided path

con = duckdb.connect(str(output_db))
```

### Step 3: Import Data

```python
import pandas as pd

def clean_column_name(col):
    """Sanitize column names for DuckDB."""
    import re
    col = str(col).strip()
    col = re.sub(r'[^\w\s]', '', col)
    col = col.replace(' ', '_')
    return col[:63] if col else 'unnamed'

def import_sheet(con, df, table_name):
    """Import DataFrame to DuckDB table."""
    # Clean column names
    df.columns = [clean_column_name(c) for c in df.columns]

    # Add metadata columns
    df['record_uuid'] = [str(uuid.uuid4()) for _ in range(len(df))]
    df['imported_at'] = datetime.now().isoformat()

    # Create table
    con.execute(f'DROP TABLE IF EXISTS "{table_name}"')
    con.register('df_temp', df)
    con.execute(f'CREATE TABLE "{table_name}" AS SELECT * FROM df_temp')
    con.unregister('df_temp')

    return len(df)

# For Excel: Import each sheet
for sheet in xl.sheet_names:
    df = pd.read_excel(xl, sheet_name=sheet)
    table_name = clean_column_name(sheet)
    rows = import_sheet(con, df, table_name)
    print(f"Imported {sheet} → {table_name}: {rows} rows")
```

### Step 4: Verify Import

```python
# List all tables
tables = con.execute('SHOW TABLES').fetchall()
print(f"\nDatabase: {output_db}")
print(f"Tables created: {len(tables)}")

for t in tables:
    count = con.execute(f'SELECT COUNT(*) FROM "{t[0]}"').fetchone()[0]
    print(f"  {t[0]}: {count} rows")

con.close()
```

## Output Format

```markdown
## DuckDB Import Report

**Source**: `path/to/source.xlsx`
**Output**: `path/to/output.duckdb`
**Import Time**: 2026-02-02 12:34:56

### Tables Created

| Sheet Name | Table Name | Rows | Columns |
|------------|------------|------|---------|
| Sheet1 | sheet1 | 1234 | 15 |
| データ | data | 567 | 8 |

### Added Metadata Columns

- `record_uuid` - Unique identifier for each row
- `imported_at` - Import timestamp

### Notes

- Column names sanitized (removed special chars)
- Japanese sheet names converted to romaji where possible
```

## Common Patterns

| Source | Typical Tables |
|--------|----------------|
| FactSet Excel | dl_all_roic_*, company_master |
| GCC9BOX Excel | eva_model, wacc_*, roic_* |
| IR Documents | tanshin, yuho, kessan |

## Related Commands

- `/duck-explore` - Explore imported database
- `/duck-consolidate` - Merge multiple databases
- `/duck-erd` - Generate ERD
