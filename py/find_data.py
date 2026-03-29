import xlwings as xw

excel_file = "G:\\OneDrive - ジェイ・フェニックス・リサーチ株式会社\\ドキュメント\\1000_company_report_consulting\\3174_ハピネス・アンド・ディ\\1100_Excel\\3174_Happiness-d_QA_AnalystReport_LangChange2_20260127.xlsm"

try:
    app = xw.apps.active
    wb = app.books.open(excel_file)
    ws = wb.sheets['Sheet1']

    print("=== Checking F2:O31 to find actual data ===\n")

    data = ws.range('F2:O31').value

    for i, row in enumerate(data[:15]):  # Check first 15 rows
        row_num = i + 2
        # Show first column (label) and first 3 data columns
        label = row[0] if row[0] else "(empty)"
        values = row[1:4]

        # Check if this row has numeric data
        has_numbers = any(isinstance(v, (int, float)) and v not in [None, 2025.02, 2025.05, 2025.08, 2025.11] for v in row[1:])

        marker = " <- DATA?" if has_numbers else ""
        print(f"F{row_num}: {label[:30] if isinstance(label, str) else label} | Values: {values}{marker}")

    print("\n[OK] Search complete")

except Exception as e:
    print(f"[X] Error: {e}")
    import traceback
    traceback.print_exc()
