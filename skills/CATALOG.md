# Claude Skill Library Catalog

## Overview

Centralized skill library for all projects under `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\`

## Quick Reference

| Layer | Count | Description |
|-------|-------|-------------|
| **Foundational** | 4 | Atomic, pure-function skills |
| **Composite** | 1 | Workflows combining foundational |
| **Domain** | 6 | Domain-specific knowledge (on-demand) |
| **Meta** | 2 | Skills for building/managing skills |
| **Enterprise** | 3 | JPR-specific consulting skills (ROIC-WACC, EVA, McKinsey) |
| **Official Anthropic** | 6 | From github.com/anthropics/skills (4 categories) |

---

## Foundational Skills (Atomic)

### file-ops
| Skill | Description | Path |
|-------|-------------|------|
| `junction-link` | Create Windows junctions | `foundational/file-ops/junction-link.md` |

### text-transform
| Skill | Description | Path |
|-------|-------------|------|
| `date-format` | Parse Japanese/Western dates | `foundational/text-transform/date-format.md` |

### pdf-core
| Skill | Description | Path |
|-------|-------------|------|
| `extract-text` | pdfminer.six text extraction | `foundational/pdf-core/extract-text.md` |
| `ocr-process` | Tesseract OCR | `foundational/pdf-core/ocr-process.md` |

---

## Composite Skills (Workflows)

| Skill | Description | Dependencies |
|-------|-------------|--------------|
| `pdf-operation` | Full PDF workflow | extract-text, ocr-process, date-format |

---

## Meta Skills (Skill Building & Management)

| Skill | Description | Path |
|-------|-------------|------|
| `skill-creator-max` | Create production-quality Skills following Anthropic's official guide | `skill-creator-max/SKILL.md` |
| `memory-observation` | Structured observations following claude-mem patterns | `memory-observation/SKILL.md` |

---

## Domain Skills (On-Demand Knowledge)

| Skill | Description | Path |
|-------|-------------|------|
| `edinet-code-format` | EDINET stock code to TSE code mapping | `domain/edinet-code-format.md` |
| `excel-workflow` | Excel xlwings workflow for analyst reports | `domain/excel-workflow.md` |
| `jpr-industry-comps-lookup` | JPR独自業種分類Comps企業リスト取得 | `domain/jpr-industry-comps-lookup.md` |
| `jpr87-comps-77-stockprice` | JPR87 株価チャート用Comps 77社確定リスト | `domain/jpr87-comps-77-stockprice.md` |
| `verify-data-source` | データ検証ルール: 日付・値を推測せず必ず実データから確認 | `domain/verify-data-source.md` |
| `jpr-master-file-gateway` | master-file.mdを全財務分析の単一真実源として強制 | `domain/jpr-master-file-gateway.md` |

---

## Official Anthropic Skills (from github.com/anthropics/skills)

The Anthropic official repository organizes 16 skills into 4 categories (4 skills each).
The 6 most relevant skills have been integrated locally.

### Integrated Skills

| Skill | Category | Description | Path |
|-------|----------|-------------|------|
| `frontend-design` | Creative/Design | Distinctive, production-grade UI design | `official-anthropic/frontend-design/SKILL.md` |
| `mcp-builder` | Development | MCP server development guide | `official-anthropic/mcp-builder/SKILL.md` |
| `doc-coauthoring` | Enterprise | Structured document co-authoring workflow | `official-anthropic/doc-coauthoring/SKILL.md` |
| `webapp-testing` | Development | Playwright-based web app testing | `official-anthropic/webapp-testing/SKILL.md` |
| `web-artifacts-builder` | Development | React+Tailwind+shadcn/ui artifact builder | `official-anthropic/web-artifacts-builder/SKILL.md` |
| `skill-creator` | Meta | Official Anthropic skill creation guide | `official-anthropic/skill-creator/SKILL.md` |

### Not Integrated (Available at github.com/anthropics/skills)

| Skill | Category | Reason Not Integrated |
|-------|----------|----------------------|
| `docx` | Document | Pre-built API skill, not Claude Code compatible |
| `pdf` | Document | Pre-built API skill, local `pdf-operation` preferred |
| `pptx` | Document | Pre-built API skill, not Claude Code compatible |
| `xlsx` | Document | Pre-built API skill, not Claude Code compatible |
| `algorithmic-art` | Creative | Low relevance to current workflow |
| `canvas-design` | Creative | Low relevance to current workflow |
| `slack-gif-creator` | Creative | Low relevance to current workflow |
| `theme-factory` | Creative | Low relevance to current workflow |
| `brand-guidelines` | Enterprise | Low relevance to current workflow |
| `internal-comms` | Enterprise | Low relevance to current workflow |

### Anthropic 4 Category Structure Reference

| Category | Skills (4 each) |
|----------|-----------------|
| **Document Processing** | docx, pdf, pptx, xlsx |
| **Creative/Generative** | algorithmic-art, canvas-design, slack-gif-creator, theme-factory |
| **Development** | mcp-builder, skill-creator, web-artifacts-builder, webapp-testing |
| **Enterprise/Productivity** | brand-guidelines, doc-coauthoring, frontend-design, internal-comms |

---

## How to Import

From any child project, add to your `CLAUDE.md`:

```markdown
## Inherited Skills

### Single skill
@../../../../.claude/skills/foundational/pdf-core/extract-text.md

### Composite skill (includes dependencies)
@../../../../.claude/skills/composite/pdf-operation.md
```

Adjust `../` count based on depth from Documents folder.

---

## Path Reference

| Project Location | Path to Skills |
|------------------|----------------|
| `learning/` | `../.claude/skills/` |
| `ranking/` | `../../../../.claude/skills/` |
| `web_search_listed_companies/` | `../../../../../.claude/skills/` |
| `4925_ハーバー研究所/` | `../../../../../../.claude/skills/` |
