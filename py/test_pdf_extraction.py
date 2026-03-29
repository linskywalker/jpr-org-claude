import pdfplumber
from pathlib import Path

# Test with the most recent kessan tanshin
pdf_file = Path("G:/OneDrive - ジェイ・フェニックス・リサーチ株式会社/ドキュメント/4000_営業資料/LSS/ranking/web_search_listed_companies/3174_ハピネス・アンド・デイ/data/pdf/kessantanshin/2026-01-14_3174_happiness&d_2026年8月期_第1四半期決算短信.pdf")

print(f"Opening: {pdf_file.name}\n")

with pdfplumber.open(pdf_file) as pdf:
    print(f"Total pages: {len(pdf.pages)}\n")

    # Check first 3 pages for P/L table
    for i in range(min(3, len(pdf.pages))):
        page = pdf.pages[i]
        print(f"=== Page {i+1} ===")

        # Extract tables
        tables = page.extract_tables()
        print(f"Found {len(tables)} table(s)")

        if tables:
            for j, table in enumerate(tables):
                print(f"\nTable {j+1} (showing first 5 rows):")
                for row_idx, row in enumerate(table[:5]):
                    # Clean up None values
                    row_clean = [str(cell)[:30] if cell else "(empty)" for cell in row]
                    print(f"  Row {row_idx+1}: {row_clean}")

        print()
