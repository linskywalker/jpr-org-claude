# Skill: duck-consolidate

## Overview

Consolidate JPR meeting records with financial data from multiple DuckDB sources by URL matching.

## Dependencies

- **Python packages**: `duckdb`, `pandas`, `openpyxl`
- **Foundational skills**: None (standalone)

## Input

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| jpr_db | path | No | Path to JPR meeting data DuckDB |
| output_dir | path | No | Output directory for Excel |

## Default Paths

```python
BASE_DIR = Path(r"G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking")
JPR_DB = BASE_DIR / "kaji-san" / "jpr_data_20260122.duckdb"
ROIC_DB = BASE_DIR / "gcc9box" / "data_base" / "imported_excel&Factset" / "gcc9box-data-roic_master-eva-report_2026-02-02_v01.duckdb"
FACTSET_DB = BASE_DIR / "gcc9box" / "data_base" / "imported_excel&Factset" / "factset_consolidated.duckdb"
```

## Process

### Step 1: Load Meeting Records

```python
def load_jpr_data(db_path):
    con = duckdb.connect(str(db_path), read_only=True)
    df = con.execute('SELECT * FROM "宮下様連携"').fetchdf()
    con.close()
    df.columns = ['row_id', 'company_name', 'contact_person', 'position', 'url', 'flag']
    df = df.iloc[1:].reset_index(drop=True)
    df['url_normalized'] = df['url'].apply(normalize_url)
    return df
```

### Step 2: Load URL Mappings

```python
def load_company_urls(db_path):
    con = duckdb.connect(str(db_path), read_only=True)
    df = con.execute('''
        SELECT code, company_name_jp, company_name_en, company_url,
               tse_sector, tse_category, market_cap, latest_price
        FROM company_urls
    ''').fetchdf()
    con.close()
    df['url_normalized'] = df['company_url'].apply(normalize_url)
    return df
```

### Step 3: URL Normalization

```python
def normalize_url(url):
    if pd.isna(url) or not url:
        return None
    url = str(url).lower().strip()
    url = url.replace('https://', 'http://')
    url = url.rstrip('/')
    url = url.replace('http://www.', 'http://')
    return url
```

### Step 4: Merge and Save

```python
merged = pd.merge(jpr_df, company_urls, on='url_normalized', how='inner')

# Save to DuckDB
con = duckdb.connect(str(jpr_db))
con.execute('DROP TABLE IF EXISTS jpr_consolidated')
con.execute('CREATE TABLE jpr_consolidated AS SELECT * FROM merged')
con.close()

# Export to Excel
merged.to_excel(output_excel, index=False)
```

## Output

| Artifact | Location |
|----------|----------|
| DuckDB Table | `jpr_consolidated` in JPR database |
| Excel Export | `jpr_consolidated_YYYYMMDD.xlsx` |

## Output Schema

| Column | Type | Description |
|--------|------|-------------|
| code | VARCHAR | 証券コード |
| company_name | VARCHAR | 企業名 (meeting) |
| company_name_jp | VARCHAR | 日本語社名 (master) |
| company_name_en | VARCHAR | 英語社名 |
| contact_person | VARCHAR | 面会者 |
| position | VARCHAR | 部署・役職 |
| url | VARCHAR | 企業URL |
| tse_sector | VARCHAR | TSEセクター |
| tse_category | VARCHAR | TSE区分 |
| market_cap | DOUBLE | 時価総額 |
| latest_price | DOUBLE | 最新株価 |

## Script Location

Full script available at:
`G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\kaji-san\consolidate_duckdb.py`

## Related Skills

- `duck-explore` - Explore database schema
- `duck-import` - Import Excel to DuckDB
- `duck-erd` - Generate ERD diagrams

## Changelog

- 2026-02-02: Initial creation
