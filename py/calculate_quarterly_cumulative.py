#!/usr/bin/env python3
"""
calculate_quarterly_cumulative.py

Extracts income statement data from financial analysis PDFs,
calculates quarterly standalone figures from cumulative data,
and populates Excel analyst report.

Usage:
    python calculate_quarterly_cumulative.py <excel_file_path>
"""

import sys
import re
from pathlib import Path

try:
    import xlwings as xw
    XLWINGS_AVAILABLE = True
except ImportError:
    XLWINGS_AVAILABLE = False
    print("[!] xlwings not installed. Install with: pip install xlwings")

try:
    import pdfplumber
    PDF_LIBRARY = 'pdfplumber'
except ImportError:
    try:
        from PyPDF2 import PdfReader
        PDF_LIBRARY = 'pypdf2'
    except ImportError:
        PDF_LIBRARY = None


def extract_company_info(excel_path):
    """
    Extract company code and name from Excel filename.

    Example: 3174_Happiness-d_QA_AnalystReport_LangChange2_20260127.xlsm
    Returns: ('3174', 'Happiness-d')
    """
    filename = Path(excel_path).stem
    match = re.match(r'^(\d+)_([^_]+)', filename)
    if match:
        return match.group(1), match.group(2)
    return None, None


def find_pdf_directory(company_code, company_name, base_path):
    """
    Locate the kessantanshin PDF directory for the company.

    Args:
        company_code: Company stock code (e.g., '3174')
        company_name: Company name (e.g., 'Happiness-d' or 'ハピネス・アンド・デイ')
        base_path: Base OneDrive path

    Returns:
        Path to kessantanshin directory or None
    """
    # Try different naming patterns
    patterns = [
        f"{company_code}_{company_name}",
        f"{company_code}_{company_name.replace('-', '')}",
        f"{company_code}_*",  # Wildcard for fuzzy matching
    ]

    lss_base = base_path / "4000_営業資料" / "LSS" / "ranking" / "web_search_listed_companies"

    if not lss_base.exists():
        print(f"[!] LSS base directory not found: {lss_base}")
        return None

    # Search for company directory
    for pattern in patterns:
        matches = list(lss_base.glob(pattern))
        if matches:
            # Found company directory, now find kessantanshin subdir
            for company_dir in matches:
                kessantanshin_dir = company_dir / "data" / "pdf" / "kessantanshin"
                if kessantanshin_dir.exists():
                    return kessantanshin_dir

    return None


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
            # Filter out years (2020-2030 range)
            if not (2020 <= abs(value) <= 2030 and value == int(value)):
                result.append(value)
        except ValueError:
            pass
    return result


def extract_income_statement_from_pdf(pdf_path):
    """
    Extract income statement data from PDF.

    Returns:
        dict with P/L values or None
    """
    if PDF_LIBRARY is None:
        print("[!] PDF library not installed. Install pdfplumber")
        return None

    print(f"  Extracting: {pdf_path.name}")

    try:
        if PDF_LIBRARY == 'pdfplumber':
            with pdfplumber.open(pdf_path) as pdf:
                if len(pdf.pages) < 1:
                    print("  [X] No pages in PDF")
                    return None

                page = pdf.pages[0]
                tables = page.extract_tables()

                # Find table with largest financial values (revenue)
                best_values = None
                max_revenue = 0

                for table in tables:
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
                            # Filter significant values
                            values = [n for n in all_numbers if abs(n) > 10]
                            best_values = values

                if not best_values or max_revenue == 0:
                    print("  [X] No P/L data found")
                    return None

                # Extract current period values (first occurrence typically)
                # Assume first large value is current period revenue
                result = {
                    'revenue': best_values[0] if best_values else 0,
                    'all_values': best_values[:10]
                }

                print(f"  [OK] Revenue: {result['revenue']}")
                return result

        else:
            print("  [!] Only pdfplumber is supported for structured extraction")
            return None

    except Exception as e:
        print(f"  [X] Error extracting PDF: {e}")
        import traceback
        traceback.print_exc()
        return None


def calculate_quarterly_from_cumulative(cumulative_data):
    """
    Convert cumulative figures to quarterly standalone.

    Args:
        cumulative_data: List of cumulative values [Q1, Q2, Q3, ..., Q8]

    Returns:
        List of quarterly values
    """
    if not cumulative_data or len(cumulative_data) != 8:
        return None

    quarterly = [cumulative_data[0]]  # Q1 = Cumulative Q1

    for i in range(1, 8):
        # Q[n] = Cumulative[n] - Cumulative[n-1]
        quarterly_value = cumulative_data[i] - cumulative_data[i-1]
        quarterly.append(quarterly_value)

    return quarterly


def read_cumulative_from_excel(excel_path):
    """
    Read cumulative data from Excel range F2:O31 using xlwings.

    This is a fallback method if PDF extraction is not available.

    Returns:
        List of lists (12 rows × 8 columns) or None
    """
    if not XLWINGS_AVAILABLE:
        print("[X] xlwings is required. Install with: pip install xlwings")
        return None

    app = None
    wb = None

    try:
        # Try to use existing Excel instance first, otherwise create new one
        try:
            app = xw.apps.active
            print("[*] Using existing Excel instance")
        except:
            app = xw.App(visible=False)
            print("[*] Created new Excel instance")

        wb = app.books.open(excel_path)
        ws = wb.sheets['Sheet1']

        # Read cumulative data from F2:O31
        # xlwings uses 1-based indexing, so F2:O31 is straightforward
        cumulative_range = ws.range('F2:O31').value

        # Convert to list of lists and handle None values
        cumulative_data = []
        for row in cumulative_range[:12]:  # Only first 12 rows
            row_data = []
            for cell_value in row:
                # Convert to float, default to 0 if None or non-numeric
                try:
                    row_data.append(float(cell_value) if cell_value is not None else 0)
                except (ValueError, TypeError):
                    row_data.append(0)
            cumulative_data.append(row_data)

        # Close workbook without saving
        if wb:
            wb.close()

        return cumulative_data

    except Exception as e:
        print(f"[X] Error reading Excel source data: {e}")
        if wb:
            try:
                wb.close()
            except:
                pass
        return None


def write_quarterly_to_excel(excel_path, quarterly_data):
    """
    Write quarterly data to Excel range H20:O31 using xlwings.

    Args:
        excel_path: Path to Excel file
        quarterly_data: List of lists (12 rows × 8 columns)

    Returns:
        Boolean success status
    """
    if not XLWINGS_AVAILABLE:
        print("[X] xlwings is required. Install with: pip install xlwings")
        return False

    app = None
    wb = None

    try:
        # Try to use existing Excel instance first, otherwise create new one
        try:
            app = xw.apps.active
            print("[*] Using existing Excel instance")
        except:
            app = xw.App(visible=False)
            print("[*] Created new Excel instance")

        wb = app.books.open(excel_path)
        ws = wb.sheets['Sheet1']

        # Write to H20:O31 using xlwings
        # xlwings can write the entire 2D array at once
        ws.range('H20').value = quarterly_data

        # Save and close workbook (preserves VBA macros)
        wb.save()
        wb.close()

        print(f"[OK] Wrote quarterly data to Excel range H20:O31")
        return True

    except Exception as e:
        print(f"[X] Error writing to Excel: {e}")
        if wb:
            try:
                wb.close()
            except:
                pass
        return False


def main(excel_file):
    """Main execution function."""
    excel_path = Path(excel_file)

    # Validate Excel file exists
    if not excel_path.exists():
        print(f"[X] Excel file not found: {excel_path}")
        return 1

    print(f"\n=== Quarterly/Cumulative Calculator ===")
    print(f"Excel file: {excel_path.name}\n")

    # Extract company information
    company_code, company_name = extract_company_info(excel_path)
    if not company_code:
        print("[!] Could not extract company code from filename")
        print("  Using fallback: reading from Excel F2:O31 range")
    else:
        print(f"Company: {company_code} - {company_name}")

        # Find PDF directory
        base_path = Path("G:/OneDrive - ジェイ・フェニックス・リサーチ株式会社/ドキュメント")
        pdf_dir = find_pdf_directory(company_code, company_name, base_path)

        if pdf_dir:
            print(f"PDF directory: {pdf_dir}")

            # Find kessan tanshin PDFs (quarterly financial reports)
            pdfs = sorted(list(pdf_dir.glob("*決算短信*.pdf")), reverse=True)
            print(f"Found {len(pdfs)} kessan tanshin PDF(s)")

            # Use the 8 most recent quarterly reports
            recent_pdfs = pdfs[:8]
            if len(recent_pdfs) >= 8:
                print(f"[*] Will use 8 most recent reports for cumulative data:")
                for i, pdf in enumerate(recent_pdfs):
                    print(f"  {i+1}. {pdf.name}")

                # TODO: Extract cumulative P/L data from these 8 PDFs
                # For now, fallback to Excel
                print("[!] PDF extraction not yet implemented")
                print("  Using fallback: reading from Excel F2:O31 range")
            else:
                print(f"[!] Need 8 quarterly reports, found only {len(recent_pdfs)}")
                print("  Using fallback: reading from Excel F2:O31 range")
        else:
            print(f"[!] PDF directory not found for company {company_code}")
            print("  Using fallback: reading from Excel F2:O31 range")

    # Fallback: Read cumulative data from Excel
    print("\nReading cumulative data from Excel (F2:O31)...")
    cumulative_data = read_cumulative_from_excel(excel_path)

    if not cumulative_data:
        print("[X] Failed to read source data")
        return 1

    print(f"[OK] Read {len(cumulative_data)} rows of cumulative data")

    # Calculate quarterly from cumulative
    print("\nCalculating quarterly standalone figures...")
    quarterly_data = []
    for i, row_cumulative in enumerate(cumulative_data):
        row_quarterly = calculate_quarterly_from_cumulative(row_cumulative)
        if row_quarterly:
            quarterly_data.append(row_quarterly)
        else:
            print(f"[!] Warning: Row {i+1} calculation failed")
            quarterly_data.append([0] * 8)

    print(f"[OK] Calculated {len(quarterly_data)} rows of quarterly data")

    # Write to Excel
    print("\nWriting quarterly data to Excel (H20:O31)...")
    success = write_quarterly_to_excel(excel_path, quarterly_data)

    if success:
        print(f"\n[OK] Success! Updated: {excel_path.name}")
        return 0
    else:
        print("\n[X] Failed to update Excel file")
        return 1


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python calculate_quarterly_cumulative.py <excel_file_path>")
        print("\nExample:")
        print('  python calculate_quarterly_cumulative.py "G:/OneDrive/.../3174_Happiness-d_QA_AnalystReport.xlsm"')
        sys.exit(1)

    excel_file = sys.argv[1]
    exit_code = main(excel_file)
    sys.exit(exit_code)
