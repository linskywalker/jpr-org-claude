# 101 Manual Creation Following /first-year-engineer_101

This slash command creates a structured manual for non-IT users by combining the `/first-year-engineer_101` term explanation workflow with a manual documentation format.

## Purpose

Create beginner-friendly manuals from interactive troubleshooting/learning sessions, preserving the Q&A format with term explanations for future reference.

## Workflow

### Step 1: Initialize the Manual

Add the following header structure to the target MD file:

```markdown
# Manual for Non-IT-Guy

------

[Original content / chat record starts here]
```

### Step 2: Run /first-year-engineer_101

Execute the `/first-year-engineer_101` skill on the target file to:
- Explain technical terms encountered
- Document procedures step-by-step
- Clarify processes with diagrams
- Provide real-world analogies

### Step 3: Continuous Follow-up

As the user adds questions to the document:
- Detect questions in Japanese or English
- Insert detailed answers immediately after each question
- Include visual aids (ASCII diagrams, tables)
- Add term definitions to the glossary section

### Step 4: Finalize Manual Structure

Ensure the final document contains:

1. **Header**: `# Manual for Non-IT-Guy`
2. **Separator**: `------`
3. **Chat Record**: Original Q&A session with inline answers
4. **Glossary**: Technical terms explained for beginners
5. **Process Documentation**: Step-by-step procedures with diagrams
6. **Summary**: Key learnings table

## Output Format

```markdown
# Manual for Non-IT-Guy

------

[Goal statement]

[User question/screenshot]

---

### [Emoji] Answer: [Topic]

[Detailed explanation with:]
- Analogies
- Step-by-step instructions
- ASCII diagrams
- Tables for quick reference

---

## Glossary (用語解説)

### [Term]
**意味**: [Definition]
**例え**: [Analogy]
**歴史的背景**: [History]
**AI開発との関連**: [AI relevance]

---

## Summary (最終まとめ)

| Topic | What was learned |
|-------|------------------|
| ... | ... |
```

## Usage

```
/101-manual-creation-following_slash-command_first-year-101
```

Then provide:
1. Target MD file path
2. Section to explain (or "all")

## Example Session

1. User encounters technical issue
2. User documents issue with screenshots in MD file
3. Run this command on the MD file
4. Claude explains terms, answers questions inline
5. User adds follow-up questions to file
6. Claude detects and answers each question
7. Final result: Complete manual for non-IT users

## Guidelines

- Write primarily in Japanese (matching target audience)
- Assume zero technical background
- Use concrete examples over abstract definitions
- Include visual aids (ASCII diagrams, tables)
- Keep the Q&A conversational format
- Mark session completion at the end

## Related Skills

- `/first-year-engineer_101` - Core term explanation skill
- `/first` - Short alias for first-year-engineer_101
