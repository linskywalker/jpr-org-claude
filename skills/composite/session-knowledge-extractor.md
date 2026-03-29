---
name: session-knowledge-extractor
description: Workflow to extract reusable knowledge from AI session logs and conversations
---

# Session Knowledge Extractor

## Overview
Extract actionable knowledge from AI conversation sessions and update the knowledge base.

## Dependencies
- `../scripts/document_processor.py`
- `../KNOWLEDGE_INDEX.md`

## Workflow Steps

### Step 1: Identify Session Logs
```powershell
# Location of session logs
$logDirs = @(
    "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\log-md",
    "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\ai-log"
)
```

### Step 2: Extract Patterns
Scan conversation summaries for:
- **Reusable Solutions**: Code snippets, workflows, methodologies
- **Common Problems**: Repeated issues and their fixes
- **Client Deliverables**: Templates, reports, presentations
- **Tool Configurations**: Settings, scripts, automation

### Step 3: Categorize Knowledge

| Category | Action |
|----------|--------|
| Skill Candidate | Create new `.md` in `skills/` |
| Template | Add to `KNOWLEDGE_INDEX.md` |
| Workflow | Create in `.agent/workflows/` |
| Configuration | Document in `GLOBAL_RULES.md` |

### Step 4: Update Knowledge Index
```python
# Add new entry to KNOWLEDGE_INDEX.md
new_entry = {
    "asset": "New Skill Name",
    "location": "skills/enterprise/...",
    "description": "Extracted from session YYYY-MM-DD"
}
```

## Extraction Triggers

Run this workflow when:
1. Completing a significant project
2. Solving a novel problem
3. Creating reusable templates
4. Weekly knowledge review

## Output
- Updated `KNOWLEDGE_INDEX.md`
- New skill files in appropriate category
- Summary report of extracted knowledge

## Related Skills
- `document_processor.py` - For extracting from Word/Excel
- `CATALOG.md` - Skill organization structure
