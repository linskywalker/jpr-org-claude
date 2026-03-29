import xlwings as xw
import sys

excel_file = sys.argv[1] if len(sys.argv) > 1 else None

if not excel_file:
    print("Usage: python test_xlwings.py <excel_file>")
    sys.exit(1)

print(f"Opening: {excel_file}")

try:
    # Try existing instance
    try:
        app = xw.apps.active
        print("[*] Using existing Excel instance")
    except:
        app = xw.App(visible=True)  # Visible for testing
        print("[*] Created new Excel instance")

    wb = app.books.open(excel_file)
    ws = wb.sheets['Sheet1']

    print(f"[OK] Opened workbook")

    # Read F2:F11 (first column, 10 rows)
    test_range = ws.range('F2:F11').value
    print(f"[OK] Read F2:F11: {test_range[:5]}...")  # Show first 5

    # Don't close - leave open for inspection
    print("[*] Workbook is open. Close manually when done.")

except Exception as e:
    print(f"[X] Error: {e}")
    import traceback
    traceback.print_exc()
