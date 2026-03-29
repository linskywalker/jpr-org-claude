# Naming Convention Migration Guide

**Status**: Option C - Gradual Migration (Active)
**Effective Date**: 2026-02-01
**Audit Completed**: 2026-02-01

---

## Executive Summary

This organization uses a **hybrid naming convention approach**:
- **Universal Convention** for new cross-project files
- **Project-Specific Conventions** for specialized domains (IR, images, data)
- **No forced migration** of existing files to prevent reference breakage

---

## Current State (2026-02-01 Audit)

### Naming Convention Coverage

| Category | Status | Documented In |
|----------|--------|---------------|
| Universal Convention | ✓ Established | [.claude/GLOBAL_RULES.md](../GLOBAL_RULES.md) |
| IR Documents | ✓ Project-specific | [web_search_listed_companies/HABA/CLAUDE.md](../../4000_営業資料/LSS/ranking/web_search_listed_companies/4925_ハーバー研究所_web_seach/CLAUDE.md:43-62) |
| Image Files | ✓ Project-specific | [web_search_listed_companies/Starseeds/images/CLAUDE.md](../../4000_営業資料/LSS/ranking/web_search_listed_companies/3083_starsheeds_web_search/data/pdf/extracted_images/all_images_flat/CLAUDE.md:23-25) |
| Session Logs | ⚠️ Mixed patterns | Multiple formats in use |
| Documentation | ⚠️ Mixed | Standard + Japanese filenames |

### Compliance Rate

Based on 2026-02-01 audit of 11 CLAUDE.md files and ~200 sample files:

| Project | Compliant | Partial | Non-Compliant | Notes |
|---------|-----------|---------|---------------|-------|
| mail_marketing | 20% | 30% | 50% | Many Japanese filenames |
| gcc9box | 40% | 40% | 20% | Mixed conventions |
| 9252_ラストワンマイル | 70% | 20% | 10% | Good compliance |
| 4925_HABA | 90% | 10% | 0% | Project-specific enforced |
| 3083_Starseeds | 95% | 5% | 0% | UUID system enforced |

**Overall Compliance**: ~60% (acceptable for gradual migration)

---

## Migration Strategy

### Phase 1: Documentation (Completed 2026-02-01)

✓ Updated [.claude/GLOBAL_RULES.md](../GLOBAL_RULES.md) with hybrid approach
✓ Synced to [ranking/.claude/rules/GLOBAL_RULES.md](../../4000_営業資料/LSS/ranking/.claude/rules/GLOBAL_RULES.md)
✓ Created this migration guide

### Phase 2: Project-Level Documentation (In Progress)

**Action**: Update project CLAUDE.md files to document naming conventions

**Template for Project CLAUDE.md**:
```markdown
## File Naming Convention

This project follows the [Universal File & Source Naming Convention](../../../../.claude/GLOBAL_RULES.md#file-naming-convention---hybrid-approach) with the following specifics:

### For New Files
Use the universal convention:
```
[grandparent-parent-child]_[concept2]_[concept3]_yyyy-mm-dd_v01.ext
```

### Legacy Files
Existing files use [describe pattern if different]. These are kept as-is to prevent breaking references.

### Project-Specific Exceptions
[If applicable, document domain-specific naming like IR fiscal codes or UUID images]
```

**Priority Projects** (to be updated):
1. ✓ gcc9box (highest file creation activity)
2. ✓ mail_marketing (most Japanese filenames)
3. ✓ tse_12points (new project, establish convention early)
4. web_search_listed_companies/* (defer, already has conventions)

### Phase 3: New File Adoption (Ongoing)

**Starting 2026-02-01**: All new files use Universal Convention unless:
1. Project-specific convention is documented in CLAUDE.md
2. Industry standard requires different format (e.g., fiscal year codes)
3. Technical requirement (e.g., UUID tracking)

### Phase 4: Legacy File Handling (As Needed)

**No bulk renaming**. Only rename files when:
1. User explicitly requests it
2. File needs major revision (create new version with compliant name)
3. Breaking reference is acceptable (isolated file)

Use `/rename-file` command for individual renames.

---

## Naming Convention Reference

### Universal Convention

**Structure**:
```
[grandparent-parent-child]_[concept2]_[concept3]_yyyy-mm-dd_v01.ext
```

**Rules**:
1. Always lowercase English (no uppercase, no Japanese)
2. Hyphen `-` = hierarchical (same concept tree)
3. Underscore `_` = separate concepts
4. Date = `yyyy-mm-dd` (creation date)
5. Version = `v01`, `v02`, `v03` (2 digits)
6. Minimum 3-level hierarchy

**Examples**:
```
✓ ir-investor-kuramoto_deye-mou-summary_2026-01-18_v01.md
✓ finance-quarterly-analysis_roic-wacc_2026-01-21_v03.html
✓ session-log-kuramoto_weco-analysis_2026-01-18_v01.md
✓ meeting-board-tse_capital-cost-review_2026-02-01_v01.md
```

**Hierarchy Examples**:
| Grandparent | Parent | Child | Full Path |
|-------------|--------|-------|-----------|
| ir | investor | kuramoto | ir-investor-kuramoto |
| finance | quarterly | revenue | finance-quarterly-revenue |
| meeting | board | minutes | meeting-board-minutes |
| analysis | market | trends | analysis-market-trends |
| report | weekly | summary | report-weekly-summary |

### Project-Specific Conventions

#### IR Documents (Valid Exception)
```
Pattern: [document-type]_[fiscal-period]_[date-downloaded].[ext]
Example: tanshin_2603_Q2_2025-12-19.pdf

Fiscal Codes:
- 2603 = FY2026.03 (fiscal year ending March 2026)
- Q1/Q2/Q3 = Quarterly reports
- full = Full-year reports
```

#### Image Files (Valid Exception)
```
Pattern: {8-char-uuid}_copy.{ext}
Example: 1a2b3c4d_copy.png

Rationale: UUID enables database tracking via DuckDB
Source: [images/CLAUDE.md](../../4000_営業資料/LSS/ranking/web_search_listed_companies/3083_starsheeds_web_search/data/pdf/extracted_images/all_images_flat/CLAUDE.md:23-25)
```

#### Claude-Generated Files (Common Pattern)
```
Pattern: claude_YYYY-MM-DD_description_suffix.md
Example: claude_2025-11-16_gcc9box_chart_color_fix_DK.md

Suffixes:
- _DK = Documentation/Knowledge
- _PK = Process/Knowledge
- _v## = Version number
```

---

## Decision Tree: Which Convention to Use?

```
Is this a NEW file?
├─ Yes
│  ├─ Is it in a project with documented convention?
│  │  ├─ Yes → Use project convention
│  │  └─ No → Use Universal Convention
│  └─ Does industry standard require specific format?
│     ├─ Yes → Document in CLAUDE.md, use that format
│     └─ No → Use Universal Convention
└─ No (existing file)
   └─ Leave as-is unless user requests rename
```

---

## Common Violations & Fixes

### Japanese Filenames

**Violation**:
```
❌ 指示_2026-01-13.md
❌ メール営業自動化ツール_使い方.md
❌ 無題のファイル.md
```

**Fix** (for new files):
```
✓ instructions_2026-01-13.md → instruction-guide-mail_marketing-setup_2026-01-13_v01.md
✓ mail-marketing-tool_usage-guide_2026-01-13_v01.md
✓ [derive from content]_2026-02-01_v01.md
```

**Translation Guide**: See [rename-file.md](rename-file.md:115-136)

### Missing Hierarchy

**Violation**:
```
❌ Task.md (no hierarchy, no date, no version)
❌ notes.md
```

**Fix**:
```
✓ project-planning-gcc9box_task-list_2026-02-01_v01.md
✓ meeting-investor-kuramoto_notes_2026-02-01_v01.md
```

### Mixed Case / Uppercase

**Violation**:
```
❌ README_Excel_Libraries.md (partial - README is standard)
❌ COMPLETION_REPORT.md
```

**Fix** (only if creating new version):
```
✓ README.md (standard documentation files can keep uppercase)
✓ project-completion-9252_report_2025-11-21_v01.md
```

---

## Tools & Commands

### /rename-file
Rename a file to follow Universal Convention:
```
/rename-file <full_path_to_file>
```

See [rename-file.md](rename-file.md) for detailed usage.

### Validation (Future)
Planned: Create a naming validation script to check compliance.

---

## FAQ

**Q: Do I need to rename all my existing files?**
A: No. Leave existing files as-is to avoid breaking references. Only new files should follow the convention.

**Q: What if my project needs a specific naming format?**
A: Document it in your project's CLAUDE.md file. Project-specific conventions are valid exceptions.

**Q: Can I use Japanese in filenames?**
A: For new files, please use English. Existing Japanese filenames can stay. Use the translation guide in [rename-file.md](rename-file.md:115-136).

**Q: What about README.md, LICENSE, .gitignore?**
A: Standard repository files (README, LICENSE, etc.) are exempt from the convention.

**Q: How do I know if a file follows the convention?**
A: Check if it has:
  1. Lowercase English only
  2. 3-level hierarchy with hyphens (grandparent-parent-child)
  3. Concepts separated by underscores
  4. Date in yyyy-mm-dd format
  5. Version as v01, v02, etc.

**Q: What if I'm unsure which convention to use?**
A: Use the Universal Convention. You can always document exceptions later in your project's CLAUDE.md.

---

## Monitoring & Maintenance

### Quarterly Review
Every 3 months, audit:
1. New file compliance rate
2. Project CLAUDE.md documentation completeness
3. Exception justifications

### Annual Update
Yearly review of:
1. Convention effectiveness
2. Exception categories
3. Migration progress

---

**Created**: 2026-02-01
**Next Review**: 2026-05-01
**Owner**: Global .claude team
**Status**: Active - Gradual Migration in Progress
