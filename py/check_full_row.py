import xlwings as xw

excel_file = "G:\\OneDrive - ジェイ・フェニックス・リサーチ株式会社\\ドキュメント\\1000_company_report_consulting\\3174_ハピネス・アンド・ディ\\1100_Excel\\3174_Happiness-d_QA_AnalystReport_LangChange2_20260127.xlsm"

try:
    app = xw.apps.active
    wb = app.books.open(excel_file)
    ws = wb.sheets['Sheet1']

    print("=== Full row data check (Row 4 as example) ===\n")

    # Check row 4 (should be first P/L item)
    row4 = ws.range('A4:Q4').value

    print("Columns A-Q for row 4:")
    cols = ['A', 'B', 'C', 'D', 'E', 'F', 'G', 'H', 'I', 'J', 'K', 'L', 'M', 'N', 'O', 'P', 'Q']
    for i, (col, val) in enumerate(zip(cols, row4)):
        val_str = str(val)[:50] if val else "(empty)"
        print(f"  {col}4: {val_str}")

    print("\n=== Row 20 (target row) ===")
    row20 = ws.range('A20:Q20').value
    for i, (col, val) in enumerate(zip(cols, row20)):
        val_str = str(val)[:50] if val else "(empty)"
        print(f"  {col}20: {val_str}")

    print("\n[OK] Check complete")

except Exception as e:
    print(f"[X] Error: {e}")
    import traceback
    traceback.print_exc()
