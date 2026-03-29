❯ In G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\commands,  Please create / commande that review md in a
  folder and create for one md each include the summary on the basis of
  投資家向けに分かりやすく「20文字見出し＋200文字説明」×5セット形式で要約する。test: / remname-file should be also used afeter compleitng
  the task, applly /md-prompt's    正式名称引用ルール付, test: Please review G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメ
  ント\4000_営業資料\LSS\ranking\web_search_listed_companies\5216_倉元製作所_web_search\data\pdf\web-ir

---

## AI-Friendly Prompt

**File Purpose:** Request to create a new batch command `/summarize-folder` that processes all MD files in a folder

**Context from Path:**
- Domain: Claude Code commands (`.claude/commands/operation/`)
- Project: Skill/Command development
- Task Type: Create new slash command for batch MD processing

**Actionable Prompt:**
Create a new slash command `/summarize-folder` that:
1. Takes a folder path as input
2. Reads all .md files in the folder
3. For each MD file, generates a summary in format: 「20文字見出し＋200文字説明」×5セット
4. Applies 正式名称引用ルール (formal name quoting)
5. After completion, offers to rename files using `/rename-file` convention
6. Test on: `G:\...\5216_倉元製作所_web_search\data\pdf\web-ir`

---

## AI Execution Result

### 1. Created `/summarize-folder` command
**Location:** `G:\..\.claude\commands\summarize-folder.md`

**Features:**
- Batch processes all MD files in a folder
- Generates 「20文字見出し＋200文字説明」×5セット format
- Applies 正式名称引用ルール (formal name quoting)
- Offers `/rename-file` after processing
- Generates processing report

### 2. Test Folder Analysis
**Path:** `G:\...\5216_倉元製作所_web_search\data\pdf\web-ir\`

**Files Found:** 90+ markdown files

**File Categories:**
| Type | Count | Examples |
|------|-------|----------|
| 適時開示 | ~40 | 業務提携、資金使途、業績予想 |
| 決算関連 | ~20 | 決算短信、決算説明資料 |
| 株主総会 | ~30 | 招集通知、参考書類、決議通知 |

**Sample Files (Recent):**
- `20260113_主要株主である筆頭株主の異動に関するお知らせ.md`
- `20251205_会社分割による子会社設立に関するお知らせ.md`
- `20251023_徳業エネルギー日本との業務提携及び販売権取得のお知らせ.md`
- `20251114_2025年第3四半期決算短信.md`

### 3. Usage
To process the test folder, run:
```
/summarize-folder G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\4000_営業資料\LSS\ranking\web_search_listed_companies\5216_倉元製作所_web_search\data\pdf\web-ir
```

### 4. Command Summary Created

| Command | Description |
|---------|-------------|
| `/md-prompt` | Single file analysis with formal name quoting |
| `/rename-file` | Rename files to CLAUDE.md naming convention |
| `/summarize-folder` | Batch process folder with investor summaries |