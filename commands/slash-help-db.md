---
description: "Build/update DuckDB of slash command explanations for ? help function"
---

# /slash-help-db - Slash Command Explanation Database

Scan all slash command `.md` files, generate concise explanations, and store them in a DuckDB database. On subsequent runs, only update new/changed commands (diff mode).

The `?` help function queries this database instead of reading raw `.md` files each time.

## Usage

```
/slash-help-db              # Init or update (diff only)
/slash-help-db rebuild      # Full rebuild (drop & recreate)
/slash-help-db stats        # Show DB stats
```

## Arguments: $ARGUMENTS

## Database Location

```
G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\db\slash-commands.duckdb
```

## Table Schema

```sql
CREATE TABLE IF NOT EXISTS slash_commands (
    name            VARCHAR PRIMARY KEY,   -- e.g. 'md-prompt', 'resize-window'
    description     VARCHAR,               -- one-line from frontmatter or first heading
    what_it_does    VARCHAR,               -- 2-3 sentence explanation
    usage_examples  VARCHAR,               -- formatted usage lines
    arguments       VARCHAR,               -- argument table as markdown
    examples        VARCHAR,               -- practical examples
    modes           VARCHAR,               -- modes if any (e.g. 'file analysis, CLI chat, re-read')
    related_commands VARCHAR,              -- comma-separated related command names
    source_path     VARCHAR,               -- full path to the .md file
    content_hash    VARCHAR,               -- MD5 hash of file content for diff detection
    updated_at      TIMESTAMP              -- last update timestamp
);
```

## Instructions

### Step 1: Scan command directories

Collect all `.md` files from these locations (skip `backup/` subdirectory):

```python
COMMAND_DIRS = [
    r"G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands",
    r"C:\Users\宮下修\.claude\commands",
]
```

Deduplicate by filename (SOURCE version wins if both exist).

### Step 2: Compute content hashes

For each `.md` file:
```python
import hashlib
content_hash = hashlib.md5(file_content.encode('utf-8')).hexdigest()
```

### Step 3: Diff detection

Connect to DuckDB. If table exists, query existing hashes:

```python
import duckdb
import sys
if hasattr(sys.stdout, 'reconfigure'):
    sys.stdout.reconfigure(encoding='utf-8')

DB_PATH = r"G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\db\slash-commands.duckdb"
con = duckdb.connect(DB_PATH)

# Get existing hashes
existing = {}
try:
    rows = con.execute("SELECT name, content_hash FROM slash_commands").fetchall()
    existing = {r[0]: r[1] for r in rows}
except:
    pass  # Table doesn't exist yet
```

Compare:
- **New**: file exists but name not in DB → INSERT
- **Changed**: file hash differs from DB hash → UPDATE
- **Deleted**: name in DB but file no longer exists → DELETE
- **Unchanged**: same hash → SKIP

### Step 4: Generate explanations for new/changed commands

For each new/changed command `.md` file:

1. **Read the file** content
2. **Extract** from the file:
   - `description`: from YAML frontmatter `description:` field, or first `#` heading
   - `what_it_does`: summarize in 2-3 sentences what the command does
   - `usage_examples`: extract usage/example code blocks
   - `arguments`: extract argument table if present
   - `examples`: extract practical example lines
   - `modes`: detect if command has multiple modes
   - `related_commands`: detect references to other `/commands` in the text
3. **Keep explanations concise** - this is for quick `?` help, not full docs

### Step 5: Write to DuckDB

```python
from datetime import datetime

# Create table if not exists
con.execute("""
    CREATE TABLE IF NOT EXISTS slash_commands (
        name            VARCHAR PRIMARY KEY,
        description     VARCHAR,
        what_it_does    VARCHAR,
        usage_examples  VARCHAR,
        arguments       VARCHAR,
        examples        VARCHAR,
        modes           VARCHAR,
        related_commands VARCHAR,
        source_path     VARCHAR,
        content_hash    VARCHAR,
        updated_at      TIMESTAMP
    )
""")

# Insert or update
for cmd in commands_to_upsert:
    con.execute("""
        INSERT OR REPLACE INTO slash_commands
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    """, [
        cmd['name'],
        cmd['description'],
        cmd['what_it_does'],
        cmd['usage_examples'],
        cmd['arguments'],
        cmd['examples'],
        cmd['modes'],
        cmd['related_commands'],
        cmd['source_path'],
        cmd['content_hash'],
        datetime.now()
    ])

# Delete removed commands
for name in deleted_names:
    con.execute("DELETE FROM slash_commands WHERE name = ?", [name])

con.close()
```

### Step 6: Report

Output a summary:

```markdown
## /slash-help-db Report

| Metric | Count |
|--------|-------|
| Total commands scanned | X |
| New (inserted) | Y |
| Updated (changed) | Z |
| Deleted (removed) | W |
| Unchanged (skipped) | V |

### New commands added:
- /command-a - description
- /command-b - description

### Updated commands:
- /command-c - description

### Database: slash-commands.duckdb
- Total records: N
- Last updated: YYYY-MM-DD HH:MM
```

---

## Connection to `?` Help Function

When user types `/some-command ?`, the `?` handler should:

1. **Query DuckDB first** (fast):
   ```sql
   SELECT name, description, what_it_does, usage_examples, arguments, examples, modes
   FROM slash_commands
   WHERE name = 'some-command'
   ```

2. **If found**: Display the stored explanation immediately (no file read needed)

3. **If not found**: Fall back to reading the `.md` file directly, then suggest running `/slash-help-db` to update

### Updated `?` display format (from DB):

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

---

## ⚠️ CRITICAL: No Confirmation Rule

Execute all steps autonomously. No confirmation prompts. Report results at the end.
