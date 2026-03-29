# SKILL.MD

## PDF Export from Markdown

### Method 1: Pandoc with LaTeX (Recommended for professional documents)

Add YAML front matter to your Markdown file:

```yaml
---
header-includes:
  - \usepackage{fancyhdr}
  - \pagestyle{fancy}
  - \fancyfoot[C]{\thepage}
---
```

Command:
```bash
pandoc input.md -o output.pdf --pdf-engine=xelatex -V CJKmainfont="MS Mincho"
```

**Requirements**: LaTeX distribution (MiKTeX or TeX Live)

---

### Method 2: Chrome Headless (No LaTeX required)

#### Step 1: Convert Markdown to HTML with Pandoc
```bash
pandoc input.md -o output.html --standalone --metadata title="Document Title"
```

#### Step 2: Convert HTML to PDF with Chrome
```bash
# With header/footer (includes date and page numbers)
"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --print-to-pdf="output.pdf" "input.html"

# Without header/footer
"C:\Program Files\Google\Chrome\Application\chrome.exe" --headless --disable-gpu --print-to-pdf="output.pdf" --print-to-pdf-no-header "input.html"
```

---

### CSS for Page Break Control

Add to HTML `<style>` section to keep headings with content:

```css
h2, h3 {
  page-break-after: avoid;
}
table {
  page-break-inside: avoid;
}
p {
  orphans: 3;
  widows: 3;
}
@page {
  margin: 20mm 15mm 25mm 15mm;
}
```

---

## Japanese Font Settings

### For Pandoc/LaTeX
```
-V CJKmainfont="MS Mincho"
-V CJKmainfont="Yu Gothic"
-V CJKmainfont="Meiryo"
```

### For HTML/CSS
```css
body {
  font-family: 'Yu Gothic', 'Meiryo', sans-serif;
}
```
