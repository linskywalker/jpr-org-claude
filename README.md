# JPR Org Claude — JPR全社員向け Claude Code 設定

ジェイ・フェニックス・リサーチ株式会社（JPR）の Claude Code 業務設定を全社員で共有するリポジトリです。

## 含まれるもの

| ディレクトリ | 内容 |
|------------|------|
| `commands/` | JPR業務スラッシュコマンド（IR評価・EDINET・WACC計算など） |
| `rules/` | GCC・業務ルール・グローバルルール |
| `skills/` | JPR業務スキル（domain/composite/foundational/enterprise） |
| `agents/` | エージェント設計・運用ドキュメント |
| `py/` | Python計算スクリプト |
| `CLAUDE.md` | JPRプロジェクト共通設定（常時ロード） |

## セットアップ（5分）

### Mac
```bash
cd ~ && git clone https://github.com/osamumiyashita/jpr-org-claude.git .claude-jpr
```

### Windows
```cmd
cd %USERPROFILE% && git clone https://github.com/osamumiyashita/jpr-org-claude.git .claude-jpr
```

### Claude Code への反映

`~/.claude/settings.json` に以下を追加：

```json
{
  "permissions": {
    "additionalDirectories": ["~/.claude-jpr"]
  }
}
```

## 更新方法（週1回程度）

```bash
cd ~/.claude-jpr && git pull
```

## 個人データについて

あなた個人の `memory/` や `sessions/` はあなたのPC内にのみ保存されます。
他のメンバーからはアクセスできない設計です。

## 問い合わせ

宮下修（Kai-san） / JPR AI担当
