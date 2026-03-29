# /duck-search - DuckDB Full-Text Search

Search across DuckDB databases using SQL queries with optional full-text search.

## Usage

```
/duck-search <query> <duckdb_path>             # Search in specific database
/duck-search <query> --all                     # Search all known databases
/duck-search <query> --table <name>            # Search specific table
/duck-search <query> --column <name>           # Search specific column
```

## Instructions

### Step 1: Parse Search Query

If no path provided, use known database locations:

```python
KNOWN_DATABASES = [
    r"G:\...\ranking\kaji-san\jpr_data_20260122.duckdb",
    r"G:\...\ranking\gcc9box\data_base\imported_excel&Factset\factset_consolidated.duckdb",
    r"G:\...\ranking\gcc9box\data_base\imported_excel&Factset\gcc9box-data-all_*.duckdb",
    r"G:\...\db\obsidian-vault-db\vaults.duckdb",
]
```

### Step 2: Execute Search

```python
import duckdb
from pathlib import Path
import sys

if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

def search_database(db_path, query, table=None, column=None, limit=50):
    con = duckdb.connect(str(db_path), read_only=True)
    results = []

    tables = con.execute('SHOW TABLES').fetchall()
    search_tables = [t[0] for t in tables]

    if table:
        search_tables = [t for t in search_tables if table.lower() in t.lower()]

    for tname in search_tables:
        try:
            cols = con.execute(f'DESCRIBE "{tname}"').fetchall()
            varchar_cols = [c[0] for c in cols if 'VARCHAR' in c[1].upper()]

            if column:
                varchar_cols = [c for c in varchar_cols if column.lower() in c.lower()]

            if not varchar_cols:
                continue

            # Build LIKE search
            conditions = ' OR '.join([f'"{c}" ILIKE ?' for c in varchar_cols])
            params = [f'%{query}%'] * len(varchar_cols)

            sql = f'SELECT * FROM "{tname}" WHERE {conditions} LIMIT {limit}'
            rows = con.execute(sql, params).fetchdf()

            if not rows.empty:
                results.append({
                    'table': tname,
                    'database': db_path,
                    'matches': len(rows),
                    'sample': rows.head(5)
                })
        except Exception as e:
            pass

    con.close()
    return results
```

### Step 3: Display Results

```markdown
## Search Results for "query"

### Database: jpr_data_20260122.duckdb

#### Table: jpr_consolidated (5 matches)

| code | company_name | contact_person |
|------|--------------|----------------|
| 1234 | Company A | Person X |
| 5678 | Company B | Person Y |

### Database: factset_consolidated.duckdb

#### Table: dl_all_roic_past_all_pq (12 matches)

...
```

## Search Types

| Type | SQL Pattern | Example |
|------|-------------|---------|
| Contains | `ILIKE '%query%'` | `/duck-search ソフトバンク` |
| Starts with | `ILIKE 'query%'` | `/duck-search "http://www" --prefix` |
| Exact | `= 'query'` | `/duck-search 9434 --exact` |
| Regex | `REGEXP 'pattern'` | `/duck-search "\d{4}" --regex` |

## Optimizations

- Only searches VARCHAR/TEXT columns
- Uses ILIKE for case-insensitive matching
- Limits results per table (default: 50)
- Parallel search across multiple databases

## Common Searches

```bash
# Find company by name
/duck-search "トヨタ" --all

# Find by stock code
/duck-search "7203" --column code

# Find by URL domain
/duck-search "toyota.co.jp" --column url

# Find in specific table
/duck-search "売上高" --table roic_5years
```

## Related Commands

- `/duck-explore` - Explore database schema
- `/obsidian-search` - Search Obsidian vaults
