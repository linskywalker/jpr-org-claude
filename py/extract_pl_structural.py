#!/usr/bin/env python3
"""
extract_pl_structural.py

Extract P/L data from kessan tanshin PDFs using structural analysis.
Avoids relying on text matching due to encoding issues.
"""

import pdfplumber
from pathlib import Path
import re


def extract_numbers_from_cell(cell):
    """Extract all numeric values from a cell."""
    if cell is None:
        return []

    cell_str = str(cell)
    # Match numbers including negatives and decimals: -1,234.56
    numbers = re.findall(r'-?\d+(?:,\d+)*(?:\.\d+)?', cell_str)
    result = []
    for num in numbers:
        try:
            # Remove commas and convert to float
            value = float(num.replace(',', ''))
            result.append(value)
        except ValueError:
            pass
    return result


def analyze_table_structure(table):
    """
    Analyze table to find P/L data.

    Returns: List of rows with numeric data
    """
    data_rows = []

    for row_idx, row in enumerate(table):
        if not row:
            continue

        # Extract all numbers from this row
        row_numbers = []
        for cell in row:
            numbers = extract_numbers_from_cell(cell)
            row_numbers.extend(numbers)

        # If row has 2+ numbers and some are large (> 100), it's likely P/L data
        # Revenue figures are typically > 1000 (million yen)
        if len(row_numbers) >= 2:
            large_nums = [n for n in row_numbers if abs(n) > 100]
            if large_nums:
                data_rows.append({
                    'row_idx': row_idx,
                    'numbers': row_numbers,
                    'raw_row': row
                })

    return data_rows


def extract_pl_from_pdf(pdf_path):
    """
    Extract P/L cumulative data from kessan tanshin PDF.

    Returns:
        List of number arrays (one per P/L line item)
    """
    print(f"\n[*] Extracting: {pdf_path.name}")

    try:
        with pdfplumber.open(pdf_path) as pdf:
            if len(pdf.pages) < 1:
                print("  [X] No pages in PDF")
                return None

            page = pdf.pages[0]
            tables = page.extract_tables()

            print(f"  Found {len(tables)} tables on page 1")

            # Look for table with largest financial values (likely revenue)
            best_table = None
            max_value = 0

            for i, table in enumerate(tables):
                if not table or len(table) < 2:
                    continue

                data_rows = analyze_table_structure(table)
                print(f"    Table {i+1}: {len(data_rows)} data rows")
                if data_rows and len(data_rows) <= 10:  # Show details
                    for dr in data_rows[:3]:  # Show first 3 rows
                        print(f"      Row {dr['row_idx']}: {dr['numbers'][:6]}")

                # Find max value in this table (revenue is typically 1000+)
                if data_rows:
                    table_max = max([max([abs(n) for n in dr['numbers']]) for dr in data_rows])
                    print(f"      Max value: {table_max}")
                    if table_max > max_value:
                        max_value = table_max
                        best_table = (i, table, data_rows)

            if not best_table:
                print("  [!] No table with numeric data found")
                return None

            table_idx, table, data_rows = best_table
            print(f"  [OK] Using table #{table_idx + 1} with {len(data_rows)} data rows")

            # Display extracted data
            pl_data = []
            for item in data_rows:
                print(f"    Row {item['row_idx']}: {item['numbers'][:4]}")  # Show first 4 numbers

                # Extract the first numeric value (usually the current period cumulative)
                if item['numbers']:
                    pl_data.append(item['numbers'][0])

            return pl_data

    except Exception as e:
        print(f"  [X] Error: {e}")
        import traceback
        traceback.print_exc()
        return None


if __name__ == "__main__":
    # Test with most recent PDF
    pdf_file = Path("G:/OneDrive - ジェイ・フェニックス・リサーチ株式会社/ドキュメント/4000_営業資料/LSS/ranking/web_search_listed_companies/3174_ハピネス・アンド・デイ/data/pdf/kessantanshin/2026-01-14_3174_happiness&d_2026年8月期_第1四半期決算短信.pdf")

    result = extract_pl_from_pdf(pdf_file)

    if result:
        print(f"\n=== Extracted {len(result)} P/L values ===")
        for i, value in enumerate(result):
            print(f"  Item {i+1}: {value}")
    else:
        print("\n[X] Failed to extract data")
