---
name: html-logic-chart
description: |
  Build logic chart layouts in HTML using flexbox with arrow connectors.
  Use when users say "logic chart", "flow chart in HTML", "box layout with arrows",
  "connect boxes with triangles", or "presentation page layout".
  Creates A4 landscape pages with content columns, arrow connector columns,
  title bars, bullet points, header/footer bars, and supports 4 directions.
---

# HTML Logic Chart System

Build logic chart layouts inside A4 landscape pages using flexbox and clip-path arrows.

## When to Use

- Creating flow/logic charts in HTML
- Connecting content boxes with directional arrows
- Building presentation pages with visual flow
- A4 landscape page layouts with structured boxes

## Full Page Architecture

```
a4-landscape
├── header          (page title, border-bottom)
├── box07           (top bar — summary/title)
├── box00           (main container, flex row/column)
│   ├── Content Column (flex: 5)
│   ├── Arrow Column   (flex: 1)
│   ├── Content Column (flex: 5)
│   ├── Arrow Column   (flex: 1)
│   └── Content Column (flex: 5)
├── box06           (bottom bar — notes/summary)
└── footer          (copyright, page number)
```

## Instructions

### Step 1: Page skeleton

```html
<div class="a4-landscape">
  <div class="header">Page Title</div>
  <!-- box07: top bar -->
  <!-- box00: main content -->
  <!-- box06: bottom bar -->
  <div class="footer">
    <span>Copyright</span>
    <span>1</span>
  </div>
</div>
```

### Step 2: Top/Bottom bars (box07, box06)

Full-width bars above/below the main chart area.

```html
<!-- Top bar -->
<div class="box07" style="border: 1px solid #000000; margin: 4mm 14mm 4mm 14mm; padding: 2mm; font-size: 20pt;">Title</div>

<!-- Bottom bar -->
<div class="box06" style="border: 1px solid #000000; margin: 4mm 14mm 4mm 14mm; padding: 2mm; font-size: 10pt;">Notes</div>
```

Margin pattern: `top right bottom left` — adjust independently.

### Step 3: Main container (box00)

```html
<!-- Horizontal flow (left-right) -->
<div class="box00" style="border: none; margin: 0 10mm 0 10mm; flex: 1; display: flex; gap: 0; padding: 0 4mm 0 4mm;">
  <!-- columns go here -->
</div>

<!-- Vertical flow (top-bottom) — transposed -->
<div class="box00" style="border: none; margin: 0 10mm 0 10mm; flex: 1; display: flex; flex-direction: column; gap: 0; padding: 0 4mm 0 4mm;">
  <!-- rows go here -->
</div>
```

Margin adjustment when box07/box06 present:
- box00 top margin/padding → 0 (box07's bottom margin handles gap)
- box00 bottom margin/padding → 0 (box06's top margin handles gap)

### Step 4: Content columns with title bar and bullet points

Each content box has: title bar (fixed height) + content area (flex: 1).

```html
<div class="box01" style="flex: 5 1 0; border: 1px solid #000000; margin: 0; min-width: 0; display: flex; flex-direction: column;">
  <!-- Title bar: fixed height, centered, gray background -->
  <div style="margin: 0; padding: 2mm; font-size: 10pt; color: #333333; background: #f2f2f2; flex: none; text-align: center;">Title</div>
  <!-- Content area: bullet points -->
  <div style="flex: 1; margin: 1mm 2mm; font-size: 10pt;">
    <ul style="margin: 0; padding-left: 4mm;">
      <li>Item A</li>
      <li>Item B</li>
      <li>Item C</li>
    </ul>
  </div>
</div>
```

Title bar properties:
- `flex: none` = fixed height (no spring)
- `padding: 2mm`
- `font-size: 10pt` (or 20pt for large titles like box07)
- `color: #333333` = dark gray text
- `background: #f2f2f2` = light gray background
- `text-align: center`

Content area properties:
- `flex: 1` = fill remaining space
- `margin: 1mm 2mm` (top/bottom 1mm, left/right 2mm)
- `font-size: 10pt`
- `<ul>` with `margin: 0; padding-left: 4mm`

### Step 5: Split content columns

**Vertical split (2:1):**
```html
<div class="box03" style="flex: 5 1 0; border: none; display: flex; flex-direction: column; gap: 4mm; margin: 0; min-width: 0;">
  <div class="box03-01" style="flex: 2; border: 1px solid #000000; display: flex; flex-direction: column;">
    <div style="margin: 0; padding: 2mm; font-size: 10pt; color: #333333; background: #f2f2f2; flex: none; text-align: center;">Title</div>
    <div style="flex: 1; margin: 1mm 2mm; font-size: 10pt;"><ul style="margin: 0; padding-left: 4mm;"><li>Item</li></ul></div>
  </div>
  <div class="box03-02" style="flex: 1; border: 1px solid #000000; display: flex; flex-direction: column;">
    <div style="margin: 0; padding: 2mm; font-size: 10pt; color: #333333; background: #f2f2f2; flex: none; text-align: center;">Title</div>
    <div style="flex: 1; margin: 1mm 2mm; font-size: 10pt;"><ul style="margin: 0; padding-left: 4mm;"><li>Item</li></ul></div>
  </div>
</div>
```

**Nested content column (3+1 sub-sections):**
```html
<div class="box02" style="flex: 5 1 0; border: none; display: flex; flex-direction: column; gap: 4mm; margin: 0; min-width: 0;">
  <div class="box02-01" style="flex: 2; border: none; display: flex; flex-direction: column; gap: 4mm; padding: 0;">
    <div class="box02-01-01" style="flex: 1; border: 1px solid #000000; display: flex; flex-direction: column;">
      <div style="margin: 0; padding: 2mm; font-size: 10pt; color: #333333; background: #f2f2f2; flex: none; text-align: center;">Title</div>
      <div style="flex: 1; margin: 1mm 2mm; font-size: 10pt;"><ul style="margin: 0; padding-left: 4mm;"><li>Item</li></ul></div>
    </div>
    <!-- repeat box02-01-02, box02-01-03 with same structure -->
  </div>
  <div class="box02-02" style="flex: 1; border: 1px solid #000000; display: flex; flex-direction: column;">
    <div style="margin: 0; padding: 2mm; font-size: 10pt; color: #333333; background: #f2f2f2; flex: none; text-align: center;">Title</div>
    <div style="flex: 1; margin: 1mm 2mm; font-size: 10pt;"><ul style="margin: 0; padding-left: 4mm;"><li>Item</li></ul></div>
  </div>
</div>
```

### Step 6: Arrow columns

Arrow columns use `clip-path` triangles. **MUST mirror adjacent content column's flex structure and gap.**

**Arrow matching 2:1 split:**
```html
<div style="flex: 1 1 0; border: none; display: flex; flex-direction: column; gap: 4mm; margin: 0; min-width: 0; overflow: hidden;">
  <div style="flex: 2; background: #d0d0d0; clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
  <div style="flex: 1; background: #d0d0d0; clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
</div>
```

**Arrow matching 3+1 nested split:**
```html
<div style="flex: 1 1 0; border: none; display: flex; flex-direction: column; gap: 4mm; margin: 0; min-width: 0; overflow: hidden;">
  <div style="flex: 2; border: none; display: flex; flex-direction: column; gap: 4mm; padding: 0;">
    <div style="flex: 1; background: #d0d0d0; clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
    <div style="flex: 1; background: #d0d0d0; clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
    <div style="flex: 1; background: #d0d0d0; clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
  </div>
  <div style="flex: 1; background: #d0d0d0; clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
</div>
```

## Arrow Directions (clip-path reference)

| Direction | clip-path | Margin | Use |
|-----------|-----------|--------|-----|
| Left ◀ | `polygon(100% 0, 0 50%, 100% 100%)` | `0 4mm` | Horizontal: right→left |
| Right ▶ | `polygon(0 0, 100% 50%, 0 100%)` | `0 4mm` | Horizontal: left→right |
| Down ▼ | `polygon(0 0, 50% 100%, 100% 0)` | `1mm 0` | Vertical: top→bottom |
| Up ▲ | `polygon(0 100%, 50% 0, 100% 100%)` | `1mm 0` | Vertical: bottom→top |

Horizontal arrows: margin left/right. Vertical arrows: margin top/bottom.

## Transposing (Horizontal ↔ Vertical)

To transpose a horizontal chart to vertical:

| Horizontal (row) | Vertical (column) |
|-------------------|-------------------|
| `flex-direction: row` | `flex-direction: column` |
| Column splits (column内) | Row splits (row内) |
| ◀/▶ arrows | ▼/▲ arrows |
| `min-width: 0` | `min-height: 0` |
| `margin: 0 4mm` (left/right) | `margin: 1mm 0` (top/bottom) |

## Reversing Flow Direction

To reverse (e.g., right→left to left→right):
1. Reverse the order of all columns/rows
2. Change arrow direction (◀ → ▶ or ▼ → ▲)

## Required CSS for Ratio Control

```
flex: N 1 0      /* N=ratio, shrink=1, basis=0 (ignore content size) */
min-width: 0     /* Horizontal: allow shrinking below content size */
min-height: 0    /* Vertical: allow shrinking below content size */
overflow: hidden  /* Arrow columns only: clip overflowing content */
```

## Arrow Styling

| Property | Default | Purpose |
|----------|---------|---------|
| `background` | `#d0d0d0` | Arrow color (light gray) |
| `clip-path` | see table | Triangle shape |
| `margin` | `0 4mm` or `1mm 0` | Spacing from content |

Alternative colors: `#4472c4` (blue), `#d0d0d0` (light gray), `#333333` (dark)

## Naming Convention

| Level | Pattern | Example |
|-------|---------|---------|
| Top/Bottom bar | `box06`, `box07` | Full-width bars |
| Container | `box00` | Main flex wrapper |
| Column | `box01`-`box05` | Top-level (odd=content, even=arrow) |
| Section | `boxNN-MM` | `box03-01`, `box03-02` |
| Sub-section | `boxNN-MM-KK` | `box02-01-01` |

## Margin Coordination

When stacking box07 → box00 → box06 vertically:

```
box07: margin: 4mm 14mm 4mm 14mm   (top bar, wider margins)
box00: margin: 0 10mm 0 10mm       (main area, no top/bottom)
       padding: 0 4mm 0 4mm        (internal padding, no top/bottom)
box06: margin: 4mm 14mm 4mm 14mm   (bottom bar, wider margins)
```

Rule: Adjacent margins — set one side to 0, control gap from one box only.

## Advanced: Element Integration (要素統合)

Combine vertical flow (▼) within a column with horizontal flow (◀) to the next column.
Pattern: multiple steps flow top-to-bottom, then the result moves left/right.

### Architecture

```
box05 (arrow ◀)          box02 (content column)
+------------------+     +------------------------+
|                  |     | box02-01 (border)      |
|  One big ◀       |     |  +------------------+  |
|  (flex: 2)       |◀────|  | box02-01-01      |  |
|                  |     |  +------------------+  |
|                  |     |        ▼ (arrow)       |
|                  |     |  +------------------+  |
|                  |     |  | box02-01-02      |  |
+------------------+     |  +------------------+  |
+------------------+     |        ▼ (arrow)       |
|  ◀ (flex: 1)     |     |  +------------------+  |
+------------------+     |  | box02-01-03      |  |
                         |  +------------------+  |
                         +------------------------+
                         | box02-02               |
                         +------------------------+
```

### Key Changes from Standard Layout

1. **Arrow column**: 3 small ◀ → 1 big ◀ (single triangle spanning full height)
2. **Content column**: Insert ▼ arrows between sub-boxes
3. **Parent border**: Add `border: 1px solid #000000` to box02-01 to group the flow
4. **Inner margins**: Boxes get margins to create spacing within the border

### Implementation

**Arrow column (one big triangle instead of three):**
```html
<div class="box05" style="flex: 1 1 0; border: none; display: flex; flex-direction: column; gap: 4mm; margin: 0; min-width: 0; overflow: hidden;">
  <div style="flex: 2; background: #d0d0d0; clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
  <div style="flex: 1; background: #d0d0d0; clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
</div>
```

**Content column with vertical flow:**
```html
<div class="box02-01" style="flex: 2; border: 1px solid #000000; display: flex; flex-direction: column; gap: 0; padding: 0;">
  <!-- First step -->
  <div class="box02-01-01" style="flex: 5 1 0; border: 1px solid #000000; display: flex; flex-direction: column; min-height: 0; margin: 2mm 2mm 0 2mm;">
    <div style="margin: 0; padding: 2mm; font-size: 10pt; color: #333333; background: #f2f2f2; flex: none; text-align: center;">Step 1</div>
    <div style="flex: 1; margin: 1mm 2mm; font-size: 10pt;"><ul style="margin: 0; padding-left: 4mm;"><li>Item</li></ul></div>
  </div>
  <!-- Down arrow -->
  <div style="flex: 1 1 0; background: #d0d0d0; clip-path: polygon(0 0, 50% 100%, 100% 0); margin: 1mm 0; min-height: 0;"></div>
  <!-- Second step -->
  <div class="box02-01-02" style="flex: 5 1 0; border: 1px solid #000000; display: flex; flex-direction: column; min-height: 0; margin: 0 2mm;">
    <div style="margin: 0; padding: 2mm; font-size: 10pt; color: #333333; background: #f2f2f2; flex: none; text-align: center;">Step 2</div>
    <div style="flex: 1; margin: 1mm 2mm; font-size: 10pt;"><ul style="margin: 0; padding-left: 4mm;"><li>Item</li></ul></div>
  </div>
  <!-- Down arrow -->
  <div style="flex: 1 1 0; background: #d0d0d0; clip-path: polygon(0 0, 50% 100%, 100% 0); margin: 1mm 0; min-height: 0;"></div>
  <!-- Third step -->
  <div class="box02-01-03" style="flex: 5 1 0; border: 1px solid #000000; display: flex; flex-direction: column; min-height: 0; margin: 0 2mm 2mm 2mm;">
    <div style="margin: 0; padding: 2mm; font-size: 10pt; color: #333333; background: #f2f2f2; flex: none; text-align: center;">Step 3</div>
    <div style="flex: 1; margin: 1mm 2mm; font-size: 10pt;"><ul style="margin: 0; padding-left: 4mm;"><li>Item</li></ul></div>
  </div>
</div>
```

### Inner Box Margin Pattern

When boxes are inside a bordered parent, use asymmetric margins:

| Position | margin | Reason |
|----------|--------|--------|
| First (top) | `2mm 2mm 0 2mm` | Top + sides, no bottom (arrow below) |
| Middle | `0 2mm` | Sides only (arrows above and below) |
| Last (bottom) | `0 2mm 2mm 2mm` | Sides + bottom, no top (arrow above) |

### Use Cases

- **Process flow**: Step 1 → Step 2 → Step 3 → Output
- **ROIC decomposition**: Revenue → Cost → Profit → ROIC
- **Decision cascade**: Analyze → Decide → Execute → Review
- **Data pipeline**: Input → Transform → Validate → Output

## Advanced: Equal-Height Grid Layout (均等高さグリッドレイアウト)

When all bordered boxes must be the **same height** regardless of column structure (e.g., 1 box, 2 boxes, 4 boxes in different columns), use **CSS Grid** instead of flexbox for box00.

### Why Flexbox Can't Do This

Flexbox columns stretch to the same total height, but boxes **within** different columns can't be equal when columns have different numbers of boxes. CSS Grid with shared rows solves this.

### Architecture

```
     col1(5fr) col2(1fr) col3(5fr)  col4(1fr) col5(5fr)
row1 ┌──────┐            ┌───────┐  ┌──◀──┐   ┌───────┐
     │box01 │            │box03  │  │     │   │box02  │
row2 │(center│  ◀ half   │  .01  │  └─────┘   │  .01  │
     │ all 4)│  height   │(center│  ┌──◀──┐   ├───────┤
row3 │      │            │rows1-2)│  │     │   │box02  │
     │      │            ├───────┤  │     │   │  .02  │
row4 └──────┘            │box03  │  └─────┘   ├───────┤
                         │  .02  │  ┌──◀──┐   │box02  │
                         │(center│  │     │   │  .03  │
                         │rows3-4)│  └─────┘   ├───────┤
                         └───────┘  ┌──◀──┐   │box02  │
                                    │     │   │  .04  │
                                    └─────┘   └───────┘
```

### Key Properties

| Property | Value | Purpose |
|----------|-------|---------|
| `display` | `grid` | Enable grid layout |
| `grid-template-columns` | `5fr 1fr 5fr 1fr 5fr` | Same ratio as flexbox |
| `grid-template-rows` | `repeat(4, 1fr)` | N rows = max boxes per column |
| `row-gap` | `4mm` | Vertical spacing between rows |
| `column-gap` | `0` | No horizontal gap (arrows provide spacing) |
| `align-self: center` | on multi-row boxes | Center in spanned area |

### Implementation

**box00 container (grid):**
```html
<div class="box00" style="border: none; margin: 0 10mm 0 10mm; flex: 1;
  display: grid; grid-template-columns: 5fr 1fr 5fr 1fr 5fr;
  grid-template-rows: repeat(4, 1fr); row-gap: 4mm; column-gap: 0; padding: 0 4mm;">
```

**box01 (single box, centered across all rows):**
```html
<div class="box01" style="grid-column: 1; grid-row: 1 / 5; align-self: center;
  border: 1px solid #000000; display: flex; flex-direction: column;">
  <div style="margin: 0; padding: 2mm; font-size: 10pt; color: #333333; background: #f2f2f2; flex: none; text-align: center;">Title</div>
  <div style="flex: 1; margin: 1mm 2mm; font-size: 10pt;"><ul style="margin: 0; padding-left: 4mm;"><li>Item</li></ul></div>
</div>
```

**Left arrow (half height, centered):**
```html
<div style="grid-column: 2; grid-row: 2 / 4; background: #d0d0d0;
  clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
```

**box03 (2 boxes, centered in 2-row spans):**
```html
<div class="box03-01" style="grid-column: 3; grid-row: 1 / 3; align-self: center;
  border: 1px solid #000000; display: flex; flex-direction: column;">...</div>
<div class="box03-02" style="grid-column: 3; grid-row: 3 / 5; align-self: center;
  border: 1px solid #000000; display: flex; flex-direction: column;">...</div>
```

**Right arrows (2-row spans, matching box03 positions):**
```html
<div style="grid-column: 4; grid-row: 1 / 3; background: #d0d0d0;
  clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
<div style="grid-column: 4; grid-row: 3 / 5; background: #d0d0d0;
  clip-path: polygon(100% 0, 0 50%, 100% 100%); margin: 0 4mm;"></div>
```

**box02 (4 boxes, one per row):**
```html
<div class="box02-01" style="grid-column: 5; grid-row: 1; border: 1px solid #000000; ...">...</div>
<div class="box02-02" style="grid-column: 5; grid-row: 2; border: 1px solid #000000; ...">...</div>
<div class="box02-03" style="grid-column: 5; grid-row: 3; border: 1px solid #000000; ...">...</div>
<div class="box02-04" style="grid-column: 5; grid-row: 4; border: 1px solid #000000; ...">...</div>
```

### Grid Placement Rules

| Element | grid-row | align-self | Why |
|---------|----------|------------|-----|
| Single box (1 in column) | `1 / 5` (all rows) | `center` | Centered between all |
| 2 boxes in column | `1 / 3`, `3 / 5` | `center` | Centered in each half |
| 4 boxes in column | `1`, `2`, `3`, `4` | (default stretch) | One per row |
| Arrow (convergence) | `2 / 4` (half) | (default stretch) | Centered, half height |
| Arrow (2-to-1) | `1 / 3`, `3 / 5` | (default stretch) | Match target box span |

### Flow Logic

```
box02.01 ──┐
           ├──◀──→ box03.01 ──┐
box02.02 ──┘                  │
                              ├──◀──→ box01
box02.03 ──┐                  │
           ├──◀──→ box03.02 ──┘
box02.04 ──┘
```

- Right arrows (col4): 2-row span = "2 inputs merge into 1"
- Left arrow (col2): half height = "2 streams converge to center"
- `align-self: center` = box sits at arrow tip

### When to Use Grid vs Flexbox

| Requirement | Use |
|-------------|-----|
| Boxes have different heights per column | **Flexbox** (standard) |
| All boxes must be same height | **CSS Grid** (this pattern) |
| Arrows must align with box centers | **CSS Grid** + `align-self: center` |
| Simple linear flow | **Flexbox** (simpler) |

## Interactive Builder: Question Flow (質問フロー)

When a user wants to create a logic chart, ask these questions **in order** to build the layout step by step.

### Phase 1: Overall Structure (全体構造)

```
Q1: フローの方向は？
    → 左から右 (left-to-right ▶)
    → 右から左 (right-to-left ◀)
    → 上から下 (top-to-bottom ▼)
    → 下から上 (bottom-to-top ▲)

    決定事項: flex-direction (row/column) + clip-path方向
```

```
Q2: メインの階層（ステージ）はいくつ？
    → 例: 3段階 (Input → Process → Output)
    → 例: 4段階 (Analyze → Plan → Execute → Review)
    → 例: 5段階

    決定事項: Content Column の数 = N、Arrow Column の数 = N-1
```

```
Q3: 各階層のサイズ比率は？
    → 均等 (全部同じ flex)
    → カスタム (例: 3:5:3 — 中央が大きい)

    決定事項: 各Content Columnの flex値
```

```
Q4: ヘッダーバー（box07）は必要？
    → はい → タイトルテキストは？ フォントサイズは？
    → いいえ

Q5: フッターバー（box06）は必要？
    → はい → テキストは？
    → いいえ
```

### Phase 2: Each Stage Detail (各階層の詳細構造)

**階層ごとに繰り返す:**

```
Q6: 階層N の内部構造は？
    → (a) 単体ボックス (分割なし)
    → (b) 縦分割 (上下に分ける) → 比率は？ (例: 2:1, 1:1, 3:1)
    → (c) 横分割 (左右に分ける) → 比率は？
    → (d) ネスト (分割の中をさらに分割)
```

```
Q7: (ネストの場合) 分割した中をさらに分割する？
    → 上部を3分割 (例: box02-01-01, 02, 03)
    → 下部を2分割
    → 分割しない

    決定事項: 子ボックスの数と flex比率
```

```
Q8: 各ボックスにタイトルバーは必要？
    → はい → タイトルテキスト、フォントサイズ (default: 10pt)
    → いいえ

Q9: 各ボックスに箇条書きコンテンツは必要？
    → はい → アイテム数 (default: 3)
    → いいえ (空のまま)
```

### Phase 3: Arrow Configuration (矢印の設定)

```
Q10: 矢印の対応関係は？
     → (a) 1対1: 各ボックスに1つの矢印 (default)
     → (b) 統合: 複数ボックスから1つの大きな矢印 (要素統合パターン)
     → (c) 混合: 一部は1対1、一部は統合

     決定事項: Arrow Columnの内部構造
```

```
Q11: (統合の場合) 内部にフロー矢印（▼/▶）を入れる？
     → はい → ボックス間に▼を挿入、親にborderを追加
     → いいえ

     決定事項: 要素統合パターンの適用
```

```
Q12: 矢印の色は？
     → 薄い灰色 #d0d0d0 (default, subtle)
     → 青 #4472c4 (matches section titles)
     → 濃い灰色 #333333 (strong)
     → カスタム色
```

### Phase 4: Styling (スタイリング)

```
Q13: 矢印のマージンは？
     → 横矢印: 左右マージン (default: 4mm)
     → 縦矢印: 上下マージン (default: 1mm)

Q14: Content:Arrow の幅比率は？
     → 5:1 (default — 太い柱に細い矢印)
     → 3:1 (矢印が少し目立つ)
     → カスタム
```

### Question Flow Decision Tree

```
START
  │
  ├─ Q1: Direction ──────────────── flex-direction + clip-path
  ├─ Q2: How many stages ────────── N content columns
  ├─ Q3: Stage size ratio ───────── flex values
  ├─ Q4: Header bar? ────────────── box07
  ├─ Q5: Footer bar? ────────────── box06
  │
  │  ┌─ FOR EACH STAGE (i = 1..N):
  │  ├─ Q6: Internal structure ──── single / split / nested
  │  ├─ Q7: Sub-split detail ────── child boxes + ratios
  │  ├─ Q8: Title bars? ─────────── title div per box
  │  └─ Q9: Bullet content? ─────── ul/li content
  │
  ├─ Q10: Arrow mapping ─────────── 1:1 / integrated / mixed
  ├─ Q11: Internal flow arrows? ── ▼ between sub-boxes
  ├─ Q12: Arrow color ───────────── background color
  ├─ Q13: Arrow margins ─────────── margin values
  └─ Q14: Content:Arrow ratio ───── flex ratio

  → GENERATE HTML
```

### Quick Presets (プリセット)

For common patterns, skip the full question flow:

| Preset | Description | Stages | Structure |
|--------|-------------|--------|-----------|
| **simple-3** | 3-stage linear flow | 3 | single → single → single |
| **decompose** | Decomposition tree | 3 | single ◀ split(2:1) ◀ nested(3+1) |
| **process-integrate** | Steps merge to output | 3 | single ◀ single ◀ nested(3↓+1) with integration |
| **bidirectional** | Two directions on one page | 5 | nested ▶ arrows ▶ single ◀ arrows ◀ nested |
| **vertical-cascade** | Top-down decision flow | 4 | single ▼ single ▼ split(1:1) ▼ single |

**Usage:** User says "simple-3 プリセットで" → skip questions, generate directly.

### Example Conversation

```
AI: ロジックチャートを作りましょう。
    Q1: フローの方向は？ (左→右 / 右→左 / 上→下 / 下→上)

User: 右から左

AI: Q2: メインの階層はいくつですか？ (例: 3段階)

User: 3段階

AI: Q3: 各階層のサイズ比率は？ (均等 or カスタム)

User: 均等

AI: Q4: ヘッダーバーは必要ですか？

User: はい、「GCC Value Creation」で

AI: Q5: フッターバーは必要ですか？

User: いいえ

AI: 階層1（右端）の内部構造は？
    (a) 単体 (b) 縦分割 (c) 横分割 (d) ネスト

User: ネスト、3つのステップ + まとめ1つ

AI: 階層2（中央）は？

User: 縦分割 2:1

AI: 階層3（左端・出力）は？

User: 単体

AI: 矢印は1対1？統合？

User: 階層1→2は統合（3つが1つに）、階層2→3は1対1

AI: [HTMLを生成]
```

## Troubleshooting

### Arrows don't align with content boxes
- Arrow column MUST have same `flex` ratios and `gap` as adjacent content column

### Ratio not working (columns not 5:1:5:1:5)
- Use `flex: 5 1 0` not `flex: 5` (flex-basis must be 0)
- Add `min-width: 0` (horizontal) or `min-height: 0` (vertical)
- Add `overflow: hidden` to arrow columns

### Gap between boxes despite gap:0
- Check parent `gap` first (not child `margin`)
- Parent `gap` controls child spacing, independent of child margin

### Content overflows narrow arrow columns
- Add `overflow: hidden` to arrow column
- Use small `font-size` (6pt) if text needed in narrow columns
