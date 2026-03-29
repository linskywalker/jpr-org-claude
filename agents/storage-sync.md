# Storage & Sync Rules

## Dual .claude Sync Rule

**MANDATORY RULE**: When adding global rules that should apply across projects, ALWAYS update BOTH .claude locations:

### Primary Locations
1. `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude` (Global rules)
2. `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\.claude` (Project rules)

### Sync Process
1. First: Add the rule to the global `.claude` folder
2. Then: Copy/sync the same rule to the ranking `.claude` folder
3. Verify: Both locations have consistent rules

---

## Cross-Storage Knowledge Management

**MANDATORY RULE**: Knowledge assets span both OneDrive and Dropbox. Follow these rules:

### Storage Paths
| Storage | Path | Primary Use |
|---------|------|-------------|
| **OneDrive** | `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\` | Skills, client work |
| **Dropbox** | `G:\Dropbox\` | AI models, research |

### Dropbox Reference Syntax
When referencing Dropbox assets in skills or documentation:
```markdown
<!-- Dropbox AI assets -->
- [Skill Value Models](file:///G:/Dropbox/ai/skill_value6_claude.py)
- [Sales Forecasting](file:///G:/Dropbox/ai/sales_forecast*/)
```

### Knowledge Capture Triggers
Update `KNOWLEDGE_INDEX.md` when:
1. **Creating reusable templates** - Add to Templates section
2. **Solving novel problems** - Document in appropriate skill
3. **Completing client projects** - Archive patterns
4. **Weekly review** - Consolidate session learnings

### Document Processing
Use `scripts/document_processor.py` for extracting knowledge from:
- Word documents (.docx): Report templates, methodology docs
- Excel files (.xlsx): Analysis frameworks, data templates
