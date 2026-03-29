# Kabutan Financial Reports Downloader

Download financial reports (決算短信, 有価証券報告書, IR資料) from Kabutan.jp for specified companies.

## Instructions

When the user says "kabutan download", "download kabutan", or mentions downloading financial reports from Kabutan, follow these workflow:

### 1. Initial Setup Check
- Check if kabutan-downloader directory exists
- Verify input/companies.json or companies.txt exists
- Ensure output directories are properly structured

### 2. Company Configuration
Ask the user about companies to download:
- If no input file exists, create one
- Format: JSON with {code, name, name_jp} or TXT with "code,name,name_jp" per line
- Default companies: 7042 (アクセスグループ), 1929 (日特建設), 9252 (レーザーテック)

### 3. Download Configuration
Configure download settings:
```json
{
  "base_output_dir": "./kabutan-downloader/output",
  "input_dir": "./kabutan-downloader/input",
  "download_types": ["kessantanshin", "yuho", "ir"],
  "delay_between_requests": 1.0,
  "max_retries": 3,
  "timeout": 30,
  "use_cookies": true
}
```

### 4. Execute Download Process
1. Navigate to kabutan-downloader/scripts directory
2. Run the universal downloader: `python kabutan_universal_downloader.py`
3. Monitor progress in logs directory
4. Check output directory for downloaded files

### 5. Output Structure
```
kabutan-downloader/
├── input/
│   ├── companies.json       # Company list configuration
│   └── companies.txt        # Alternative text format
├── output/
│   ├── 7042_アクセスグループ/
│   │   ├── kessantanshin/   # 決算短信 PDFs
│   │   ├── yuho/            # 有価証券報告書 PDFs
│   │   ├── ir/              # IR資料 PDFs
│   │   └── metadata.json    # Download metadata
│   └── [other companies...]
├── scripts/
│   └── kabutan_universal_downloader.py
├── logs/
│   └── kabutan_downloader.log
└── config.json              # Global configuration
```

### 6. Verification Steps
- Check logs for any download errors
- Verify PDF files are valid (non-zero size)
- Review metadata.json for each company
- Confirm all requested document types were downloaded

### 7. Error Handling
If downloads fail:
1. Check cookie validity (may need refresh)
2. Verify network connectivity
3. Check if Kabutan site structure changed
4. Review logs for specific error messages
5. Retry with increased delay if rate-limited

### 8. Post-Download Actions
- Generate summary report of downloaded documents
- Convert PDFs to text/markdown if needed
- Archive previous downloads if updating
- Update metadata with download statistics

## Quick Commands

### Add new company:
```python
# Add to companies.json
{
  "code": "1234",
  "name": "CompanyName",
  "name_jp": "会社名"
}
```

### Download single company:
```bash
cd kabutan-downloader/scripts
python kabutan_universal_downloader.py --company 7042
```

### Download all companies:
```bash
cd kabutan-downloader/scripts
python kabutan_universal_downloader.py
```

### Check download status:
```bash
tail -f kabutan-downloader/logs/kabutan_downloader.log
```

## Important Notes

1. **Cookie Management**: Kabutan requires valid session cookies. Update cookie_string in config if downloads fail with 403 errors.

2. **Rate Limiting**: Respect delay_between_requests to avoid being blocked. Default is 1 second.

3. **Document Types**:
   - kessantanshin: 決算短信 (Earnings Summary)
   - yuho: 有価証券報告書 (Securities Report)
   - ir: IR資料 (Investor Relations Materials)

4. **File Naming**: Files are named as `{company_code}_{type}_{date}.pdf`

5. **Duplicate Prevention**: System checks for existing files before downloading to avoid duplicates.

## Troubleshooting

### Common Issues:

1. **403 Forbidden**: Update cookies from browser
2. **Timeout errors**: Increase timeout in config.json
3. **Missing PDFs**: Check if company has documents on Kabutan
4. **Encoding issues**: Ensure UTF-8 encoding in all files
5. **Path issues**: Use forward slashes even on Windows

### Debug Mode:
Add `--debug` flag to see detailed request/response information:
```bash
python kabutan_universal_downloader.py --debug
```

## Integration with Other Systems

This downloader can be integrated with:
- PDF to Markdown converters
- Financial analysis tools
- Database import systems
- Automated reporting systems

Use the metadata.json files for tracking and integration purposes.