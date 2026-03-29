# Footnote Bottom Pattern (Mandatory)

## MANDATORY: Footnotes must be pushed to page bottom, above footer

**This rule applies to ALL A4 landscape HTML files under G:\**

## The Problem

In a flex column A4 page, footnotes appear directly after content — leaving a gap between footnote and footer at the bottom.

## Solution: `margin-top: auto` on Footnote

In a flex column container, `margin-top: auto` absorbs ALL remaining vertical space, pushing the element (and everything after it) to the bottom.

## Rules

1. **Footnote comes BEFORE footer** in HTML order
2. **`margin-top: auto`** on footnote — NOT on footer
3. **Footer has NO `margin-top: auto`** — it just follows the footnote naturally

## CSS

```css
/* Footnote: pushed to bottom by margin-top: auto */
.footnote {
  flex: none;
  font-size: 8pt;
  color: #666;
  line-height: 1.6;
  margin-top: auto;           /* KEY: absorbs all remaining space */
  border-top: 0.5px solid #ccc;
  padding-top: 1.5mm;
}

/* Footer: NO margin-top: auto — just follows footnote */
.footer {
  flex: none;
  display: flex;
  justify-content: space-between;
  align-items: flex-end;
  padding-top: 2mm;
  /* NO margin-top: auto here */
}
```

## HTML Order

```html
<div class="a4-landscape">        <!-- flex column container -->

  <div class="header">...</div>    <!-- flex: none (top) -->
  <div class="sentence">...</div>  <!-- flex: none -->
  <div class="content">...</div>   <!-- flex: 1 (or none) -->

  <!-- Footnote: margin-top: auto pushes to bottom -->
  <div class="footnote">
    注釈：※1：...  ※2：...  ※3：...
  </div>

  <!-- Footer: follows footnote naturally -->
  <div class="footer">
    <span>Copyright...</span>
    <span>1</span>
  </div>

</div>
```

## Visual Result

```
┌──────────────────────────────────┐
│ Header                           │
│ Sentence                         │
│ Content                          │
│                                  │
│                                  │
│      (empty space absorbed       │
│       by margin-top: auto)       │
│                                  │
│──────────────────────────────────│ ← border-top on footnote
│ ※1: ... ※2: ... ※3: ...         │ ← footnote
│ Copyright © ...              1   │ ← footer
└──────────────────────────────────┘
```

## Why `margin-top: auto` Must Be on Footnote, Not Footer

| Pattern | Footnote position | Footer position | Result |
|---------|-------------------|-----------------|--------|
| `auto` on footer only | After content (middle) | Bottom | Bad: gap between footnote and footer |
| `auto` on footnote | Bottom (pushed down) | Follows footnote | Good: footnote + footer both at bottom |
| `auto` on both | Bottom | Bottom | Works but redundant |

## Common Mistake

```html
<!-- WRONG: footnote after footer -->
<div class="footer">...</div>
<div class="footnote">...</div>

<!-- CORRECT: footnote before footer -->
<div class="footnote">...</div>
<div class="footer">...</div>
```

---
Created: 2026-03-08
Purpose: Mandatory footnote-at-bottom pattern for A4 landscape HTML pages
