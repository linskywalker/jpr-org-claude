# /duck-erd - DuckDB ERD Generator

Generate Entity Relationship Diagrams (ERD) for DuckDB databases as draw.io compatible XML.

## Usage

```
/duck-erd <duckdb_path>                        # Generate ERD for single DB
/duck-erd <db1> <db2> <db3>                    # Generate combined ERD
/duck-erd --output <output_path>               # Specify output location
```

## Instructions

### Step 1: Analyze Database Schema

For each database:

```python
import duckdb

def analyze_schema(db_path):
    con = duckdb.connect(db_path, read_only=True)
    tables = con.execute('SHOW TABLES').fetchall()

    schema = {}
    for t in tables:
        tname = t[0]
        cols = con.execute(f'DESCRIBE "{tname}"').fetchall()
        schema[tname] = {
            'columns': [(c[0], c[1]) for c in cols],
            'row_count': con.execute(f'SELECT COUNT(*) FROM "{tname}"').fetchone()[0]
        }

        # Identify key columns
        col_names = [c[0].lower() for c in cols]
        if any('code' in c for c in col_names):
            schema[tname]['has_code'] = True
        if any('url' in c for c in col_names):
            schema[tname]['has_url'] = True
        if any('uuid' in c for c in col_names):
            schema[tname]['has_uuid'] = True

    con.close()
    return schema
```

### Step 2: Identify Relationships

Look for foreign key patterns:
- `code` ↔ `code` (stock code)
- `company_url` ↔ `url` (URL matching)
- `uuid` ↔ `record_uuid` (UUID references)

### Step 3: Generate draw.io XML

Create ERD in draw.io format:

```xml
<?xml version="1.0" encoding="UTF-8"?>
<mxfile host="app.diagrams.net">
  <diagram name="DuckDB ERD">
    <mxGraphModel>
      <root>
        <mxCell id="0"/>
        <mxCell id="1" parent="0"/>
        <!-- Tables as boxes -->
        <mxCell id="table_name" value="table_name" style="swimlane;..." parent="1" vertex="1">
          <mxGeometry x="40" y="40" width="200" height="150"/>
        </mxCell>
        <!-- Columns as rows -->
        <mxCell id="col1" value="code: VARCHAR (PK)" parent="table_name" vertex="1">
          <mxGeometry y="30" width="200" height="20"/>
        </mxCell>
        <!-- Relationships as arrows -->
        <mxCell id="rel1" style="edgeStyle=orthogonalEdgeStyle;" source="table1" target="table2" edge="1">
        </mxCell>
      </root>
    </mxGraphModel>
  </diagram>
</mxfile>
```

### Step 4: Save Output

Save to specified output path (default: same directory as first database):

```
<database_name>_erd_YYYY-MM-DD.drawio
```

## Example Output

For databases:
1. `jpr_data_20260122.duckdb`
2. `factset_consolidated.duckdb`
3. `gcc9box-data-roic_*.duckdb`

Creates:
```
G:\...\kaji-san\jpr_duckdb_erd_2026-02-02.drawio
```

## ERD Elements

| Element | Representation |
|---------|----------------|
| Table | Blue swimlane box |
| Primary Key | **Bold** with (PK) |
| Foreign Key | *Italic* with (FK) |
| Relationship | Arrow with cardinality |
| Common Key | Highlighted in yellow |

## Key Detection Rules

| Pattern | Interpretation |
|---------|----------------|
| `code`, `company_code` | Stock code (common key) |
| `*_url`, `company_url` | URL reference |
| `*_uuid`, `record_uuid` | UUID primary key |
| `*_id` | Foreign key reference |

## Related Commands

- `/duck-explore` - Explore database schema
- `/duck-consolidate` - Consolidate databases by URL
