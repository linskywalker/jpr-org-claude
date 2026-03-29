# Extract Web Content Command

You are tasked with extracting content from web URLs and saving it in a structured format.

## Instructions

1. **Fetch Content**: Use WebFetch tool to extract all content from the provided URL(s)
2. **Structure Data**: Organize extracted data into clear sections:
   - Service/Product Overview
   - Technical Specifications
   - Company Information
   - Key Features
   - Contact Information
3. **Save to Web Folder**: Save extracted content to the `web/` directory with timestamp
4. **Filename Format**: `YYYYMMDD_{source_description}_extracted.md`
5. **Preserve**: Save images references, tables, and structured data
6. **Markdown Format**: Use proper markdown formatting

## Expected Output

```markdown
# {Page Title} - Web抽出情報
**抽出日**: YYYY-MM-DD
**出典**: {URL}

## {Section 1}
{Content}

## {Section 2}
{Content}

...
```

## Quality Standards

- All content in Japanese
- Proper markdown headers
- Timestamp in filename
- Organized by sections
- Preserve original structure
