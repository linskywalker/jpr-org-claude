import xlwings as xw

excel_file = "G:\\OneDrive - ジェイ・フェニックス・リサーチ株式会社\\ドキュメント\\1000_company_report_consulting\\3174_ハピネス・アンド・ディ\\1100_Excel\\3174_Happiness-d_QA_AnalystReport_LangChange2_20260127.xlsm"

try:
    app = xw.apps.active
    wb = app.books.open(excel_file)
    ws = wb.sheets['Sheet1']

    print("=== Source Data (F2:O3 - first 2 rows) ===")
    source = ws.range('F2:O3').value
    for i, row in enumerate(source):
        print(f"Row {i+2}: {row}")

    print("\n=== Calculated Data (H20:O21 - first 2 rows) ===")
    result = ws.range('H20:O21').value
    for i, row in enumerate(result):
        print(f"Row {i+20}: {row}")

    print("\n[OK] Verification complete")

except Exception as e:
    print(f"[X] Error: {e}")
    import traceback
    traceback.print_exc()
