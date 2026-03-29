---
name: date-format
version: 1.0.0
type: foundational
category: text-transform
description: Parse and convert Japanese/Western date formats
triggers: [date format, 日付変換, 令和, date parse]
platform: any
allowed-tools: [Bash, Read]
inputs:
  date_string: string
  output_format: string  # YYYY-MM-DD, Japanese, etc.
outputs:
  formatted_date: string
dependencies: []
---

# Date Format Conversion

Parse and convert between Japanese and Western date formats.

## Japanese Date Patterns

```python
DATE_PATTERNS = [
    r'(\d{4})\s*年\s*(\d{1,2})\s*月\s*(\d{1,2})\s*日',  # 2024年12月25日
    r'令和\s*(\d{1,2})\s*年\s*(\d{1,2})\s*月',           # 令和6年12月
    r'(\d{4})[/-](\d{1,2})[/-](\d{1,2})',                # 2024/12/25
]
```

## Reiwa Conversion

```python
def reiwa_to_western(reiwa_year):
    """令和1年 = 2019年"""
    return 2018 + int(reiwa_year)
```

## Output Formats

| Format | Example |
|--------|---------|
| ISO | 2024-12-25 |
| Japanese | 2024年12月25日 |
| Reiwa | 令和6年12月25日 |
| Filename | 2024-12-25 |
