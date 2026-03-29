# DOM Map in Head (Mandatory)

## MANDATORY: Every HTML file MUST have a DOM structure comment in `<head>`

**This rule applies to ALL HTML files created or modified under G:\**

## Rule

When creating or editing ANY HTML file, ALWAYS include (or update) a DOM structure map as an HTML comment inside `<head>`, placed immediately before `<style>` or `<link>`.

## Format

```html
<head>
  <meta charset="UTF-8">
  <title>...</title>
  <!--
    DOM STRUCTURE
    =============
    Page 1: .a4-landscape
    ├── .header-box01
    │   └── .header-box01__title
    ├── .sentence-box01
    ├── .box00
    │   ├── .box00__left
    │   └── .box00__right
    └── .footer
  -->
  <style>...</style>
</head>
```

## Rules

1. **Location**: Inside `<head>`, before `<style>` or first `<link>`
2. **Format**: HTML comment `<!-- ... -->` with tree structure using `├──`, `└──`, `│`
3. **Content**: Show class names, brief description, and nesting hierarchy
4. **Multi-page**: List each page separately (`Page 1:`, `Page 2:`, etc.)
5. **Update on edit**: When adding/removing/renaming DOM elements, update the map
6. **Never visible**: Comment only — never render as `<pre>`, `<div>`, or `<script>`

## What to Include

- All semantic container classes (`.a4-landscape`, `.box00`, `.box01`, etc.)
- Component names with brief role description
- Nesting depth (parent > child relationships)
- Repeat counts for grids (`x12`, `x3`, etc.)

## What NOT to Include

- Individual `<li>`, `<br>`, `<span>` elements
- Inline styles
- CSS class definitions

## Example

```html
<!--
  DOM STRUCTURE
  =============
  Page 1: .a4-landscape
  ├── .header-box01
  │   └── .header-box01__title    "ページタイトル"
  ├── .sentence-box01              導入文
  ├── .box00                       flex row: left + right
  │   ├── .box00__left             テキスト本文
  │   └── .box00__right            指標グリッド
  │       ├── .box00__metrics      grid 3x4 = 12 metrics
  │       └── .box00__q1           実績サマリー
  ├── .box00__footnote             注釈
  └── .footer                      logo + copyright + page
-->
```

---
Created: 2026-03-08
Purpose: Mandatory DOM structure documentation in every HTML file for quick navigation
