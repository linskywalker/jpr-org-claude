# Metric Box Pattern (Mandatory)

## MANDATORY: Use this pattern for all KPI/metric display boxes in HTML

**This rule applies to ALL HTML files with financial metrics under G:\**

## Pattern: Title Bar + Centered Value with Baseline-Aligned Unit

A metric box has two zones:
1. **Title bar** (top): colored background, white text, centered label
2. **Value area** (body): large number + small unit, both centered and baseline-aligned

## The Centering + Baseline Problem

The challenge: center the number+unit GROUP in the box (上下左右), while aligning the unit text baseline with the number text baseline (文字の底線を揃える).

**Solution**: `display: grid; place-items: center` on the value area + inline `num-group` wrapper.

- `grid + place-items: center` → centers the entire group vertically and horizontally
- `num-group` as `display: inline` → number and unit remain inline, so their text baselines naturally align

## CSS

```css
/* Outer box: flex column (title bar + value area) */
.metric {
  border: 1px solid #ccc;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

/* Title bar: fixed height, brand color background */
.metric-label {
  flex: none;
  font-size: 8pt;
  font-weight: 600;
  color: #fff;
  background: #2EA7E0;       /* LOM BLUE — change per brand */
  padding: 1mm 2mm;
  text-align: center;
  white-space: nowrap;
}

/* Value area: grid centering */
.metric-value {
  flex: 1;
  font-size: 18pt;
  font-weight: 700;
  color: #333;
  display: grid;              /* KEY: grid for true center */
  place-items: center;        /* KEY: 上下左右ど真ん中 */
  white-space: nowrap;
}

/* Inline wrapper: keeps number + unit on same baseline */
.metric-value .num-group {
  display: inline;            /* KEY: inline = natural baseline alignment */
}

/* Unit text: smaller, same baseline as number */
.metric-value .unit {
  font-size: 10pt;            /* ~55% of number size */
  font-weight: 400;
}

/* Footnote superscript */
.metric-value sup {
  font-size: 7pt;
  font-weight: 400;
  color: #666;
}
```

## HTML

### Basic (number + unit)

```html
<div class="metric">
  <span class="metric-label">株価</span>
  <span class="metric-value"><span class="num-group">4,170<span class="unit">円</span></span></span>
</div>
```

### With footnote (number + unit + sup)

```html
<div class="metric">
  <span class="metric-label">ROIC(期首ベース予想)</span>
  <span class="metric-value"><span class="num-group">17.3<span class="unit">%</span><sup>※1</sup></span></span>
</div>
```

## Grid Layout (3x4 example)

```css
.metrics-grid {
  display: grid;
  grid-template-columns: repeat(3, 1fr);
  grid-template-rows: repeat(4, 1fr);
  gap: 1.5mm;
  flex: 1;                    /* fill remaining space in parent */
}
```

```html
<div class="metrics-grid">
  <div class="metric">
    <span class="metric-label">株価</span>
    <span class="metric-value"><span class="num-group">4,170<span class="unit">円</span></span></span>
  </div>
  <div class="metric">
    <span class="metric-label">時価総額</span>
    <span class="metric-value"><span class="num-group">116<span class="unit">億円</span></span></span>
  </div>
  <!-- repeat for all metrics -->
</div>
```

## Why This Works

```
┌─────────────────────────┐
│    ROIC(期首ベース予想)    │  ← metric-label: flex:none, centered, brand color
├─────────────────────────┤
│                         │
│      17.3%  ※1          │  ← metric-value: grid + place-items:center
│                         │     num-group: inline → baseline alignment
│           ↑             │     "17.3" baseline == "%" baseline
└─────────────────────────┘
```

### Why NOT flexbox for the value area

| Approach | Center? | Baseline? | Result |
|----------|---------|-----------|--------|
| `flex + align-items: center` | ✅ | ❌ unit floats at number's vertical center | Bad |
| `flex + align-items: baseline` | ❌ pushed to top | ✅ | Bad |
| `flex + baseline + padding hack` | ~approximate | ✅ | Fragile |
| **`grid + place-items: center` + inline num-group** | **✅** | **✅** | **Correct** |

Grid centers the inline group as a single block. Inside that block, inline text naturally shares a baseline.

## Customization

| Property | Default | Adjust for |
|----------|---------|------------|
| Title background | `#2EA7E0` | Brand color |
| Number font-size | `18pt` | Box size (smaller box → 14pt) |
| Unit font-size | `10pt` | ~55% of number size |
| Gap between boxes | `1.5mm` | Density preference |
| Grid columns | `repeat(3, 1fr)` | Layout needs (2, 4, 6 columns) |

## Common Units

| Unit | HTML | Use |
|------|------|-----|
| 円 | `<span class="unit">円</span>` | Stock price |
| 億円 | `<span class="unit">億円</span>` | Market cap, revenue |
| % | `<span class="unit">%</span>` | ROIC, ROE, WACC |
| 倍 | `<span class="unit">倍</span>` | PER, PBR |
| 円/株 | `<span class="unit">円/株</span>` | Dividend per share |

## Naming Convention

Use BEM-style class names. Prefix with parent container:

```
.box00__metric        → outer box
.box00__metric-label  → title bar
.box00__metric-value  → value area
```

When reusing in different contexts, change the prefix:
- `.box00__metric` → Page 1 summary
- `.box03__metric` → Factor detail page
- `.sidebar__metric` → Sidebar widget

---
Created: 2026-03-08
Purpose: Mandatory metric box pattern with grid centering + inline baseline alignment
