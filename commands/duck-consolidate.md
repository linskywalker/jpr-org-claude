# /duck-consolidate - DuckDB Meeting Data Consolidation

Consolidate JPR meeting records with financial data from multiple DuckDB sources by URL matching.

## Usage

```
/duck-consolidate                    # Run with default paths
/duck-consolidate <jpr_db_path>      # Specify custom JPR database
```

## Default Paths

| Database | Purpose |
|----------|---------|
| `kaji-san/jpr_data_20260122.duckdb` | Meeting records with company URLs |
| `gcc9box/.../gcc9box-data-roic_*.duckdb` | Company URLs + ROIC data |
| `gcc9box/.../factset_consolidated.duckdb` | FactSet financial data |

## Instructions

### Step 1: Verify Database Paths

Check that the following databases exist in:
`G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\`

- `kaji-san/jpr_data_20260122.duckdb`
- `gcc9box/data_base/imported_excel&Factset/gcc9box-data-roic_master-eva-report_*.duckdb`
- `gcc9box/data_base/imported_excel&Factset/factset_consolidated.duckdb`

### Step 2: Run Consolidation Script

```bash
cd "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\kaji-san"
python consolidate_duckdb.py
```

### Step 3: Verify Output

The script creates:

1. **DuckDB Table**: `jpr_consolidated` in `jpr_data_20260122.duckdb`
2. **Excel Export**: `jpr_consolidated_YYYYMMDD.xlsx`

### Verification Query

```python
import duckdb
con = duckdb.connect('jpr_data_20260122.duckdb', read_only=True)
print(con.execute('SELECT COUNT(*) FROM jpr_consolidated').fetchone())
print(con.execute('SELECT * FROM jpr_consolidated LIMIT 5').fetchdf())
```

## URL Matching Logic

The consolidation uses normalized URL matching:
1. Convert to lowercase
2. Unify `https://` → `http://`
3. Remove trailing slashes
4. Remove `www.` prefix

## Output Schema

| Column | Description |
|--------|-------------|
| code | 証券コード (Stock code) |
| company_name | 企業名 (from meeting records) |
| company_name_jp | 日本語社名 (from master) |
| company_name_en | 英語社名 |
| contact_person | 面会者 |
| position | 部署・役職 |
| url | 企業URL |
| tse_sector | TSEセクター |
| tse_category | TSE区分 |
| market_cap | 時価総額 |
| latest_price | 最新株価 |

## Related Files

- Script: `kaji-san/consolidate_duckdb.py`
- Task: `obsidian/.../kaji-san/ranking-duck-db.md`
