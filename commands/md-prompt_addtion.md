Please add G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\rename-file.md if you think the name of md is not ruled with root .claude naming rule after completion of G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\md-prompt.md

---

## AI-Friendly Prompt

**File Purpose:** Instruction to add `/rename-file` as a post-processing step to `/md-prompt` when analyzed files have non-compliant names.

**Context from Path:**
- Domain: `.claude/commands/operation` (operational instructions for slash commands)
- Project: Claude Code command enhancement
- Task Type: Feature addition / workflow improvement

**Actionable Prompt:**
Evaluate whether the `/md-prompt` skill should automatically invoke `/rename-file` for files that don't follow the Universal File & Source Naming Convention, and implement this addition if appropriate.

---

## AI Execution Result

### Analysis

**Current State:**
- `md-prompt.md` already exists with full functionality (262 lines)
- `rename-file.md` already exists with file renaming capability (163 lines)
- The naming convention requires: `[grandparent-parent-child]_[concept2]_[concept3]_yyyy-mm-dd_v01.ext`

**Evaluation:**

The current `md-prompt.md` file name itself is **NOT compliant** with the naming convention:
- Current: `md-prompt.md`
- Should be: `command-skill-mdprompt_analyzer_2026-01-25_v01.md` (or similar)

However, I notice that **all slash command files** in `.claude/commands/` use a simpler convention:
- `md-prompt.md`
- `rename-file.md`
- `auto-save.md`

This appears to be an **intentional design choice** for slash commands because:
1. The filename IS the command name (`/md-prompt`, `/rename-file`)
2. Changing the filename would break the slash command invocation
3. Simple names are easier to remember and type

**Recommendation:**

The naming convention should **NOT** be enforced on slash command files in `.claude/commands/` because the filename serves as the command identifier. However, the instruction in this file could be enhanced to:

1. **For analyzed files** (files processed by `/md-prompt`): Add a step to check naming compliance and optionally invoke `/rename-file`
2. **Skip for command files**: Do not suggest renaming `.claude/commands/*.md` files

**Implementation:**

I will add an optional Step 6 to `md-prompt.md` that offers to run `/rename-file` when the analyzed file doesn't follow naming conventions.

---

### Implementation Completed

**Added to `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\md-prompt.md`:**

New **Step 6: Check filename compliance (optional)** was added after Step 5, which:
1. Checks if the analyzed file follows the Universal File & Source Naming Convention
2. Skips for `.claude/commands/` files (they use simple names as command identifiers)
3. Offers to run `/rename-file` if the file is non-compliant
4. Provides example output showing the suggested new name

**Changes Made:**
- Lines 104-127 in `md-prompt.md` now contain the new Step 6
- The step is marked as optional to avoid interrupting the main workflow
- Clear skip conditions prevent unnecessary prompts for command files

**Status:** Complete