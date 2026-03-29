# /duck-explore - DuckDB Database Explorer

Explore DuckDB database schema, tables, and sample data.

## Usage

```
/duck-explore <duckdb_path>                    # Explore all tables
/duck-explore <duckdb_path> <table_name>       # Explore specific table
/duck-explore <duckdb_path> --schema           # Show schema only
/duck-explore <duckdb_path> --stats            # Show statistics
```

## Instructions

### Step 1: Get Database Path

If no path provided, ask user:
- "What is the full path to the DuckDB file?"

### Step 2: Connect and Explore

```python
import duckdb
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

db_path = "<provided_path>"
con = duckdb.connect(db_path, read_only=True)

# List all tables
tables = con.execute('SHOW TABLES').fetchall()
print(f"Database: {db_path}")
print(f"Tables: {len(tables)}")

for t in tables:
    tname = t[0]
    count = con.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
    cols = con.execute(f'DESCRIBE "{tname}"').fetchall()
    print(f"\n=== {tname} ({count} rows, {len(cols)} columns) ===")

    # Show columns with types
    for c in cols[:20]:
        print(f"  {c[0]}: {c[1]}")
    if len(cols) > 20:
        print(f"  ... and {len(cols)-20} more columns")

    # Sample data
    sample = con.execute(f'SELECT * FROM "{tname}" LIMIT 3').fetchdf()
    print(f"\nSample data:")
    print(sample.to_string())

con.close()
```

### Step 3: Output Report

Generate markdown report with:
- Database file info (path, size)
- Table listing with row counts
- Column schemas
- Sample data (first 3 rows)
- Identified key columns (code, url, etc.)

## Common DuckDB Locations

| Database | Path |
|----------|------|
| JPR Data | `ranking/kaji-san/jpr_data_*.duckdb` |
| FactSet | `ranking/gcc9box/data_base/.../factset_consolidated.duckdb` |
| GCC9BOX | `ranking/gcc9box/data_base/.../gcc9box-data-*.duckdb` |
| Obsidian | `db/obsidian-vault-db/vaults.duckdb` |
| DAC-DB | `.agent/dac-db/capabilities.duckdb` |

## Output Format

```markdown
## DuckDB Explorer Report

**Database**: `path/to/file.duckdb`
**Size**: X.XX MB
**Tables**: N

### Table: table_name (1234 rows)

| Column | Type | Sample Values |
|--------|------|---------------|
| code | VARCHAR | 1234, 5678 |
| name | VARCHAR | Company A, B |

### Key Columns Detected

- `code` - Stock code (found in: table1, table2)
- `url` - Company URL (found in: table3)
- `company_name_jp` - Japanese name (found in: table1)
```
