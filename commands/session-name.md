# /session-name - Intelligent Session Name Recommender

Generate and apply recommended session names based on context analysis and Claude naming conventions.

## Usage
```
/session-name                   # Analyze context, recommend, and apply session name (combined workflow)
/session-name [custom-hint]     # Add custom hint to recommendation
```

## CRITICAL: Combined Workflow

This command combines recommendation + rename in ONE interaction:
1. Analyze context → Generate recommendations → User selects → **Output `/rename` command ready to paste**

**IMPORTANT**: After user selects a name, you MUST output the rename command in this exact format:

```
✓ Session name selected: {selected-name}

**Apply now - copy and paste this command:**
/rename {selected-name}
```

This allows the user to immediately apply the rename without typing.

## Naming Convention (from root .claude)

### Structure for Session Names
```
[domain]-[category]-[entity]_[task]_yyyy-mm-dd
```

### Rules
1. **Always lowercase English** - no uppercase, no Japanese
2. **Hyphen `-`** = hierarchical relationship (same concept tree)
3. **Underscore `_`** = separate independent concepts
4. **Date format** = `yyyy-mm-dd` (session start date)
5. **Keep it short** - max 50 characters for usability

### Domain Examples
| Domain | When to use |
|--------|-------------|
| `tse` | TSE IR evaluation, disclosure analysis |
| `dev` | Development, coding, debugging |
| `research` | Investigation, analysis, exploration |
| `meeting` | Notes, summaries, preparation |
| `etl` | Data pipeline, import, export |
| `doc` | Documentation, writing |
| `config` | Configuration, settings, setup |

## Instructions

When `/session-name` is invoked:

### Step 1: Gather Context

Collect the following information:

```python
# Context sources to analyze:
context = {
    "cwd": get_current_working_directory(),
    "project_name": extract_from_path(cwd),
    "company_code": extract_stock_code_if_any(cwd),  # e.g., 9252
    "company_name": extract_company_name_if_any(cwd),  # e.g., ラストワンマイル
    "recent_files": list_recently_modified_files(5),
    "conversation_topics": analyze_conversation_keywords(),
    "today": datetime.now().strftime("%Y-%m-%d"),
    "user_hint": "$ARGUMENTS" if provided
}
```

**Key directories to detect:**
| Path Pattern | Domain |
|--------------|--------|
| `web_search_listed_companies/` | `research` or `tse` |
| `tse_12points/` | `tse-eval` |
| `gcc9box/` | `dev-gcc9box` |
| `obsidian/` | `doc` or `note` |
| `.claude/commands/` | `config-claude` |
| `kabutan/` | `etl-kabutan` |

### Step 2: Generate Session Name

Based on context, generate a session name:

**Template:**
```
{domain}-{category}-{entity}_{task}_{date}
```

**Examples by context:**

| Working Directory | Recent Activity | Recommended Name |
|------------------|-----------------|------------------|
| `9252_ラストワンマイル/tse_12points/` | HTML editing | `tse-eval-9252_factor-dev_2026-01-26` |
| `.claude/commands/` | Creating command | `config-claude_new-command_2026-01-26` |
| `gcc9box/` | Streamlit debugging | `dev-gcc9box_debug_2026-01-26` |
| `obsidian/...TSE_ir_best/` | Document editing | `doc-tse-ir_design_2026-01-26` |

### Step 3: Present Recommendation

Display to user:

```markdown
## Session Name Recommendation

**Current Session:** (unnamed or existing name)
**Working Directory:** G:\...\[abbreviated-path]

### Recommended Name:
`tse-eval-9252_factor-dev_2026-01-26`

### Name Breakdown:
- `tse-eval` → Domain: TSE IR evaluation
- `9252` → Entity: Stock code (ラストワンマイル)
- `factor-dev` → Task: Factor HTML development
- `2026-01-26` → Date: Today

### Alternative Options:
1. `tse-eval-9252_factor-dev_2026-01-26` (Recommended)
2. `tse-9252_html-dev_2026-01-26` (Shorter)
3. `dev-tse-factor_9252_2026-01-26` (Dev-focused)
```

### Step 4: Apply or Confirm

Use AskUserQuestion:

**Question:** "Which session name do you want to apply?"

**Options:**
- Apply recommended: `tse-eval-9252_factor-dev_2026-01-26`
- Apply option 2: `tse-9252_html-dev_2026-01-26`
- Apply option 3: `dev-tse-factor_9252_2026-01-26`
- Enter custom name

### Step 5: Output Ready-to-Paste Rename Command

After user selects a name, output the `/rename` command in a copyable format:

```markdown
✓ Session name selected: tse-eval-9252_factor-dev_2026-01-26

**Apply now - copy and paste this command:**
/rename tse-eval-9252_factor-dev_2026-01-26

To resume this session later:
  claude -r "tse-eval-9252_factor-dev_2026-01-26"
```

**DO NOT** attempt to run `/rename` via Bash - it's a built-in Claude Code command that the user must invoke directly.

## Quick Reference: Domain Detection

```python
def detect_domain(cwd, recent_files, conversation):
    """Detect appropriate domain from context"""

    path_lower = cwd.lower()

    # TSE IR related
    if "tse_12points" in path_lower or "tse_ir" in path_lower:
        return "tse-eval"
    if "ir_best" in path_lower:
        return "tse-ir"

    # Development
    if "gcc9box" in path_lower:
        return "dev-gcc9box"
    if any(f.endswith(('.py', '.js', '.ts', '.html')) for f in recent_files):
        return "dev"

    # Configuration
    if ".claude" in path_lower:
        return "config-claude"

    # Research
    if "web_search_listed_companies" in path_lower:
        return "research"
    if "kabutan" in path_lower:
        return "etl-kabutan"

    # Documentation
    if "obsidian" in path_lower:
        return "doc"

    return "session"  # fallback
```

## Japanese-to-English Quick Map

| Japanese Entity | English |
|-----------------|---------|
| ラストワンマイル | lastmile (or use code 9252) |
| 倉元製作所 | kuramoto |
| 東京証券取引所 | tse |
| 決算 | earnings |
| 開示 | disclosure |
| 評価 | eval |
| 分析 | analysis |
| 開発 | dev |
| 設定 | config |

## Examples

### Example 1: TSE Evaluation Session
```
CWD: G:\...\9252_ラストワンマイル\tse_12points\
Recent: factor-01_capital-cost.html, factor-02_multi-analysis.html
Topic: 12因子評価、HTML開発

→ Recommended: tse-eval-9252_factor-dev_2026-01-26
```

### Example 2: Claude Command Development
```
CWD: G:\...\ドキュメント\.claude\commands\
Recent: session-name.md, claude-clean.md
Topic: スラッシュコマンド作成

→ Recommended: config-claude_session-cmd_2026-01-26
```

### Example 3: Documentation Session
```
CWD: G:\...\obsidian\...\TSE_ir_best\
Recent: design-tse-yoshida_multiagent-architecture_2026-01-25_v01.md
Topic: アーキテクチャ設計ドキュメント

→ Recommended: doc-tse-ir_design-arch_2026-01-26
```

---

*Created: 2026-01-26*
*Purpose: Intelligent session naming based on context and Claude naming conventions*
*Synced via: /.claude-clean*
