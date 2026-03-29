#!/usr/bin/env python3
"""
extract_pl_from_pdf.py

Extract income statement (P/L) data from Japanese kessan tanshin PDFs.
Handles encoding and identifies the correct P/L table.
"""

import pdfplumber
from pathlib import Path
import re


def clean_text(text):
    """Clean extracted text by removing extra whitespace."""
    if not text:
        return ""
    return re.sub(r'\s+', ' ', text).strip()


def extract_pl_table_from_pdf(pdf_path, period_index=0):
    """
    Extract P/L data from kessan tanshin PDF.

    Args:
        pdf_path: Path to PDF file
        period_index: Which period to extract (0=most recent quarter)

    Returns:
        dict with P/L line items and values, or None
    """
    print(f"\n[*] Extracting: {pdf_path.name}")

    try:
        with pdfplumber.open(pdf_path) as pdf:
            # P/L table is usually on page 1
            if len(pdf.pages) < 1:
                print("  [X] PDF has no pages")
                return None

            page = pdf.pages[0]
            tables = page.extract_tables()

            print(f"  Found {len(tables)} tables on page 1")

            # Look for the main P/L table
            # Characteristics: Has 売上高 (revenue), 営業利益 (operating profit), etc.
            pl_table = None
            for i, table in enumerate(tables):
                if not table or len(table) < 3:
                    continue

                # Convert table to text for analysis
                table_text = ' '.join([' '.join([str(cell) for cell in row if cell]) for row in table])

                # Check if this looks like P/L table
                if '売上高' in table_text or '営業利益' in table_text or '経常利益' in table_text:
                    pl_table = table
                    print(f"  [OK] Found P/L table (table #{i+1})")
                    break

            if not pl_table:
                print("  [!] Could not find P/L table")
                return None

            # Extract P/L line items
            pl_data = {}

            # Common P/L line items to look for
            line_items = {
                '売上高': 'revenue',
                '売上総利益': 'gross_profit',
                '営業利益': 'operating_profit',
                '経常利益': 'ordinary_profit',
                '当期純利益': 'net_profit',
                '親会社株主に帰属する当期純利益': 'net_profit_attributable'
            }

            # Parse table rows
            for row in pl_table:
                if not row or len(row) < 2:
                    continue

                # First column typically contains line item name
                line_item = clean_text(str(row[0]) if row[0] else "")

                # Look for matching line items
                for jp_name, en_name in line_items.items():
                    if jp_name in line_item:
                        # Extract numeric values from the row
                        # Usually in format: [line_item, current_value, %, previous_value, %]
                        values = []
                        for cell in row[1:]:
                            if cell is None:
                                continue
                            # Try to extract numbers (can be like "1,815" or "-138")
                            cell_str = str(cell)
                            # Remove commas and convert to float
                            numbers = re.findall(r'-?\d+(?:,\d+)*(?:\.\d+)?', cell_str)
                            for num in numbers:
                                try:
                                    value = float(num.replace(',', ''))
                                    values.append(value)
                                except ValueError:
                                    pass

                        if values:
                            pl_data[en_name] = {
                                'jp_name': jp_name,
                                'values': values,
                                'raw_row': row
                            }
                            print(f"  [OK] {jp_name}: {values}")
                        break

            return pl_data if pl_data else None

    except Exception as e:
        print(f"  [X] Error: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    # Test with the most recent PDF
    pdf_file = Path("G:/OneDrive - ジェイ・フェニックス・リサーチ株式会社/ドキュメント/4000_営業資料/LSS/ranking/web_search_listed_companies/3174_ハピネス・アンド・デイ/data/pdf/kessantanshin/2026-01-14_3174_happiness&d_2026年8月期_第1四半期決算短信.pdf")

    result = extract_pl_table_from_pdf(pdf_file)

    if result:
        print("\n=== Extracted P/L Data ===")
        for key, data in result.items():
            print(f"{key}: {data['values']}")
    else:
        print("\n[X] Failed to extract P/L data")
