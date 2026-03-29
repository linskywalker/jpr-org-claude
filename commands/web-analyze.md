# Web Mirror Analyzer

Analyze downloaded website mirrors for company research. Extracts company information, business details, and IR data from local cache or live website.

## Instructions

When the user says "web analyze", "analyze website", "web mirror", or mentions analyzing a company website, follow this workflow:

### 1. Locate Web Mirror Directory
Common pattern:
```
web_search_listed_companies/{code}_{company}/data/web_mirror/
```

Check for:
- `html/` folder with HTML files
- `site_summary.json` for site structure
- `.claude/settings.json` for configuration

### 2. Assess Data Freshness
```bash
# Check file ages
ls -la [web_mirror]/html/
```

If files are older than 24 hours, consider live fetch.

### 3. Extract Local Data
```python
from bs4 import BeautifulSoup

# Read HTML file
with open('html/company.html', 'r', encoding='utf-8') as f:
    soup = BeautifulSoup(f.read(), 'html.parser')
    text = soup.get_text(separator='\n', strip=True)
```

### 4. Live Fetch (When Needed)
Use WebFetch for outdated or missing data:
```
WebFetch URL: https://[company-url]/[page]
Prompt: "Extract [specific information] from this page"
```

### 5. Generate Report
Create structured markdown:
```markdown
# [Company] (Code) Website Analysis

## Company Overview
[Extracted data]

## Business Segments
[Extracted data]

## IR Information
[Extracted data]

## Recent News
[Extracted data]
```

## Quick Commands

### Analyze specific company
```bash
cd web_search_listed_companies/3083_starsheeds_web_search/data/web_mirror
cat html/company.html | python -c "
from bs4 import BeautifulSoup
import sys
soup = BeautifulSoup(sys.stdin.read(), 'html.parser')
print(soup.get_text()[:3000])
"
```

### List available pages
```bash
ls html/*.html
cat site_summary.json | python -m json.tool
```

### Check IR documents
```bash
grep -o 'href="[^"]*\.pdf"' html/ir.html | head -20
```

## Supported Companies

| Code | Company | Web Mirror Location |
|------|---------|---------------------|
| 3083 | スターシーズ | `3083_starsheeds_web_search/data/web_mirror/` |

## Live Fetch URLs

### Starseeds (3083)
| Page | URL |
|------|-----|
| Homepage | https://starseeds.co.jp/ |
| Company | https://starseeds.co.jp/company |
| Business | https://starseeds.co.jp/business |
| IR | https://starseeds.co.jp/ir |
| Disclosures | https://starseeds.co.jp/information |
| News | https://starseeds.co.jp/news |
| Group | https://starseeds.co.jp/group |

## Analysis Types

### Quick Summary
- Company name and stock code
- Main business segments
- Latest news (3 items)
- Key financial data

### Full Analysis
- Complete company profile
- Detailed business segment breakdown
- Full IR document list
- Executive team information
- Group company structure
- News archive

### IR Focus
- Latest disclosures
- Financial calendar
- Stock information
- Shareholder data

## Output Options

### Markdown Report
Save to: `[company]/md/[code]_web_analysis_[date].md`

### JSON Data
```json
{
  "company": {...},
  "business": [...],
  "ir": {...},
  "news": [...]
}
```

### Console Summary
Quick text output for immediate review

## Integration

Works with:
- `/kabutan-download` - Download financial reports
- `/image-organize` - Organize website images
- PDF analysis workflows

## Troubleshooting

### BeautifulSoup not installed
```bash
pip install beautifulsoup4
```

### Encoding errors
Try: `encoding='shift-jis'` or `encoding='cp932'`

### WebFetch blocked
- Check rate limiting
- Use local cache as fallback
- Try different user agent

### Large HTML files
- Use `head` to preview
- Search specific sections with `grep`
- Parse only needed sections
