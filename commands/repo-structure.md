---
description: Universal repository structure rule - separate code from Obsidian vault
---

# Universal Repository Structure Rule

## Pattern

All repositories follow this universal structure:

```
{project-name}/
├── *.py                           # Python scripts (root)
├── *.json                         # JSON data files (root)
├── *.js                           # JavaScript files (root)
├── requirements.txt               # Dependencies (root)
├── config.*                       # Config files (root)
└── {project-name}_obsidian/       # Obsidian vault subfolder
    ├── .obsidian/                 # Obsidian settings
    ├── *.md                       # Generated markdown reports
    └── images/                    # Embedded images (if any)
```

## Naming Convention

| Location | Content | Example |
|----------|---------|---------|
| `root/` | Code files (.py, .js, .json, config) | `analyze_structure.py` |
| `root/{name}_obsidian/` | Obsidian vault + markdown | `edinet-web-structure_analysis_2026-01-16_v01.md` |

## Rules

1. **Code in Root**: All executable code (.py, .js), data files (.json, .csv), and config files stay in the root directory

2. **Obsidian Vault Naming**: `{root-folder-name}_obsidian`
   - Example: `edinet-dl-2026-01` → `edinet-dl-2026-01_obsidian`

3. **Markdown in Vault**: All generated markdown reports go inside the `_obsidian` folder

4. **File Naming**: Follow `.claude` naming rule:
   ```
   [grandparent-parent-child]_[purpose]_yyyy-mm-dd_v01.ext
   ```

## Enforcement

When creating a new repository or working in an existing one:

1. **Check Structure**
   ```bash
   # Verify code files are in root
   ls *.py *.json *.js 2>/dev/null

   # Verify obsidian folder exists
   ls -d *_obsidian/
   ```

2. **Auto-Organize**
   - If .py or .json found in `_obsidian/`, move to root
   - If .md reports found in root, move to `_obsidian/`

3. **Create BOM**
   - Always document repository structure in task log

## Example

```
edinet-dl-2026-01/
├── analyze_edinet_structure.py         # Code in root
├── edinet_structure_analysis.json      # Data in root
└── edinet_dl-2026-01_obsidian/         # Obsidian vault
    ├── .obsidian/                      # Obsidian config
    ├── edinet-web-structure_analysis_2026-01-16_v01.md
    └── edinet_donwloader_one_company_2026-0116.md
```

## Activation

This rule is **automatically enforced** for all repositories under:
`G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\`

When starting work in any project:
1. Verify structure matches this pattern
2. Reorganize if necessary
3. Update BOM in task log
