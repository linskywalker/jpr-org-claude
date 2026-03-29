# Tree Decomposition Chart Pattern (Mandatory)

## MANDATORY: Use this pattern for all hierarchical decomposition charts in HTML

**This rule applies to ALL HTML files with tree/decomposition visuals under G:\**

## When to Use

- WACC decomposition (WACC → COE/COD → detail components)
- ROIC decomposition (ROIC → NOPAT/IC → sub-components)
- Revenue/cost waterfall breakdowns
- Any parent → children → grandchildren tree structure on A4 landscape

## Architecture: CSS Grid Tree

```
col1(22mm)  col2(10mm)   col3(40mm)  col4(10mm)  col5(1fr)
 ┌──────┐   ┌────────┐   ┌────────┐   ┌──────┐   ┌─────────────┐
 │      │   │  br1-h │   │  COE   │   │ br2  │   │ detail-1    │
 │      │   │  ┬     │   │  box   │   │ ──── │   ├─────────────┤
 │ WACC │   │  │     │   │ (span  │   │ br2  │   │ detail-2    │
 │ box  │───│──┤     │───│ row    │   │ ──── │   ├─────────────┤
 │      │   │  │     │   │ 1-4)   │   │ br2  │   │ detail-3    │
 │      │   │  │     │   │        │   │ ──── │   ├─────────────┤
 │      │   │  ┴     │   ├────────┤   │ br2  │   │ detail-4    │
 │      │   │        │   │  COD   │   │ ──── │   ├─────────────┤
 └──────┘   └────────┘   │  (row5)│   │ br2  │   │ detail-5    │
                          └────────┘   └──────┘   └─────────────┘
```

### Column Roles

| Column | Width | Role | Content |
|--------|-------|------|---------|
| col1 | `22mm` | Root node | Single box spanning all rows |
| col2 | `10mm` | Bracket 1 | CSS-drawn bracket (root → mid-level) |
| col3 | `40mm` | Mid-level nodes | 1-N boxes with row spanning |
| col4 | `10mm` | Bracket 2 | Horizontal connectors (mid → detail) |
| col5 | `1fr` | Detail nodes | One box per row, fills remaining space |

### Row Roles

Rows define the granularity. Each detail item gets one row. Mid-level and root nodes span multiple rows.

## CSS Grid Setup

```css
.tree-chart {
  flex: 1;
  display: grid;
  grid-template-columns: 22mm 10mm 40mm 10mm 1fr;
  grid-template-rows: 2fr 2.5fr 3fr 2.5fr 3fr;  /* adjust ratios per content */
  column-gap: 0;
  row-gap: 1.5mm;
}
```

### Why These Specific Values

| Property | Value | Reason |
|----------|-------|--------|
| `column-gap: 0` | Brackets ARE the gap — no extra space needed |
| `row-gap: 1.5mm` | Minimal separation, brackets bridge the gap |
| col1 `22mm` | Root label + value fits comfortably |
| col2/col4 `10mm` | Bracket lines need minimal width |
| col3 `40mm` | Mid-level labels with formula fit |
| col5 `1fr` | Detail text expands to fill remaining A4 width |

## Root Node (col1, all rows)

```css
.tc__root {
  grid-column: 1;
  grid-row: 1 / 6;             /* span ALL rows */
  display: flex;
  align-items: center;
  justify-content: center;
}

.tc__root-inner {
  border: 1mm solid #2EA7E0;
  padding: 3mm 4mm;
  text-align: center;
  background: #2EA7E0;         /* brand color fill */
}

.tc__root-inner .label {
  font-size: 11pt;
  font-weight: 700;
  color: #fff;
}

.tc__root-inner .value {
  font-size: 15pt;
  font-weight: 700;
  color: #fff;
}
```

```html
<div class="tc__root">
  <div class="tc__root-inner">
    <div class="label">WACC</div>
    <div class="value">7.9%</div>
  </div>
</div>
```

## Pure CSS Bracket Connector (col2)

The bracket is a "fork" shape drawn with 4 absolutely-positioned divs inside a relative container.

```
     ─────┬────    br1-h (horizontal from root)
          │        br1-v (vertical stem)
     ─────┤        br1-top (horizontal to top child)
          │
     ─────┘        br1-bot (horizontal to bottom child)
```

### CSS

```css
.tc__br1 {
  grid-column: 2;
  grid-row: 1 / 6;             /* span ALL rows, same as root */
  position: relative;
}

/* Horizontal line from root (left half) */
.tc__br1-h {
  position: absolute;
  top: 50%;
  left: 0;
  width: 50%;
  border-top: 1mm solid #2EA7E0;
}

/* Vertical stem (right half) */
.tc__br1-v {
  position: absolute;
  left: 50%;
  top: 22%;                    /* adjust: center of top child row */
  bottom: 12%;                 /* adjust: center of bottom child row */
  border-left: 1mm solid #2EA7E0;
}

/* Horizontal arm to top child */
.tc__br1-top {
  position: absolute;
  top: 22%;                    /* match br1-v top */
  left: 50%;
  width: 50%;
  border-top: 1mm solid #2EA7E0;
}

/* Horizontal arm to bottom child */
.tc__br1-bot {
  position: absolute;
  bottom: 12%;                 /* match br1-v bottom */
  left: 50%;
  width: 50%;
  border-top: 1mm solid #2EA7E0;
}
```

### HTML

```html
<div class="tc__br1">
  <div class="tc__br1-h"></div>
  <div class="tc__br1-v"></div>
  <div class="tc__br1-top"></div>
  <div class="tc__br1-bot"></div>
</div>
```

### Adjusting Fork Position

The `top` and `bottom` percentages on `br1-v`, `br1-top`, `br1-bot` control WHERE the fork arms connect.

| Children | top% | bottom% | Why |
|----------|------|---------|-----|
| 2 children (4:1 ratio) | 22% | 12% | Center of row-span for each child |
| 2 children (1:1 ratio) | 25% | 75% | Exactly at midpoints |
| 3 children (1:1:1) | 17% | 83% | At 1/6, 5/6 positions |

**Rule**: `top%` = center of first child's row span. `bottom%` = 100% - center of last child's row span.

### Adding More Fork Arms (3+ children)

For 3+ mid-level nodes, add intermediate horizontal arms:

```css
.tc__br1-mid {
  position: absolute;
  top: 50%;                    /* center of middle child */
  left: 50%;
  width: 50%;
  border-top: 1mm solid #2EA7E0;
}
```

## Mid-Level Nodes (col3)

Mid-level nodes span multiple rows proportional to their children.

```css
/* Example: COE spans rows 1-4 (has 4 detail children) */
.tc__mid-top {
  grid-column: 3;
  grid-row: 1 / 5;            /* rows 1-4 */
  border: 1mm solid #2EA7E0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  font-size: 10pt;
  line-height: 1.8;
}

/* Example: COD spans row 5 only (has 1 detail child) */
.tc__mid-bot {
  grid-column: 3;
  grid-row: 5;
  border: 1mm solid #2EA7E0;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  font-size: 10pt;
  line-height: 1.8;
}

.tc__mid-top .value,
.tc__mid-bot .value {
  font-weight: 700;
  font-size: 12pt;
}
```

## Simple Horizontal Connectors (col4)

Each row gets a simple horizontal line using `::after` pseudo-element.

```css
.tc__br2 {
  grid-column: 4;
  position: relative;
}

.tc__br2::after {
  content: '';
  position: absolute;
  top: 50%;
  left: 0;
  width: 100%;
  border-top: 1mm solid #2EA7E0;
}
```

```html
<!-- One per row -->
<div class="tc__br2" style="grid-row:1;"></div>
<div class="tc__br2" style="grid-row:2;"></div>
<div class="tc__br2" style="grid-row:3;"></div>
<div class="tc__br2" style="grid-row:4;"></div>
<div class="tc__br2" style="grid-row:5;"></div>
```

## Detail Nodes (col5)

Each detail box occupies one row. Contains rich text with `<strong>` for key formulas.

```css
.tc__detail {
  grid-column: 5;
  border: 1mm solid #2EA7E0;
  padding: 1.5mm 3mm;
  font-size: 8.5pt;
  color: #444;
  line-height: 1.6;
  display: flex;
  align-items: center;         /* vertical center within row */
}

.tc__detail strong {
  color: #333;
}
```

```html
<div class="tc__detail" style="grid-row:1;">
  <div><strong>COE = rfr(2.3%) + beta(0.88) x ERP(8.7%) = 10.2%</strong></div>
</div>
<div class="tc__detail" style="grid-row:2;">
  <div><strong>beta = 0.9</strong><br>Description text here</div>
</div>
<!-- ... one per row ... -->
```

## Naming Convention (BEM with prefix)

| Prefix | Use | Example |
|--------|-----|---------|
| `wc__` | WACC chart | `wc__wacc`, `wc__coe`, `wc__br1` |
| `rc__` | ROIC chart | `rc__roic`, `rc__nopat`, `rc__br1` |
| `tc__` | Generic tree chart | `tc__root`, `tc__mid`, `tc__detail` |

Internal elements use suffix: `__root-inner`, `__br1-h`, `__br1-v`, `__br1-top`, `__br1-bot`

## Complete Minimal Example

```html
<div class="tree-chart">
  <!-- Root -->
  <div class="tc__root">
    <div class="tc__root-inner">
      <div class="label">WACC</div>
      <div class="value">7.9%</div>
    </div>
  </div>

  <!-- Bracket 1 -->
  <div class="tc__br1">
    <div class="tc__br1-h"></div>
    <div class="tc__br1-v"></div>
    <div class="tc__br1-top"></div>
    <div class="tc__br1-bot"></div>
  </div>

  <!-- Mid-level nodes -->
  <div class="tc__mid-top">
    <span>COE</span>
    <span class="value">10.2% x 72.8%</span>
  </div>
  <div class="tc__mid-bot">
    <span>COD</span>
    <span class="value">1.7% x 27.2%</span>
  </div>

  <!-- Bracket 2 (one per row) -->
  <div class="tc__br2" style="grid-row:1;"></div>
  <div class="tc__br2" style="grid-row:2;"></div>
  <div class="tc__br2" style="grid-row:3;"></div>

  <!-- Detail nodes -->
  <div class="tc__detail" style="grid-row:1;">
    <div><strong>Formula line</strong></div>
  </div>
  <div class="tc__detail" style="grid-row:2;">
    <div><strong>Component</strong><br>Description</div>
  </div>
  <div class="tc__detail" style="grid-row:3;">
    <div><strong>Component</strong><br>Description</div>
  </div>
</div>
```

## Extending: Deeper Trees (3+ Levels)

For trees with more than 3 levels, add more column pairs (bracket + node):

```css
grid-template-columns: 22mm 10mm 40mm 10mm 40mm 10mm 1fr;
/*                     root  br1  mid1  br2  mid2  br3  detail */
```

Each level follows the same pattern: node column + bracket column.

## Extending: Different Row Distributions

### Equal rows (5 items)
```css
grid-template-rows: repeat(5, 1fr);
```

### Weighted rows (header row smaller)
```css
grid-template-rows: 2fr 2.5fr 3fr 2.5fr 3fr;
```

### Mixed (2 mid-level nodes: 4 rows + 1 row)
```css
/* COE spans rows 1-4, COD spans row 5 */
.tc__mid-top { grid-row: 1 / 5; }
.tc__mid-bot { grid-row: 5; }
```

## Color Customization

| Brand | Primary Color | Use For |
|-------|--------------|---------|
| LOM (ラストワンマイル) | `#2EA7E0` | Borders, brackets, root fill |
| JPR Default | `#4472c4` | Corporate blue |
| Neutral | `#333333` | Monochrome presentations |
| Custom | User-defined | Match client brand guidelines |

All color references use a single color variable pattern:
- Root box: `border` + `background` = brand color
- Mid/detail boxes: `border` = brand color
- Brackets: `border-top` / `border-left` = brand color
- Text in root: `color: #fff` (white on brand)
- Text in others: `color: #333` / `#444`

## Integration with Other Skills

| Skill | Relationship |
|-------|-------------|
| `dom-map-in-head.md` | DOM structure comment MUST be in `<head>` |
| `metric-box.md` | Detail nodes can contain metric boxes |
| `footnote-bottom.md` | Footnote below chart uses `margin-top: auto` |
| `html-logic-chart/SKILL.md` | Logic charts use flexbox; tree charts use grid |

## Anti-Patterns

### BAD: Using SVG or images for brackets
```html
<!-- WRONG: External dependency, not scalable -->
<img src="bracket.svg" class="connector">
```

### GOOD: Pure CSS brackets
```html
<!-- CORRECT: No external files, scales with grid -->
<div class="tc__br1">
  <div class="tc__br1-h"></div>
  <div class="tc__br1-v"></div>
  <div class="tc__br1-top"></div>
  <div class="tc__br1-bot"></div>
</div>
```

### BAD: Using flexbox for tree layout
```css
/* WRONG: Can't align brackets with rows */
.tree { display: flex; }
```

### GOOD: CSS Grid for tree layout
```css
/* CORRECT: Grid rows align brackets with content */
.tree { display: grid; grid-template-columns: ...; grid-template-rows: ...; }
```

### BAD: Hard-coded pixel positions for brackets
```css
/* WRONG: Breaks on different content sizes */
.bracket { top: 120px; }
```

### GOOD: Percentage positions for brackets
```css
/* CORRECT: Scales with container */
.bracket { top: 22%; bottom: 12%; }
```

## Reference Implementation

The canonical implementation is the WACC decomposition chart:
```
G:\OneDrive - ...\9252_ラストワンマイル\tse_12points\HTML_IR\2026-03-03_v01\2026-03-08_v01\02_wacc\index.html
```

---
Created: 2026-03-09
Purpose: Mandatory tree decomposition chart pattern using CSS Grid + pure CSS brackets for all hierarchical financial charts
