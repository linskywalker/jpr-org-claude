# EDINET Code Format Rule

## Finding: Stock Code to TSE Code Mapping

**Discovery Date:** 2026-01-28

### The Problem

When searching for a company by stock code (証券コード) in EDINET data:
- Stock code `3174` → TSE code `31740` (with check digit)
- The `tse_code` column appends a check digit to the 4-digit stock code

### EDINET CSV Column Mapping

| Column | Description | Example |
|--------|-------------|---------|
| `securities_code` | 資本金 (Capital) | 325 |
| `tse_code` | 証券コード + チェックディジット | 31740 |

**IMPORTANT:** `tse_code` = Stock Code + Check Digit (5 digits)

### Search Pattern

When searching for stock code in DuckDB/EDINET data:

```sql
-- CORRECT: Search by TSE code pattern
SELECT * FROM edinet_codes WHERE tse_code LIKE '3174%'

-- WRONG: This won't find the company
SELECT * FROM edinet_codes WHERE securities_code = 3174
```

### Example: Stock Code 3174

| Field | Value |
|-------|-------|
| Stock Code (user input) | 3174 |
| TSE Code (in EDINET) | 31740 |
| Company | 株式会社ハピネス・アンド・ディ |
| EDINET Code | E26579 |

### Rule

**ALWAYS** when searching EDINET data by stock code:
1. Use `tse_code` column, NOT `securities_code`
2. Use pattern matching: `LIKE '{stock_code}%'` or `LIKE '{stock_code}_'`
3. The 5th digit is a check digit (0-9)

### DuckDB Reference

Database location:
```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\edinet-dl-2026-01\data\all_csv\Edinetcode_20260119\EdinetcodeDlInfo.duckdb
```

Query example:
```python
import duckdb
con = duckdb.connect('EdinetcodeDlInfo.duckdb')
result = con.execute("SELECT * FROM edinet_codes WHERE tse_code LIKE '3174%'").fetchdf()
```
