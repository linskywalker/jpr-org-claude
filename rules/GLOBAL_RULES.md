# Global Rules for All AI Sessions

## CRITICAL: Always Use Full Paths

**MANDATORY**: When creating files, directories, or referring to any file location, ALWAYS use the FULL ABSOLUTE PATH.

- File creation (Write tool), editing (Edit tool), directory creation (mkdir), script execution
- All file references in responses to the user

This rule is MANDATORY for all AI sessions under:
`G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\`

---

## HTML Version Management

**MANDATORY**: When modifying HTML files, follow this versioning workflow:

1. **Always maintain `v-latest`**: Working copy uses `v-latest` suffix
2. **Backup before modification**: Copy `v-latest` to `v##` (e.g., `v05`, `v06`)
3. **Increment backup numbers**: Each modification creates a new numbered backup

Pattern: `[type]-[code]-[company]_[content]_[date]_v-latest.html`

---

## File Naming Convention (Summary)

New files: `[grandparent-parent-child]_[concept2]_[concept3]_yyyy-mm-dd_v01.ext`

Key rules:
1. Lowercase English, no Japanese
2. Hyphen `-` = hierarchy, Underscore `_` = separate concepts
3. Date = `yyyy-mm-dd`, Version = `v01`/`v02`

For full details including project-specific exceptions: see `agent_docs/naming-convention.md`

---

## Sync & Storage (Summary)

- Use `/.claude-clean` to sync SOURCE to Dropbox/Ranking/User Global
- OneDrive = skills + client work, Dropbox = AI models + research

For full details: see `agent_docs/storage-sync.md`

---

## On-Demand Reference Docs

| Directory | Contents | When to Load |
|-----------|----------|-------------|
| `agent_docs/` | Agent orchestration, hooks, patterns, performance, testing, naming, storage | When relevant to task |
| `skills/domain/` | EDINET codes, Excel workflow | When working with EDINET or Excel |

---

Created: 2025-12-16
Updated: 2026-02-15 (Slimmed to essentials, details moved to agent_docs/)
Applies to: ALL subdirectories
