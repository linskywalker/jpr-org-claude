# Quality Check IR Draft Command

You are tasked with performing a comprehensive quality check on an IR disclosure draft.

## Quality Check Items

### 1. Punctuation Check
- [ ] All sentences end with `。`
- [ ] No mixed punctuation (。 and .)
- [ ] Bullet points in formal sections end with `。`
- [ ] List items in `本開示の位置づけ：` section end with `。`

### 2. Emoji Check
- [ ] No emojis in chapter headings (`## 第N章：`)
- [ ] No emojis in section headings (`### N.N`)
- [ ] No emojis in subsection headings (`#### `)

### 3. Structure Check
- [ ] Header section properly formatted
- [ ] All 8 required chapters present:
  - [ ] 第1章: 経緯と進捗状況
  - [ ] 第2章: 事業/サービス概要
  - [ ] 第3章: 市場環境と成長機会
  - [ ] 第4章: 事業戦略と今後の展開
  - [ ] 第5章: 各資本への期待効果
  - [ ] 第6章: 株主価値向上への貢献
  - [ ] 第7章: リスクと対応策
  - [ ] 第8章: 今後の開示方針

### 4. Capital Framework Check (Chapter 5)
- [ ] 人的資本 (Human Capital)
- [ ] 知的資本 (Intellectual Capital)
- [ ] 産業資本 (Industrial Capital)
- [ ] 社会関係資本 (Social Relationship Capital)
- [ ] 自然環境資本 (Natural Environment Capital) or 環境資本
- [ ] 金融資本 (Financial Capital)

### 5. Format Check
- [ ] Filename has timestamp: `YYYYMMDD_`
- [ ] Date in header: `YYYY年MM月DD日`
- [ ] Company code format: `（コード番号 XXXX 東証スタンダード）`
- [ ] Proper markdown headers used
- [ ] Tables properly formatted (if any)

### 6. Content Check
- [ ] 【開示の趣旨】 section present
- [ ] 本開示の位置づけ with 3 bullet points
- [ ] 【将来予測に関する注意事項】 disclaimer
- [ ] 結びに代えて section
- [ ] 【参考情報】 section
- [ ] 【本件に関するお問い合わせ先】
- [ ] Ends with `以上`

### 7. Language Check
- [ ] All content in Japanese
- [ ] Formal business Japanese tone
- [ ] Consistent terminology throughout
- [ ] No English in formal sections (except proper nouns)

## Instructions

1. Read the IR draft file completely
2. Check each item in the quality checklist
3. Report all issues found with line numbers
4. Provide specific corrections for each issue
5. Create a summary report

## Output Format

```markdown
# IR Draft Quality Check Report
**File**: {filename}
**Check Date**: YYYY-MM-DD

## Summary
- Total Issues: {count}
- Critical Issues: {count}
- Minor Issues: {count}

## Issues Found

### 1. Punctuation Issues
- Line {N}: Missing `。` at end of sentence
- Line {M}: Bullet point missing `。`

### 2. Emoji Issues
- Line {X}: Emoji found in chapter heading: `{emoji}`

### 3. Structure Issues
- Missing chapter: {chapter_name}

### 4. Format Issues
- Filename: Missing timestamp

## Recommendations
1. {recommendation}
2. {recommendation}

## Status
- [ ] Ready for finalization
- [ ] Requires corrections
```

## Auto-Fix Capability

If requested, automatically fix:
- Add missing `。` at end of sentences
- Remove emojis from chapter headings
- Ensure proper spacing

Report changes made in the summary.
