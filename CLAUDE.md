# JPR Documents - Root Configuration

Root `.claude` for all projects under `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\`

## Always-On Rules

@GLOBAL_RULES.md

---

## Core Philosophy: GCC Management System (MANDATORY)

**ALL work by ANY agent (AI or human) under G:\ MUST serve the GCC vision.**

GCC = Growth, Connection, Confidence — JPR's proprietary framework integrating non-financial and financial analysis into a unified value-creation system. This is the "heart of the heart" of JPR.

### GCC Unified Guideline (ALWAYS ACTIVE)

Single consolidated reference — replaces 4 original value-story documents (~6,000 lines) with one concise guideline (~200 lines) that includes built-in self-criticism and known limitations.

@obsidian/obsidian_db/obsidian_md_only/0000_prompt/0000_sample_master/1_prompt/master/core/共通指示書/value-story/gcc-guideline_2026-03-07_v01.md

**Every task must serve GCC: happiness for all agents (human and AI), organizations, society, and markets — while honestly acknowledging our framework's limitations (Section 7).**

---

## Mandatory Skills (ALWAYS ACTIVE)

ALL skills are mandatory for every AI agent and human under G:\. Not on-demand — always loaded.

### Domain Skills
@skills/domain/jpr-master-file-gateway.md
@skills/domain/verify-data-source.md
@skills/domain/edinet-code-format.md
@skills/domain/edinet-freshness-check.md
@skills/domain/excel-workflow.md
@skills/domain/jpr-industry-comps-lookup.md
@skills/domain/jpr87-comps-77-stockprice.md
@skills/domain/html-logic-chart/SKILL.md
@skills/domain/chrome-ghost-tabs-fix.md

### Foundational Skills
@skills/foundational/html-ops/dom-map-in-head.md
@skills/foundational/html-ops/metric-box.md
@skills/foundational/html-ops/footnote-bottom.md
@skills/foundational/html-ops/tree-decomposition-chart.md
@skills/foundational/file-ops/junction-link.md
@skills/foundational/text-transform/date-format.md
@skills/foundational/pdf-core/extract-text.md
@skills/foundational/pdf-core/ocr-process.md

### Composite Skills
@skills/composite/pdf-operation.md

### Meta Skills
@skills/skill-creator-max/SKILL.md
@skills/memory-observation/SKILL.md

### Official Anthropic Skills
@skills/official-anthropic/frontend-design/SKILL.md
@skills/official-anthropic/mcp-builder/SKILL.md
@skills/official-anthropic/doc-coauthoring/SKILL.md
@skills/official-anthropic/webapp-testing/SKILL.md
@skills/official-anthropic/web-artifacts-builder/SKILL.md
@skills/official-anthropic/skill-creator/SKILL.md

See `skills/CATALOG.md` for full catalog and path reference.

---

## JPR AI Agent Team (ALWAYS ACTIVE)

**Reference Document**: `obsidian/obsidian_db/JPRビジネス開発/JPRビジネス開発-obsidian/00.phil/basic/jpr-ai-agent-team_2026-02-16_v01.md`

### Mandatory Agent Workflow

| Step | Agent | When |
|------|-------|------|
| 1. Plan | **planner** | Before complex features/refactoring |
| 2. Implement | **general-purpose** / **tdd-guide** | Writing code (TDD for new features) |
| 3. Review | **code-reviewer** | After ANY code modification |
| 4. Security | **security-reviewer** | Before ANY commit |
| 5. Build | **build-error-resolver** | When build fails |

### Parallel Execution (Default)

Always launch independent agents simultaneously:
- Security + Performance + Type checking = parallel
- Research + Planning = can be parallel if independent

### Key Principles

1. **Parallel by Default** - Never run sequentially what can run in parallel
2. **PDCA Cycles** - Plan-Do-Check-Act for orchestrated work
3. **Immutability** - Never mutate, always create new
4. **Pure Functions** - Single well-defined inputs
5. **Security First** - Check before every commit
6. **TDD** - Write tests first, 80%+ coverage

---

## Mandatory Hooks (ALWAYS ACTIVE)

### EDINET Freshness Hook

**Trigger**: When ANY of these keywords appear in the task context:
- 有価証券報告書 / 有報
- EDINET (in data context)
- 開示 (financial disclosure context)

**Action**: Silently check freshness DB for the relevant company:

```python
import duckdb
FRESHNESS_DB = r"G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\edinet-dl-2026-01\updater\state\edinet_freshness.duckdb"
con = duckdb.connect(FRESHNESS_DB, read_only=True)
row = con.execute("SELECT status, last_download_date FROM freshness WHERE stock_code = ?", [stock_code]).fetchone()
con.close()
```

**Behavior**:
- **Fresh** (downloaded <90 days): One-line silent note, no interruption
- **Stale/Unknown**: Alert user with offer to run `/edinet-download --test {code}`
- **Extract stock_code from**: file path (`{code}_*`), conversation context, or current project
- See `skills/domain/edinet-freshness-check.md` for full logic

---

## On-Demand Reference (agent_docs/)

Load these only when relevant to the current task:

| File | Topic |
|------|-------|
| `agents.md` | Agent orchestration & available agents |
| `hooks.md` | Hook system (PreToolUse, PostToolUse, Stop) |
| `patterns.md` | API response, custom hooks, repository patterns |
| `performance.md` | Model selection, context window, ultrathink |
| `testing.md` | TDD workflow, 80% coverage requirement |
| `claude-mem-concepts.md` | Privacy tags, observation types |
| `naming-convention.md` | File naming rules (full detail) |
| `storage-sync.md` | Dual sync, cross-storage knowledge |

---

## Daily Work Recording (Manual)

Use `/human-session-recording-system` to record session activity. No auto-recording.

- Each invocation appends the **diff** since last invocation
- Output: `0200_TODO/todo 1/daily/-Now/what_I_did/What I did YYYY-MM-DD.md`

---

## Slash Command Help Mode (`?`)

When ANY slash command is followed by `?` (e.g., `/md-prompt ?`, `/resize-window ?`):

1. **Do NOT execute** the command
2. **Query DuckDB first** (fast lookup):
   ```sql
   -- DB: G:\OneDrive - ...\ドキュメント\.claude\db\slash-commands.duckdb
   SELECT name, description, what_it_does, usage_examples, arguments, examples, modes, related_commands
   FROM slash_commands WHERE name = '<command-name>'
   ```
3. **If found in DB**: Display the stored explanation immediately
4. **If NOT in DB**: Fall back to reading the `.md` file, then suggest `/slash-help-db`
5. **Present a concise explanation** in this format:

```
## /command-name - [description]

**What it does:** [what_it_does]

**Usage:**
[usage_examples]

**Arguments:**
[arguments]

**Examples:**
[examples]

**Modes:** [modes]
**Related:** [related_commands]
```

Keep it short and practical. Do NOT show the full .md file content.

**Maintain the DB**: Run `/slash-help-db` periodically to keep explanations up to date.

---

## Slash Command Execution Mode

When ANY slash command (`/command`) is invoked (without `?`), **always ask first**:

> Run with approval or without approval (WOA)?

- **With approval** (default): Normal execution, ask confirmation for each tool call
- **Without approval (WOA)**: Auto-approve all tool calls, execute fully autonomously until completion

Present this as a quick choice using AskUserQuestion. Then execute the command in the chosen mode.

**Exception**: Do NOT ask for these commands (they are trivially safe):
- `/session-id`, `/session-name`, `/get-handles`, `/check-rules`, `/suggest-command`

---

## Legacy Skills

- `skills/SKILL.MD` - PDF export methods
- `skills/rule_enforcer.md` - Rule enforcement
- `skills/repo-structure-enforcer.md` - Repository structure
