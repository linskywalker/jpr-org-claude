#!/usr/bin/env python3
"""Debug: Show all tables and their extracted numbers."""

import pdfplumber
from pathlib import Path
import re


def extract_numbers_from_cell(cell):
    """Extract all numeric values from a cell."""
    if cell is None:
        return []
    cell_str = str(cell)
    numbers = re.findall(r'-?\d+(?:,\d+)*(?:\.\d+)?', cell_str)
    result = []
    for num in numbers:
        try:
            value = float(num.replace(',', ''))
            result.append(value)
        except ValueError:
            pass
    return result


pdf_file = Path("G:/OneDrive - ジェイ・フェニックス・リサーチ株式会社/ドキュメント/4000_営業資料/LSS/ranking/web_search_listed_companies/3174_ハピネス・アンド・デイ/data/pdf/kessantanshin/2026-01-14_3174_happiness&d_2026年8月期_第1四半期決算短信.pdf")

print(f"Opening: {pdf_file.name}\n")

with pdfplumber.open(pdf_file) as pdf:
    page = pdf.pages[0]
    tables = page.extract_tables()

    for i, table in enumerate(tables):
        if not table:
            continue

        print(f"=== Table {i+1} ===")
        print(f"Dimensions: {len(table)} rows × {len(table[0]) if table else 0} cols\n")

        # Show first 5 rows
        for row_idx, row in enumerate(table[:5]):
            numbers = []
            for cell in row:
                nums = extract_numbers_from_cell(cell)
                numbers.extend(nums)

            if numbers:
                print(f"Row {row_idx}: {numbers}")

        print()
