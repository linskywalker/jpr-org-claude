#!/usr/bin/env python3
"""
extract_pl_final.py

Extract P/L cumulative data from kessan tanshin PDFs.
Focus on extracting revenue and key profit figures.
"""

import pdfplumber
from pathlib import Path
import re


def extract_numbers_from_text(text):
    """Extract numbers from text, handling Japanese formatting."""
    if not text:
        return []
    # Match numbers with commas: 1,815 or negative: △138 or -138
    numbers = re.findall(r'[△-]?\d+(?:,\d+)*(?:\.\d+)?', str(text))
    result = []
    for num in numbers:
        try:
            # Remove △ symbol (Japanese minus) and commas
            cleaned = num.replace('△', '-').replace(',', '')
            value = float(cleaned)
            # Filter out years (2024-2026 range) and very small percentages
            if not (2020 <= abs(value) <= 2030 and value == int(value)):
                result.append(value)
        except ValueError:
            pass
    return result


def extract_pl_from_kessan_tanshin(pdf_path):
    """
    Extract P/L data from kessan tanshin PDF.

    Returns:
        dict with {revenue, operating_profit, ordinary_profit, net_profit} or None
    """
    print(f"\n[*] {pdf_path.name}")

    try:
        with pdfplumber.open(pdf_path) as pdf:
            page = pdf.pages[0]
            tables = page.extract_tables()

            # Find table with largest financial values
            best_values = None
            max_revenue = 0

            for table_idx, table in enumerate(tables):
                if not table or len(table) < 2:
                    continue

                # Extract all numbers from all cells
                all_numbers = []
                for row in table:
                    for cell in row:
                        numbers = extract_numbers_from_text(cell)
                        all_numbers.extend(numbers)

                # Look for revenue-like numbers (> 1000 million yen)
                revenues = [n for n in all_numbers if n > 1000]
                if revenues:
                    table_max_revenue = max(revenues)
                    if table_max_revenue > max_revenue:
                        max_revenue = table_max_revenue
                        # Extract P/L items: Look for pattern of large positive (revenue)
                        # followed by smaller values (profits/losses)
                        values = [n for n in all_numbers if abs(n) > 10]  # Filter noise
                        best_values = values

            if not best_values or max_revenue == 0:
                print("  [X] No P/L data found")
                return None

            # Try to identify key P/L items from the extracted values
            # Typically: revenue (largest), then operating profit, ordinary profit, net profit
            result = {
                'revenue': max_revenue,
                'values': best_values[:10]  # Take first 10 significant values
            }

            print(f"  [OK] Revenue: {max_revenue}, Values: {len(best_values)}")
            return result

    except Exception as e:
        print(f"  [X] Error: {e}")
        return None


if __name__ == "__main__":
    # Test with a few PDFs
    base_dir = Path("G:/OneDrive - ジェイ・フェニックス・リサーチ株式会社/ドキュメント/4000_営業資料/LSS/ranking/web_search_listed_companies/3174_ハピネス・アンド・デイ/data/pdf/kessantanshin")

    pdfs = sorted(list(base_dir.glob("*決算短信*.pdf")), reverse=True)[:3]  # Test with 3 most recent

    print("=== Testing P/L Extraction ===\n")

    for pdf in pdfs:
        result = extract_pl_from_kessan_tanshin(pdf)
        if result:
            print(f"    Revenue: {result['revenue']}")
            print(f"    First 5 values: {result['values'][:5]}\n")
