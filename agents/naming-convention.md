# File Naming Convention - Hybrid Approach

**RULE**: Use Universal Convention for new files, respect Project-Specific Conventions where established.

## Universal File & Source Naming Convention

**For NEW files** (documentation, scripts, session logs):

```
[grandparent-parent-child]_[concept2]_[concept3]_yyyy-mm-dd_v01.ext
```

**Rules:**
1. Always lowercase English (no uppercase, no Japanese)
2. Hyphen `-` = hierarchical relationship (same concept tree)
3. Underscore `_` = separate independent concepts
4. Date format = `yyyy-mm-dd` (creation date)
5. Version = `v01`, `v02`, `v03`... (always 2 digits)
6. Minimum 3-level hierarchy (grandparent-parent-child)

**Examples:**
```
ir-investor-kuramoto_deye-mou-summary_2026-01-18_v01.md
finance-quarterly-analysis_roic-wacc_2026-01-21_v03.html
session-log-kuramoto_weco-analysis_2026-01-18_v01.md
```

**Hierarchy Reference:**
| Level | Role | Examples |
|-------|------|----------|
| Grandparent | Domain/System | `finance`, `ir`, `etl`, `report`, `meeting`, `analysis` |
| Parent | Category/Module | `quarterly`, `investor`, `edinet`, `kuramoto` |
| Child | Specific Item | `revenue`, `mou`, `deye`, `summary` |

## Project-Specific Conventions (Valid Exceptions)

**IR Documents** (web_search_listed_companies/*/):
```
[document-type]_[fiscal-period]_[date-downloaded].[ext]
Example: tanshin_2603_Q2_2025-12-19.pdf
```

**Extracted Images** (PDF analysis):
```
{8-char-uuid}_copy.{ext}
Example: 1a2b3c4d_copy.png
```

**Claude-Generated Files**:
```
claude_YYYY-MM-DD_description_suffix.md
Example: claude_2025-11-16_gcc9box_chart_color_fix_DK.md
```

## Migration Strategy

1. **New Files**: Use Universal Convention
2. **Existing Files**: Leave unchanged to avoid breaking references
3. **Project CLAUDE.md**: Document which convention applies
4. **Use /rename-file**: When you need to fix critical naming issues

## When to Use Universal vs Project-Specific

| Scenario | Use Convention | Reason |
|----------|----------------|--------|
| Session logs, notes | Universal | Cross-project consistency |
| Documentation | Universal | Searchability, clarity |
| IR downloads | Project-specific | Industry standard (fiscal codes) |
| Image databases | Project-specific | UUID tracking required |
| Data exports | Project-specific | Tool compatibility |

## Japanese Filenames

**Gradual Phase-Out**:
- Existing: Keep as-is (e.g., `指示_2026-01-13.md`)
- New: Use English equivalents (e.g., `instructions_2026-01-13.md`)
- Translation guide: See [.claude/commands/rename-file.md](commands/rename-file.md:115-136)
