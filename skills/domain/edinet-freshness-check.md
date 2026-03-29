# Skill: EDINET Freshness Check

## Trigger Keywords

This skill MUST activate automatically when ANY of these keywords appear in the current task context:

- 有価証券報告書 / 有報
- EDINET
- 開示 (in financial disclosure context)
- 決算短信 (triggers freshness awareness)

## Purpose

Automatically check whether the latest EDINET 有報 data is downloaded for the company being discussed. If stale or missing, prompt to trigger `/edinet-download`.

## Freshness Database

```
Path: G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\edinet-dl-2026-01\updater\state\edinet_freshness.duckdb
```

### Tables

| Table | Purpose |
|-------|---------|
| `freshness` | Per-company download status (stock_code, last_download_date, status) |
| `check_log` | Audit trail of freshness checks |

### Status Values

| Status | Meaning |
|--------|---------|
| `unknown` | Never checked |
| `downloaded` | ZIP downloaded and verified |
| `imported` | Data imported to PostgreSQL |
| `stale` | Data older than 90 days, may need refresh |
| `failed` | Download attempted but failed |

## Check Logic

```python
import duckdb
from datetime import datetime, timedelta

FRESHNESS_DB = r"G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\edinet-dl-2026-01\updater\state\edinet_freshness.duckdb"

def check_freshness(stock_code):
    """Check if company's EDINET data is fresh."""
    con = duckdb.connect(FRESHNESS_DB, read_only=True)
    row = con.execute(
        "SELECT status, last_download_date, last_fiscal_year_end "
        "FROM freshness WHERE stock_code = ?", [stock_code]
    ).fetchone()
    con.close()

    if not row:
        return "not_found", "Company not in freshness DB"

    status, last_dl, last_fy = row

    if status == "unknown":
        return "needs_download", "Never downloaded"

    if last_dl and (datetime.now() - last_dl).days > 90:
        return "stale", f"Last download {last_dl.strftime('%Y-%m-%d')} (>{90} days ago)"

    return "fresh", f"Downloaded {last_dl.strftime('%Y-%m-%d')}, FY end {last_fy}"
```

## Agent Behavior When Triggered

### Step 1: Detect stock_code

Extract stock_code from context:
- File path: `web_search_listed_companies/{code}_*` or `{code}_*/database/`
- Conversation: 4-digit number mentioned as stock code
- EDINET code: look up via bridge.duckdb

### Step 2: Run Freshness Check

```python
# Quick inline check (no script needed)
import duckdb
con = duckdb.connect(FRESHNESS_DB, read_only=True)
result = con.execute("""
    SELECT stock_code, company_name, status,
           last_download_date, last_fiscal_year_end
    FROM freshness
    WHERE stock_code = ?
""", [stock_code]).fetchone()
con.close()
```

### Step 3: Report & Offer Action

**If fresh**: Silent pass (no interruption to workflow)
```
EDINET check: 9252 ラストワンマイル - fresh (downloaded 2026-03-07, FY 2025-08-31)
```

**If stale or unknown**: Alert and offer download
```
EDINET freshness alert:
  Company: 9252 ラストワンマイル
  Status: never downloaded / stale (last: 2025-06-01)

  Run `/edinet-download --test 9252` to download latest 有報?
```

### Step 4: Update After Download

After successful download, update freshness DB:
```python
con = duckdb.connect(FRESHNESS_DB)
con.execute("""
    UPDATE freshness SET
        status = 'downloaded',
        last_download_date = CURRENT_TIMESTAMP,
        last_fiscal_year_end = ?,
        zip_filename = ?,
        csv_row_count = ?,
        checked_at = CURRENT_TIMESTAMP
    WHERE stock_code = ?
""", [fiscal_year_end, zip_filename, row_count, stock_code])

con.execute("""
    INSERT INTO check_log (stock_code, trigger_source, result, detail)
    VALUES (?, 'auto-hook', 'downloaded', ?)
""", [stock_code, f"Downloaded {zip_filename}"])
con.close()
```

## Integration Points

| System | How It Connects |
|--------|----------------|
| `/edinet-download` | Slash command to execute download |
| `bridge.duckdb` | Maps stock_code to edinet_code |
| `step1_playwright_download.py` | Actual RPA download script |
| Per-project DuckDB | Company-specific DB in `database/` folder |
| PostgreSQL | Final import destination |

## Non-Interruption Rule

- **NEVER block** the user's primary task
- Show freshness status as a brief one-line note
- Only prompt for download if explicitly working on 有報/開示 analysis
- If doing IR evaluation or report creation, just note the status silently
