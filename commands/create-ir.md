# Create IR Disclosure Draft Command

You are tasked with creating an IR (Investor Relations) disclosure draft following the standard template.

## Required Input Sources

1. Client email or request document
2. Company website content
3. Disclosed PDF documents
4. Previous IR disclosure examples (for template structure)

## IR Disclosure Structure (必須)

### Header Section
```
# {事業名}に関するお知らせ
## ～{サブタイトル}～

---

                                    YYYY年MM月DD日
各位
                    会社名    株式会社{会社名}
                    代表者名  代表取締役社長 {氏名}
                    （コード番号 {コード} 東証スタンダード）
                    問合せ先  {役職} {氏名}
                    電話番号  {電話番号}
```

### Required Sections (順番通り)

1. **【開示の趣旨】**
   - 背景説明
   - 本開示の位置づけ（3項目、各項目末尾に`。`必須）
   - 将来予測に関する注意事項

2. **第1章：{事業/協業/提携}の経緯と進捗状況**
   - 既開示事項の振り返り
   - 現在の進捗状況

3. **第2章：事業/製品/サービス概要**
   - サービス/製品の詳細
   - 技術的優位性
   - ターゲット市場

4. **第3章：市場環境と成長機会**
   - 市場動向
   - 競争環境
   - 成長機会

5. **第4章：事業戦略と今後の展開**
   - 短期戦略
   - 中長期戦略

6. **第5章：各資本への期待効果**（必須6項目）
   - 人的資本
   - 知的資本
   - 産業資本
   - 社会関係資本
   - 自然環境資本
   - 金融資本

7. **第6章：株主価値向上への貢献**
   - 売上高の拡大
   - ROIC改善
   - リスク分散

8. **第7章：想定されるリスクと対応策**
   - リスク要因
   - 対応策

9. **第8章：今後の開示方針**
   - 現時点での業績への影響
   - 今後の適時開示基準

### Footer Section
```
## 結びに代えて
- 事業の社会的意義
- 既存事業とのシナジー
- 株主の皆様へ

## 【参考情報】
- 関連会社概要
- 当社概要

## 【本件に関するお問い合わせ先】
---
以上
```

## Formatting Rules

### Punctuation
- ✓ すべての文は`。`で終わる
- ✓ 箇条書きの各項目も`。`で終わる（フォーマル文書の場合）
- ✗ 絵文字は章タイトルに使用しない

### Markdown
- 章: `## 第N章：{タイトル}`（絵文字なし）
- 小見出し: `### N.N {タイトル}`
- 項目: `#### {タイトル}`

### Filename
- Format: `YYYYMMDD_IR_Disclosure_{topic}_v01.md`
- Save to: `ir_draft/` folder

## Quality Checklist

Before completing, verify:
- [ ] All 8 chapters present
- [ ] All 6 capitals covered in Chapter 5
- [ ] All sentences end with `。`
- [ ] No emojis in chapter headers
- [ ] Timestamp in filename
- [ ] Header section properly formatted
- [ ] Contact information included
- [ ] Disclaimer sections present

## Output Location

Save to: `{project_folder}/ir_draft/YYYYMMDD_IR_Disclosure_{topic}_v01.md`
