# Claude Code Slash Commands Overview

**Generated:** 2026-01-19
**Location:** `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\operation\`
**Commands Directory:** `G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands\`
**Total Commands:** 18

---

# Part 1: English Guide

## What are Slash Commands?

Slash commands are custom shortcuts that extend Claude Code's capabilities. Type `/command-name` in the CLI to execute them. Each command automates a specific workflow, saving time on repetitive tasks.

---

## Command Groups with Detailed Explanations

### 1. Session Management (4 commands)

These commands help you record, save, and resume your work sessions.

---

#### `/auto-save`

**What it does:** Records everything you and Claude discuss during a session.

**Why use it:** Never lose your work! If your computer crashes or you close the terminal accidentally, you'll have a complete record of what was discussed and accomplished.

**How to use:**
```
/auto-save myProjectWork
```

**What happens:**
1. Creates a log file in the log-md folder
2. Every message you type and every response from Claude gets saved
3. Recording continues until you run `/stop-save`

**Real-world example:** You're debugging a complex issue over 2 hours. With auto-save, you have a searchable record of every solution you tried.

**File:** [[../auto-save]]

---

#### `/auto-save-d`

**What it does:** Same as `/auto-save`, but saves to Dropbox instead of OneDrive.

**Why use it:** If you prefer Dropbox for cloud sync, or want a backup in a second location.

**How to use:**
```
/auto-save-d myProjectWork
```

**File:** [[../auto-save-d]]

---

#### `/stop-save`

**What it does:** Stops the recording started by `/auto-save` and creates a summary.

**Why use it:** Properly closes your session log with a helpful summary of what you accomplished.

**How to use:**
```
/stop-save
```

**What happens:**
1. Finds your active log file
2. Adds a summary section with:
   - Tasks completed
   - Files you created/modified
   - Key decisions made
   - Pending items for next time
3. Renames the file (removes "_ACTIVE" suffix)

**Real-world example:** End of workday - run `/stop-save` to create a clean record of today's progress that you can review tomorrow.

**File:** [[../stop-save]]

---

#### `/resume-day`

**What it does:** Shows you a list of previous Claude Code sessions you can resume.

**Why use it:** Find and continue work from a previous session without starting fresh.

**How to use:**
```
/resume-day
```

**What happens:**
1. Asks how far back to search (24 hours, 3 days, 7 days, etc.)
2. Searches for saved sessions
3. Creates a table showing:
   - Date and time
   - Which project/folder
   - Session ID (for resuming)
   - Size (larger = more work done)
4. Shows you how to resume: `claude --resume <session-id>`

**Real-world example:** Monday morning - run `/resume-day` to see what you were working on Friday and continue from where you left off.

**File:** [[../resume-day]]

---

### 2. Quality Control & Verification (2 commands)

These commands help ensure your work meets quality standards.

---

#### `/check-rules`

**What it does:** Checks if your current work follows the rules defined in ai_rules.md.

**Why use it:** Catch mistakes before they become problems. Ensures consistency across all your work.

**How to use:**
```
/check-rules
```

**What happens:**
1. Scans the conversation for rule violations
2. Checks for prohibited phrases or patterns
3. Verifies that claimed completions are actually complete
4. Shows a report:
   - ✓ Items that passed
   - ✗ Items that failed
   - What you need to fix

**Real-world example:** Before delivering work to a client, run `/check-rules` to verify everything meets your quality standards.

**File:** [[../check_rules]]

---

#### `/verify-completion`

**What it does:** Mathematically verifies that a task is truly complete.

**Why use it:** Prevents the "I think it's done" problem. Gives you confidence that nothing was missed.

**How to use:**
```
/verify-completion
```

**What happens:**
1. Lists all requirements for the task
2. Checks each one systematically:
   - Level 1: Does the output exist?
   - Level 2: Is the format correct?
   - Level 3: Is the content right?
   - Level 4: Is it consistent with other work?
   - Level 5: Is it complete?
3. Gives a final verdict: COMPLETE or INCOMPLETE
4. If incomplete, lists exactly what's missing

**Real-world example:** You've built a new feature. Run `/verify-completion` to ensure all requirements are met before marking the task as done.

**File:** [[../verify_completion]]

---

### 3. Task & Workflow Management (2 commands)

These commands help manage complex multi-step tasks.

---

#### `/orchestrator`

**What it does:** Turns Claude into a manager who delegates work to specialized sub-agents.

**Why use it:** For complex tasks that have many steps. Claude won't do the work directly - instead, it will break down the task and assign each piece to the right specialist.

**How to use:**
```
/orchestrator
```

**What happens:**
1. Claude enters "manager mode"
2. Analyzes your request
3. Breaks it into small, specific tasks
4. Assigns each task to appropriate sub-agents:
   - Explore agent: for researching code
   - Plan agent: for designing solutions
   - General-purpose agent: for implementation
5. Checks results and creates follow-up tasks if needed

**Real-world example:** "Add authentication to my app" - Orchestrator will create tasks for: research existing auth code, design the system, implement login, implement logout, add tests, etc.

**File:** [[../orchestrator]]

---

#### `/skill-db`

**What it does:** Saves a useful technique or script you created as a reusable "skill" for future use.

**Why use it:** Don't reinvent the wheel! Save useful code patterns so you (or others) can reuse them later.

**How to use:**
```
/skill-db word-com-handler "Access Word files via COM automation"
```

**What happens:**
1. Creates a new folder with the skill name
2. Generates documentation including:
   - What the skill does
   - Required packages (pip install)
   - Code examples
   - Common use cases
   - Error handling
3. Saves to both:
   - Your current project folder
   - A global skill-db library

**Real-world example:** You figured out how to read Excel files with Python. Run `/skill-db excel-reader` to save this knowledge for future projects.

**File:** [[../skill-db]]

---

### 4. Obsidian Vault Management (2 commands)

These commands help manage Obsidian note-taking app settings.

---

#### `/obsidian-universal-setting`

**What it does:** Copies your standard Obsidian settings to the current folder.

**Why use it:** Keep the same Obsidian appearance, plugins, and settings across all your projects.

**How to use:**
```
/obsidian-universal-setting
```

**What happens:**
1. Backs up any existing .obsidian folder
2. Copies your master .obsidian settings to current folder
3. Registers the folder as an Obsidian vault
4. Updates the BOM (list of all your vaults)

**Real-world example:** Starting a new project - run this to instantly have your preferred Obsidian setup ready.

**File:** [[../obsidian-universal-setting]]

---

#### `/obsidian-universal-setting-all`

**What it does:** Updates ALL your Obsidian vaults at once with the master settings.

**Why use it:** Changed your Obsidian theme or installed a new plugin? Apply it everywhere with one command.

**How to use:**
```
/obsidian-universal-setting-all
```

**What happens:**
1. Reads the BOM (list of all registered vaults)
2. Asks for confirmation (this will overwrite 24+ folders!)
3. Copies master settings to each vault
4. Reports success/failure for each

**Real-world example:** You've perfected your Obsidian setup. Run this to sync those settings to all 24 of your project vaults.

**File:** [[../obsidian-universal-setting-all]]

---

### 5. Document Processing & Analysis (4 commands)

These commands help process and analyze documents.

---

#### `/md-prompt`

**What it does:** Reads a markdown file, understands what it's asking for, and executes those instructions.

**Why use it:** Turn any markdown file into an executable task list. Great for recurring workflows.

**How to use:**
```
/md-prompt G:/path/to/instructions.md
```

**What happens:**
1. Reads the markdown file
2. Analyzes the folder path for context (what project? what type of task?)
3. Generates an "AI-friendly prompt" summarizing what needs to be done
4. Executes the instructions
5. Appends results to the file

**Special feature:** Call `/md-prompt` again (without a path) after editing the file, and it will re-read and continue from where it left off.

**Real-world example:** You have a file called "weekly-report-checklist.md" with your report steps. Run `/md-prompt` on it to automatically generate this week's report.

**File:** [[../md-prompt]]

---

#### `/summarize-folder`

**What it does:** Processes all markdown files in a folder and creates investor-friendly summaries.

**Why use it:** Quickly summarize multiple IR documents (press releases, disclosures) for investor presentations.

**How to use:**
```
/summarize-folder G:/path/to/ir-documents/
```

**What happens:**
1. Finds all .md files in the folder
2. For each file, creates a summary with:
   - 20-character headlines (5-15 per document)
   - 200-character explanations
   - Formal company names preserved exactly
   - Legal transaction terms quoted verbatim
   - Equity finance details with dilution calculations
3. Saves summaries to an "investor-summary" subfolder

**Real-world example:** You have 10 press releases about a company. Run this to create a summary document for your investor meeting.

**File:** [[../summarize-folder]]

---

#### `/rename-file`

**What it does:** Renames files to follow the standard naming convention.

**Why use it:** Keep all files organized with consistent, searchable names.

**How to use:**
```
/rename-file G:/path/to/無題のファイル.md
```

**What happens:**
1. Reads the file and its location
2. Analyzes content to understand what it's about
3. Proposes a new name following the convention:
   - `grandparent-parent-child_concept_yyyy-mm-dd_v01.ext`
4. Translates Japanese to English if needed
5. Asks for confirmation
6. Renames the file

**Example transformation:**
- Before: `無題のファイル.md`
- After: `ir-investor-kuramoto_deye-mou-summary_2026-01-18_v01.md`

**File:** [[../rename-file]]

---

#### `/word-style-analyzer`

**What it does:** Analyzes the styles used in an open Microsoft Word document.

**Why use it:** Understand and standardize document formatting. Find inconsistencies.

**How to use:**
```
/word-style-analyzer
```

**What happens:**
1. Connects to the currently open Word document
2. Scans all paragraphs
3. Creates a report showing:
   - All styles used (Heading 1, Normal, etc.)
   - Font name, size, bold status for each
   - How many times each style is used
   - Document structure pattern
4. Provides recommendations for cleanup

**Real-world example:** A client sends you a messy Word document. Run this to understand what styles are used before standardizing it.

**File:** [[../word-style-analyzer]]

---

### 6. Style & Formatting Tools (1 command)

---

#### `/investorQ&A_style_2026-01-19`

**What it does:** Applies a standardized style set to investor Q&A Word documents.

**Why use it:** Ensure all investor meeting documents have consistent, professional formatting.

**How to use:**
```
/investorQ&A_style_2026-01-19
```

**What happens:**
1. Asks which Word document to modify
2. Creates or updates 15 styles:
   - Custom styles: list-2026-01, midashi-2026-01, etc.
   - Built-in styles: 標準, 見出し 1, 見出し 2, etc.
3. Sets all to Meiryo UI font with appropriate sizes
4. Saves the document

**Style usage guide:**
- 見出し 1: Main title
- 見出し 2: Theme headings (テーマ1, テーマ2)
- 見出し 3: Questions (Q:)
- 標準: Answers (A:)
- 注釈2026-01: Reference notes

**File:** [[../investorQ&A_style_2026-01-19]]

---

### 7. Path & Navigation Utilities (2 commands)

These commands help with file paths and navigation.

---

#### `/cd-relpath-generator`

**What it does:** Creates a `cd` command to navigate between two folders using relative paths.

**Why use it:** Relative paths (`../..`) are shorter and work across different computers.

**How to use:**
```
/cd-relpath-generator
```

**What happens:**
1. Asks for source directory (or uses current)
2. Asks for target directory
3. Calculates the relative path:
   - Finds common ancestor folder
   - Counts how many `..` to go up
   - Adds the path to go down
4. Outputs a copy-paste ready command

**Example:**
- From: `G:\OneDrive\Documents\ProjectA\src\`
- To: `G:\OneDrive\Documents\ProjectB\data\`
- Result: `cd ../../ProjectB/data`

**File:** [[../cd-relpath-generator]]

---

#### `/md-path-converter`

**What it does:** Converts Windows paths in a markdown file to Mac paths (and relative paths).

**Why use it:** Share markdown files with Mac users, or make files portable across machines.

**How to use:**
```
/md-path-converter
```

**What happens:**
1. Asks for the markdown file to convert
2. Asks for Mac username
3. Finds all Windows paths (G:\..., C:\...)
4. Converts each to:
   - Mac absolute path (/Users/...)
   - Relative path (../../...)
5. Creates new file: `original_mac-relpath.md`
6. Adds a conversion summary table

**Example conversion:**
- Windows: `G:\OneDrive\Documents\file.txt`
- Mac: `/Users/miyashita/Library/CloudStorage/OneDrive-.../file.txt`
- Relative: `../file.txt`

**File:** [[../md-path-converter]]

---

### 8. Learning & Documentation (2 commands)

These commands help with learning and documentation.

---

#### `/first-year-engineer_101`

**What it does:** Explains technical terms in simple language for non-technical readers.

**Why use it:** Make technical documents accessible to everyone. Great for onboarding new team members.

**How to use:**
```
/first-year-engineer_101
```

**What happens:**
1. Asks which markdown file to analyze
2. Scans for:
   - Technical terms (AI, API, etc.)
   - Procedures and workflows
   - Code blocks
3. Appends explanations in Japanese:
   - 用語解説 (Glossary) - with everyday analogies
   - 手続き解説 (Procedures) - step-by-step breakdown
   - コード解説 (Code) - line-by-line explanation
4. Monitors for follow-up questions and answers them

**Real-world example:** You wrote technical documentation. Run this to add a glossary that helps non-engineers understand it.

**File:** [[../first-year-engineer_101]]

---

#### `/repo-structure`

**What it does:** Enforces a standard folder structure for repositories.

**Why use it:** Keep code and documentation organized consistently across all projects.

**The standard structure:**
```
project-name/
├── *.py, *.js, *.json    # Code files in root
├── requirements.txt       # Dependencies in root
└── project-name_obsidian/ # Markdown files in subfolder
    ├── .obsidian/
    └── *.md
```

**Rule:** Code stays in root, markdown goes in `_obsidian` subfolder.

**What happens:**
- Automatically checks structure when you start working
- Moves misplaced files (code in _obsidian → root)
- Creates the `_obsidian` folder if missing

**File:** [[../repo-structure]]

---

## Command Index (Alphabetical)

| # | Command | Group | Purpose |
|---|---------|-------|---------|
| 1 | `/auto-save` | Session | Record session to OneDrive |
| 2 | `/auto-save-d` | Session | Record session to Dropbox |
| 3 | `/cd-relpath-generator` | Path | Generate relative path cd command |
| 4 | `/check-rules` | Quality | Check rule compliance |
| 5 | `/first-year-engineer_101` | Learning | Explain tech terms simply |
| 6 | `/investorQ&A_style_2026-01-19` | Style | Apply Q&A document styles |
| 7 | `/md-path-converter` | Path | Convert Windows→Mac paths |
| 8 | `/md-prompt` | Document | Execute markdown instructions |
| 9 | `/obsidian-universal-setting` | Obsidian | Setup current vault |
| 10 | `/obsidian-universal-setting-all` | Obsidian | Sync all vaults |
| 11 | `/orchestrator` | Task | Delegate to sub-agents |
| 12 | `/rename-file` | Document | Standardize filenames |
| 13 | `/repo-structure` | Learning | Enforce folder structure |
| 14 | `/resume-day` | Session | List resumable sessions |
| 15 | `/skill-db` | Task | Save reusable skill |
| 16 | `/stop-save` | Session | Stop recording + summary |
| 17 | `/summarize-folder` | Document | Batch investor summaries |
| 18 | `/verify-completion` | Quality | Verify task completion |
| 19 | `/word-style-analyzer` | Document | Analyze Word styles |

---

## Quick Reference by Use Case

### Starting a Session
```
/auto-save myTopic    # Begin recording
```

### During Work
```
/orchestrator         # For complex multi-step tasks
/md-prompt <file>     # Execute markdown instructions
/rename-file <file>   # Standardize a filename
/check-rules          # Check quality compliance
```

### Document Processing
```
/summarize-folder <path>           # Batch investor summaries
/word-style-analyzer               # Analyze Word styles
/investorQ&A_style_2026-01-19      # Apply Q&A styles
```

### Obsidian Setup
```
/obsidian-universal-setting        # Setup current vault
/obsidian-universal-setting-all    # Sync all vaults
```

### Ending a Session
```
/verify-completion    # Confirm task is complete
/stop-save            # Stop recording + create summary
```

### Finding Previous Work
```
/resume-day           # List sessions from past days
```

---

# Part 2: 日本語ガイド（ステップバイステップ）

## スラッシュコマンドとは？

スラッシュコマンドは、Claude Codeの機能を拡張するカスタムショートカットです。CLIで `/コマンド名` と入力して実行します。

---

## グループ別コマンド解説

### 1. セッション管理（4コマンド）

作業の記録・保存・再開をサポートするコマンド群です。

---

#### `/auto-save` - セッション自動記録

**目的：** 作業中の全てのやり取りを自動的に記録します。

**使い方：**
```
ステップ1: Claude Codeを起動
ステップ2: /auto-save トピック名 と入力
          例: /auto-save debugProject
ステップ3: 通常通り作業を続ける
ステップ4: 全ての会話が自動的にログファイルに保存される
ステップ5: 終了時は /stop-save を実行
```

**保存場所：** `G:\OneDrive\...\ドキュメント\.claude\log-md\`

**ファイル名形式：** `親フォルダ-現在フォルダ_トピック_log-md_日時.md`

---

#### `/auto-save-d` - Dropbox版セッション記録

**目的：** `/auto-save`と同じ機能ですが、Dropboxに保存します。

**使い方：**
```
ステップ1: /auto-save-d トピック名 と入力
ステップ2: ログがDropboxフォルダに保存される
```

**保存場所：** `G:\Dropbox\.claude\log-md-d\`

---

#### `/stop-save` - 記録停止とサマリー作成

**目的：** セッション記録を停止し、作業サマリーを追加します。

**使い方：**
```
ステップ1: /stop-save と入力
ステップ2: 自動的に以下が追加される：
          - 完了したタスク一覧
          - 変更したファイル一覧
          - 重要な決定事項
          - 次回への引き継ぎ事項
ステップ3: ファイル名から「_ACTIVE」が削除される
```

---

#### `/resume-day` - 過去セッション一覧

**目的：** 再開可能な過去のセッションを一覧表示します。

**使い方：**
```
ステップ1: /resume-day と入力
ステップ2: 期間を選択（24時間、3日、7日、10日）
ステップ3: セッション一覧が表示される
          - 日時
          - プロジェクト名
          - セッションID
          - サイズ
ステップ4: 再開したいセッションのIDをコピー
ステップ5: claude --resume <session-id> で再開
```

---

### 2. 品質管理（2コマンド）

---

#### `/check-rules` - ルール準拠チェック

**目的：** 現在の作業がルールに準拠しているか確認します。

**使い方：**
```
ステップ1: /check-rules と入力
ステップ2: 自動チェックが実行される
          - 禁止フレーズのチェック
          - 完了報告の検証
          - フォーマット確認
ステップ3: 結果が表示される
          ✓ 合格項目
          ✗ 違反項目と修正方法
```

---

#### `/verify-completion` - 完了検証

**目的：** タスクが本当に完了しているか数学的に検証します。

**使い方：**
```
ステップ1: タスク完了後、/verify-completion と入力
ステップ2: 5段階チェックが実行される
          レベル1: 出力物が存在するか
          レベル2: フォーマットは正しいか
          レベル3: 内容は正しいか
          レベル4: 一貫性があるか
          レベル5: 完全か
ステップ3: 判定結果が表示される
          ✅ COMPLETE または ❌ INCOMPLETE
ステップ4: 未完了の場合、不足項目が列挙される
```

---

### 3. タスク管理（2コマンド）

---

#### `/orchestrator` - オーケストレーターモード

**目的：** Claudeをマネージャーに変え、複雑なタスクを分割・委譲します。

**使い方：**
```
ステップ1: /orchestrator と入力
ステップ2: Claudeがマネージャーモードに入る
ステップ3: やりたいことを伝える
          例: 「認証機能を追加して」
ステップ4: Claudeが自動的に：
          - タスクを細分化
          - 適切なサブエージェントに割り当て
          - 結果を確認
          - 必要に応じて修正タスクを作成
```

**重要：** このモードではClaude自身はコードを書きません。全てサブエージェントに委譲します。

---

#### `/skill-db` - スキル登録

**目的：** 作成したスクリプトや技術をスキルとして保存し、再利用可能にします。

**使い方：**
```
ステップ1: 便利なスクリプトを作成した後
ステップ2: /skill-db スキル名 "説明" と入力
          例: /skill-db excel-reader "Excelファイル読み込み"
ステップ3: 自動的に以下が作成される：
          - スキルドキュメント（使い方、コード例）
          - サンプルスクリプト
ステップ4: 2箇所に保存される
          - 現在のプロジェクトフォルダ
          - グローバルスキルライブラリ
```

---

### 4. Obsidian管理（2コマンド）

---

#### `/obsidian-universal-setting` - 現在フォルダにObsidian設定適用

**目的：** 標準のObsidian設定を現在のフォルダにコピーします。

**使い方：**
```
ステップ1: 設定したいフォルダに移動
ステップ2: /obsidian-universal-setting と入力
ステップ3: 自動的に：
          - 既存の.obsidianフォルダをバックアップ
          - マスター設定をコピー
          - Obsidianにボルトとして登録
          - BOM（管理リスト）を更新
```

**注意：** Obsidianが起動中の場合、ボルト登録が上書きされる可能性があります。

---

#### `/obsidian-universal-setting-all` - 全ボルト一括更新

**目的：** 登録済みの全てのObsidianボルトに設定を適用します。

**使い方：**
```
ステップ1: /obsidian-universal-setting-all と入力
ステップ2: 確認メッセージが表示される
          「24個のフォルダを上書きしますか？」
ステップ3: 「Yes」を選択
ステップ4: 全ボルトが更新される
ステップ5: 結果レポートが表示される
```

---

### 5. ドキュメント処理（4コマンド）

---

#### `/md-prompt` - マークダウン実行

**目的：** マークダウンファイルの指示を読み取って実行します。

**使い方：**
```
ステップ1: /md-prompt ファイルパス と入力
          例: /md-prompt G:/docs/instructions.md
ステップ2: ファイルが読み込まれる
ステップ3: 指示内容が分析される
ステップ4: 指示が実行される
ステップ5: 結果がファイルに追記される

【再実行モード】
ステップ6: ファイルを編集
ステップ7: /md-prompt（パスなし）と入力
ステップ8: 同じファイルが再読み込みされ、続きが実行される
```

---

#### `/summarize-folder` - フォルダ一括要約

**目的：** フォルダ内の全MDファイルを投資家向けに要約します。

**使い方：**
```
ステップ1: /summarize-folder フォルダパス と入力
          例: /summarize-folder G:/ir-documents/
ステップ2: フォルダ内のMDファイルが検出される
ステップ3: 各ファイルに対して：
          - 20文字見出し×5-15セット作成
          - 200文字説明を追加
          - 正式名称を保持
          - 法的用語を引用
ステップ4: investor-summaryサブフォルダに保存
```

---

#### `/rename-file` - ファイル名標準化

**目的：** ファイル名を命名規則に従って変更します。

**使い方：**
```
ステップ1: /rename-file ファイルパス と入力
          例: /rename-file G:/docs/無題のファイル.md
ステップ2: ファイル内容とパスが分析される
ステップ3: 新しいファイル名が提案される
          例: ir-investor-kuramoto_summary_2026-01-19_v01.md
ステップ4: 確認後、リネームが実行される
```

**命名規則：** `親親-親-子_概念_yyyy-mm-dd_v01.ext`

**日本語→英語変換例：**
| 日本語 | 英語 |
|--------|------|
| 修正事項 | corrections |
| 業務提携 | alliance |
| 蓄電池 | battery |
| 議事録 | minutes |

---

#### `/word-style-analyzer` - Wordスタイル分析

**目的：** 開いているWordドキュメントのスタイル構造を分析します。

**使い方：**
```
ステップ1: 分析したいWordファイルを開く
ステップ2: /word-style-analyzer と入力
ステップ3: 分析結果が表示される：
          - 使用されている全スタイル
          - フォント名、サイズ、太字の有無
          - 各スタイルの使用回数
          - 構造パターン
ステップ4: 改善提案が表示される
```

**前提条件：** Microsoft Wordがインストールされていること

---

### 6. スタイルツール（1コマンド）

---

#### `/investorQ&A_style_2026-01-19` - Q&Aスタイル適用

**目的：** 投資家ミーティングQ&A文書に標準スタイルを適用します。

**使い方：**
```
ステップ1: スタイルを適用したいWordファイルを開く
ステップ2: /investorQ&A_style_2026-01-19 と入力
ステップ3: 15種類のスタイルが作成/更新される：
          - カスタムスタイル（list-2026-01など）
          - 標準スタイル（見出し1、見出し2など）
ステップ4: 全てMeiryo UIフォントに統一される
ステップ5: ドキュメントが保存される
```

**スタイル対応表：**
| 用途 | スタイル名 |
|------|-----------|
| タイトル | 見出し 1 |
| テーマ見出し | 見出し 2 |
| 質問（Q:） | 見出し 3 |
| 回答（A:） | 標準 |
| 注釈 | 注釈2026-01 |

---

### 7. パスユーティリティ（2コマンド）

---

#### `/cd-relpath-generator` - 相対パス生成

**目的：** 2つのフォルダ間の相対パスでcdコマンドを生成します。

**使い方：**
```
ステップ1: /cd-relpath-generator と入力
ステップ2: 「現在のフォルダを使用」または「パスを指定」を選択
ステップ3: 移動先フォルダのパスを入力
ステップ4: 相対パスが計算される
          例: cd ../../ProjectB/data
ステップ5: コピー＆ペーストで使用可能
```

**計算例：**
```
現在地: G:\Documents\ProjectA\src\
移動先: G:\Documents\ProjectB\data\
結果:   cd ../../ProjectB/data
```

---

#### `/md-path-converter` - パス変換

**目的：** MDファイル内のWindowsパスをMacパスと相対パスに変換します。

**使い方：**
```
ステップ1: /md-path-converter と入力
ステップ2: 変換したいMDファイルのパスを入力
ステップ3: Macのユーザー名を入力（デフォルト: miyashita）
ステップ4: 変換結果のフォーマットを選択
ステップ5: 新しいファイルが作成される
          元ファイル_mac-relpath.md
```

**変換例：**
| 元（Windows） | Mac絶対パス | 相対パス |
|--------------|------------|---------|
| `G:\OneDrive\file.txt` | `/Users/miyashita/.../file.txt` | `../file.txt` |

---

### 8. 学習・ドキュメンテーション（2コマンド）

---

#### `/first-year-engineer_101` - 技術用語解説

**目的：** 技術用語を非技術者にもわかるように解説します。

**使い方：**
```
ステップ1: /first-year-engineer_101 と入力
ステップ2: 解説を追加したいMDファイルのパスを入力
ステップ3: どの部分を解説するか選択
ステップ4: 自動的に以下が追加される：
          - 用語解説（身近な例え付き）
          - 手続き解説（ステップごと）
          - プロセス解説（入出力の説明）
          - コード解説（行ごとの説明）

【フォローアップモード】
ステップ5: ファイルに質問を追記
          例: 「APIについてもっと解説して！」
ステップ6: 自動的に詳細な回答が挿入される
```

---

#### `/repo-structure` - リポジトリ構造ルール

**目的：** リポジトリのフォルダ構造を標準化します。

**標準構造：**
```
project-name/
├── *.py, *.js, *.json    ← コードはルートに
├── requirements.txt       ← 依存関係もルートに
└── project-name_obsidian/ ← MDファイルはサブフォルダに
    ├── .obsidian/
    └── *.md
```

**自動実行内容：**
```
ステップ1: プロジェクト開始時に構造をチェック
ステップ2: 不適切な配置を検出
          - _obsidian内の.pyファイル → ルートに移動
          - ルートの.mdファイル → _obsidianに移動
ステップ3: 必要に応じて_obsidianフォルダを作成
```

---

## クイックリファレンス

### セッション開始時
```
/auto-save トピック名
```

### 作業中
```
/orchestrator              # 複雑なタスクを委譲
/md-prompt ファイルパス    # MD指示を実行
/rename-file ファイルパス  # ファイル名標準化
/check-rules               # ルール確認
```

### ドキュメント処理
```
/summarize-folder パス                # 一括要約
/word-style-analyzer                  # スタイル分析
/investorQ&A_style_2026-01-19         # スタイル適用
```

### セッション終了時
```
/verify-completion    # 完了確認
/stop-save            # 記録停止＋サマリー
```

### 過去の作業を探す
```
/resume-day           # 過去セッション一覧
```

---

## 注意事項

- 全コマンドは `commands` フォルダ内の `.md` ファイルで定義されています
- ほとんどのコマンドは対話モードと引数指定の両方に対応しています
- Word関連コマンドはMicrosoft WordとPyWin32パッケージが必要です
- Obsidian関連コマンドはObsidianアプリを閉じてから実行することを推奨します
