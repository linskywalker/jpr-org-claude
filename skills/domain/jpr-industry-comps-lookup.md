# Industry Comps Lookup Skill

## Purpose

業種分類に基づくComps（比較企業群）リストを、WACCツールのExcelシステムから取得する手順。
**複数の分類体系に対応**。まずユーザーにどの分類で検索するか確認すること。

## When to Use

- IR評価でComps Medianとの比較が必要な時
- 「JPR XX（業種番号）の企業一覧を出して」と言われた時
- 「日経小分類XXXの企業は？」と言われた時
- 「東証業種XXの企業は？」と言われた時
- バリュエーション比較チャート（PER/PBR/EPS等）のComps対象企業を特定する時

## ★ Step 0: 分類体系の確認（MANDATORY）

**必ずユーザーに確認すること**: どの業種分類でCompsを検索するか。

| # | 分類体系 | コード例 | 粒度 | WACCシート |
|---|----------|----------|------|------------|
| 1 | **JPR独自業種** | JPR 87 | ~86業種（JPR独自） | `jpr_ind`, `jpr_nk_match`, `jpr_ind_master` |
| 2 | **日経NEEDS小分類** | 931, 932 | ~250分類（3桁） | `comps` C列(needs_name), `jpr_ind` B列 |
| 3 | **日経NEEDS中分類** | 93x系 | ~50分類 | `comps` or FactSet経由 |
| 4 | **日経NEEDS大分類** | 9xx系 | ~20分類 | `comps` or FactSet経由 |
| 5 | **東証業種（33業種）** | サービス業 | 33業種 | `comps` or 別途TSEデータ |
| 6 | **東証業種（17業種）** | — | 17業種 | 別途TSEデータ |

### 確認テンプレート

ユーザーに以下のように聞く:
```
Comps検索の分類体系を確認させてください:
1. JPR独自業種（例: JPR 87 人材・アウトソーシング）← GCC9BOXで使用
2. 日経NEEDS小分類（例: 931 人材紹介）
3. 日経NEEDS中分類
4. 日経NEEDS大分類
5. 東証33業種（例: サービス業）
6. 東証17業種

どの分類で検索しますか？番号または分類名でお答えください。
```

### 分類体系が不明な場合

- GCC9BOXのPDFに「業界名」として記載されている → **JPR独自業種**
- 3桁数字コードを言われた → **日経小分類**の可能性大
- 「サービス業」「情報・通信業」等の一般名 → **東証33業種**の可能性大
- 迷ったらJPR独自業種（GCC9BOXと一致するため最も実用的）

## Prerequisites

- **マスターファイル**: `WACC_update_20200415.xlsm`
  - **所在地**: `G:\Dropbox\JPR_共有作業\1000_EVATooL\20190107\WACC_update_20200415.xlsm`
  - これが全上場企業(~4,000社)のマスターデータを持つ**最重要ファイル**
- 企業別コピー `WACC_update_20200415_{company_name}_{date}.xlsm` も同じシート構造を持つが、マスターを使うのが最も確実
- Python環境に `xlwings` と `openpyxl` がインストール済み

### 接続方式の自動判定

| 状態 | ライブラリ | 接続方法 |
|------|-----------|----------|
| **Excelで開いている** | `xlwings` | `xw.books['WACC_update_20200415.xlsm']` |
| **閉じている** | `openpyxl` | `load_workbook(path, read_only=True, data_only=True)` |

**自動判定ヘルパー関数**（全スクリプトの先頭で使用）:

```python
import sys
sys.stdout.reconfigure(encoding='utf-8')

WACC_PATH = r'G:\Dropbox\JPR_共有作業\1000_EVATooL\20190107\WACC_update_20200415.xlsm'

def connect_wacc(filename='WACC_update_20200415.xlsm', filepath=WACC_PATH):
    """開いていればxlwings、閉じていればopenpyxlで接続。統一インターフェースを返す。"""
    try:
        import xlwings as xw
        wb = xw.books[filename]
        print(f'[xlwings] Excel開いている: {wb.name}')
        return WaccXlwings(wb)
    except Exception:
        pass

    from openpyxl import load_workbook
    wb = load_workbook(filepath, read_only=True, data_only=True)
    print(f'[openpyxl] ファイル直接読込: {filepath}')
    return WaccOpenpyxl(wb)


class WaccXlwings:
    """xlwings wrapper（Excel開いている時）"""
    def __init__(self, wb):
        self.wb = wb

    def read_range(self, sheet_name, range_str):
        ws = self.wb.sheets[sheet_name]
        return ws.range(range_str).value


class WaccOpenpyxl:
    """openpyxl wrapper（ファイル閉じている時）"""
    def __init__(self, wb):
        self.wb = wb

    def read_range(self, sheet_name, range_str):
        ws = self.wb[sheet_name]
        rows = []
        for row in ws[range_str]:
            rows.append([cell.value for cell in row])
        # 単一セルの場合はリストにしない（xlwingsとの互換性）
        if len(rows) == 1 and len(rows[0]) == 1:
            return rows[0][0]
        return rows
```

## Architecture: 業種分類体系の関係

```
全上場企業 (~4,000社)  ← comps シート
  │
  ├─ 日経NEEDS小分類（3桁, ~250種） ← comps C列 needs_name
  │    ↓ jpr_nk_match で集約
  │    JPR独自業種（1~90+, ~86種） ← GCC9BOXで使用
  │
  ├─ 日経NEEDS中分類（~50種）  ← 小分類の上位グループ
  ├─ 日経NEEDS大分類（~20種）  ← 中分類の上位グループ
  │
  ├─ 東証33業種  ← 東証公式分類
  └─ 東証17業種  ← 33業種の上位グループ
```

**JPR独自業種は日経小分類を独自にグルーピングしたもの**。
日経小分類で検索する場合はマッピング不要で直接compsシートから引ける。

### Key Sheets in WACC Excel

| Sheet | Role | Key Columns |
|-------|------|-------------|
| `comps` | 全企業マスタ(~4,000社) | A:code, B:name, C:needs_name |
| `jpr_nk_match` | 日経小分類 → JPR業種マッピング | A:小分類コード, B:名称, C:jpr_code_add, D:JPR_ind |
| `jpr_ind_master` | JPR業種マスタ(~86業種) | E:JPR業種名, A:JPR_Group |
| `jpr_ind` | 詳細マッピング(~500行) | B:nk_small, C:nikkei名称, E:jpr_code_add, H:JPR, I:name |

## Step-by-Step Procedure

### Route A: JPR独自業種で検索（推奨）

#### Step 1: JPR業種番号の特定

対象企業のJPR業種番号がわからない場合、GCC9BOX PDFまたはExcelの「業界名」欄を確認。

```
例: 87_人材・アウトソーシングサービス → JPR 87
```

#### Step 2: 日経小分類コードの取得

`jpr_nk_match` シートからJPR業種番号に対応する日経小分類コードを取得。

```python
import xlwings as xw

wb = xw.books['WACC_update_20200415.xlsm']  # マスターファイル
ws = wb.sheets['jpr_nk_match']
last_row = ws.range('A1').end('down').row
data = ws.range(f'A2:D{last_row}').value

TARGET_JPR = 87  # 対象JPR業種番号
nk_codes = set()
for row in data:
    if row and row[2]:
        try:
            if int(float(row[2])) == TARGET_JPR:
                nk_codes.add(int(float(row[0])))
                print(f'  小分類 {int(float(row[0]))}: {str(row[1]).strip()}')
        except:
            pass
print(f'日経小分類コード: {nk_codes}')
```

### Step 3: 日経小分類 → needs_name テキストマッピング

`jpr_ind` シートで小分類コード → needs_name テキストの対応を取得。

```python
ws2 = wb.sheets['jpr_ind']
ind_data = ws2.range('A1:L500').value
nk_to_jpr = {}
for row in ind_data[1:]:
    if row and row[1] and row[4]:
        nk_name = str(row[2]).strip() if row[2] else ''
        try:
            jpr_code = int(float(row[4]))
            nk_to_jpr[nk_name] = jpr_code
        except:
            pass
```

### Step 4: compsシートから企業リスト抽出

`comps` シートの needs_name（C列）とマッチングして企業一覧を取得。

```python
ws3 = wb.sheets['comps']
data = ws3.range('A2:C4000').value

companies = []
for row in data:
    if row and row[0] and row[2]:
        needs = str(row[2]).strip()
        jpr = nk_to_jpr.get(needs, None)
        if jpr == TARGET_JPR:
            code = str(int(row[0])) if isinstance(row[0], float) else str(row[0])
            name = str(row[1]).strip() if row[1] else ''
            companies.append((code, name))

print(f'JPR {TARGET_JPR}: {len(companies)}社')
for i, (code, name) in enumerate(sorted(companies), 1):
    print(f'{i:3d}. {code}\t{name}')
```

### Route B: 日経NEEDS小分類で直接検索

日経小分類名（needs_name）がわかっている場合、JPRマッピング不要で直接compsシートから引ける。

```python
# connect_wacc() と read_range() は上記「自動接続」セクション参照
mode, wb = connect_wacc()

TARGET_NEEDS = '人材紹介'  # ← 変更: 日経小分類名（comps C列の値）
data = read_range(mode, wb, 'comps', 'A2:C4000')

companies = []
for row in data:
    if row and row[0] and row[2]:
        needs = str(row[2]).strip()
        if needs == TARGET_NEEDS:
            code = str(int(row[0])) if isinstance(row[0], float) else str(row[0])
            name = str(row[1]).strip() if row[1] else ''
            companies.append((code, name))

print(f'日経小分類「{TARGET_NEEDS}」: {len(companies)}社')
for i, (code, name) in enumerate(sorted(companies), 1):
    print(f'{i:3d}. {code}\t{name}')

if mode == 'openpyxl': wb.close()
```

### Route C: 東証業種・日経大分類/中分類で検索

東証33業種や日経大分類/中分類の場合、compsシートに直接列がない場合がある。
対応方法:
1. **compsシートに該当列があるか確認**（シートの全列ヘッダーを読む）
2. **ない場合**: FactSetデータまたは別途TSEの業種一覧CSVと突合
3. **日経中分類**: 小分類コードの上位グループ（例: 93x = 人材系）で小分類をまとめて検索

```python
# connect_wacc() と read_range() は上記「自動接続」セクション参照
mode, wb = connect_wacc()

TARGET_PREFIX = '93'  # 人材系（931,932,933,...）

ind_data = read_range(mode, wb, 'jpr_ind', 'A1:L500')
target_names = set()
for row in ind_data[1:]:
    if row and row[1]:
        nk_code = str(int(float(row[1]))) if isinstance(row[1], float) else str(row[1])
        if nk_code.startswith(TARGET_PREFIX):
            nk_name = str(row[2]).strip() if row[2] else ''
            if nk_name:
                target_names.add(nk_name)
                print(f'  小分類 {nk_code}: {nk_name}')

# 続いてcompsシートから該当企業を抽出（Route Bと同様）
if mode == 'openpyxl': wb.close()
```

---

## Complete One-Shot Script (Route A: JPR独自業種)

**Excel開いていても閉じていても動作する。**

```python
import sys
sys.stdout.reconfigure(encoding='utf-8')

WACC_PATH = r'G:\Dropbox\JPR_共有作業\1000_EVATooL\20190107\WACC_update_20200415.xlsm'
TARGET_JPR = 87  # ← 変更: 対象JPR業種番号

# === 自動接続: 開いていればxlwings、閉じていればopenpyxl ===
def connect_wacc():
    try:
        import xlwings as xw
        wb = xw.books['WACC_update_20200415.xlsm']
        print(f'[xlwings] Excel開いている: {wb.name}')
        return 'xlwings', wb
    except Exception:
        pass
    from openpyxl import load_workbook
    wb = load_workbook(WACC_PATH, read_only=True, data_only=True)
    print(f'[openpyxl] ファイル直接読込: {WACC_PATH}')
    return 'openpyxl', wb

def read_range(mode, wb, sheet_name, range_str):
    """xlwings/openpyxl両対応のrange読み込み"""
    if mode == 'xlwings':
        return wb.sheets[sheet_name].range(range_str).value
    else:
        ws = wb[sheet_name]
        return [[cell.value for cell in row] for row in ws[range_str]]

mode, wb = connect_wacc()

# Step 1: jpr_ind → needs_name -> JPR code mapping
ind_data = read_range(mode, wb, 'jpr_ind', 'A1:L500')
nk_to_jpr = {}
for row in ind_data[1:]:
    if row and row[1] and row[4]:
        nk_name = str(row[2]).strip() if row[2] else ''
        try:
            nk_to_jpr[nk_name] = int(float(row[4]))
        except:
            pass

# Step 2: comps → filter by JPR code
data = read_range(mode, wb, 'comps', 'A2:C4000')
companies = []
for row in data:
    if row and row[0] and row[2]:
        needs = str(row[2]).strip()
        if nk_to_jpr.get(needs) == TARGET_JPR:
            code = str(int(row[0])) if isinstance(row[0], float) else str(row[0])
            name = str(row[1]).strip() if row[1] else ''
            companies.append((code, name))

# Step 3: JPR業種名を取得
master_data = read_range(mode, wb, 'jpr_ind_master', 'A1:F100')
jpr_name = ''
for row in master_data[1:]:
    if row and row[0]:
        try:
            if int(float(row[0])) == TARGET_JPR:
                jpr_name = str(row[4]).strip()
                break
        except:
            pass

print(f'=== JPR {TARGET_JPR}「{jpr_name}」{len(companies)}社 ===')
for i, (code, name) in enumerate(sorted(companies), 1):
    print(f'{i:3d}. {code}\t{name}')

# openpyxlの場合はcloseが必要
if mode == 'openpyxl':
    wb.close()
```

## JPR 87 Example Output

JPR 87 = 「人材・アウトソーシングサービス」100社
- 日経小分類: 903(警備), 931(人材紹介), 932(人材派遣・事務), 933(人材派遣・専門), 943(製造受託), 944(営業支援)
- 代表企業: リクルートHD(6098), セコム(9735), パーソルHD(2181), テクノプロHD(6028)

## Important Notes

- **★最重要ファイル**: `G:\Dropbox\JPR_共有作業\1000_EVATooL\20190107\WACC_update_20200415.xlsm` — これがマスター。全上場企業(~4,000社)のcomps/jpr_ind/jpr_ind_master/jpr_nk_matchシートを持つ。**まずこのファイルを探すこと。**
- **開いていても閉じていてもOK**: Excelで開いている場合はxlwings、閉じている場合はopenpyxl（read_only=True）で読み込む。上記`connect_wacc()`ヘルパーで自動判定。
- **企業別コピー**: `WACC_update_20200415_{company_name}_{date}.xlsm` はマスターのコピーで企業固有データが追加されたもの。マスターと同じシート構造。
- **Comps Median計算時**: 対象企業自身（例:9252）はMedianから除外。データ欠損企業も除外されるため、実際のComps数は総数より少なくなる（例:100社→98社）。
- **ファイル所在地**: `G:\Dropbox\JPR_共有作業\1000_EVATooL\20190107\`

## JPR分類の設計思想と注意点

### JPR独自業種とは

JPR独自業種分類は、日経NEEDS小分類（約250種）をJPR独自の視点で約86業種に再グルーピングしたもの。
GCC9BOXの業界分類として使用され、Comps Median算出の母集団を定義する。

### 設計思想: 「広義のビジネスモデル類似性」

JPRの分類は東証や日経の「製品・サービス別」分類と異なり、**ビジネスモデルの類似性**で企業をグルーピングする。
そのため、異なる業界に見える企業が同じJPR業種に入ることがある。

### 具体例: JPR 87「人材・アウトソーシングサービス」

| 日経小分類 | コード | 含まれる理由 | 企業例 |
|-----------|--------|-------------|--------|
| 警備 | 903 | 人的サービスの外部提供 | セコム(9735), ALSOK(2331) |
| 人材紹介 | 931 | 人材マッチング | JAC(2124), ディップ(2379) |
| 人材派遣・事務 | 932 | 人材派遣 | パーソルHD(2181), パソナ(2168) |
| 人材派遣・専門 | 933 | 技術者派遣 | テクノプロHD(6028), メイテック(9744) |
| 営業支援 | 944 | 営業アウトソーシング | **ラストワンマイル(9252)**, PR TIMES(3922) |
| **製造受託** | **943** | **製造アウトソーシング(EMS/OEM)** | **菊池製作所(3444), 放電精密(6469), カーリット(4275)** |

### ★注意: 製造受託企業の混在

日経小分類「製造・開発・検査受託」（コード943）は製造業の受託加工を指し、JPRではこれを広義のアウトソーシングと位置づけてJPR 87に含めている。

**影響を受ける企業（7社）:**
菊池製作所(3444), カーリット(4275), ホッカンHD(5902), 放電精密加工研究所(6469), UMCエレクトロニクス(6615), テラプローブ(6627), 大日光エンジニアリング(6635)

**Comps Median算出への影響:**
- これら製造業7社の財務特性（利益率、成長率、PER等）は人材派遣・営業支援企業と異なる場合がある
- JPR 87のComps Median（100社ベース）はこれら製造業も含んだ値
- より厳密な比較が必要な場合は、日経小分類「営業支援」（18社）や手動でCompsを絞り込むことを検討

### 分類体系の比較まとめ

| 分類 | 9252の所属 | 母数 | 特徴 |
|------|-----------|------|------|
| JPR 87 | 人材・アウトソーシング | ~100社 | 広義、製造受託含む、Median安定 |
| 日経小分類944 | 営業支援 | 18社 | 狭義、事業類似性高い、母数少ない |
| 東証33業種 | サービス業 | 数百社 | 非常に広義、異質な企業多数 |

**推奨**: 目的に応じて使い分ける。
- **バリュエーション比較** → JPR 87（統計的安定性）
- **事業戦略比較** → 日経小分類944（事業類似性）
- **規制・開示比較** → 東証33業種（東証の公式分類）

## Related Skills

- `edinet-code-format.md` - EDINET証券コード変換
- `excel-workflow.md` - xlwings操作全般

---
Created: 2026-03-06
Updated: 2026-03-06 (JPR分類の設計思想・注意点を追加)
Purpose: 業種分類体系に基づくComps企業リスト取得手順の標準化
