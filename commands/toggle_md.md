# /toggle_md - Toggle ## Sections Open/Close

Toggle all `##` (h2) sections in a markdown file between open and closed states.

## Usage
```
/toggle_md {fullpath}
```

**Argument**: `$ARGUMENTS` = full absolute path to the `.md` file

## Instructions

When invoked, run this command immediately:

```bash
python "G:\OneDrive - ジェイ・フェニックス・リサーチ株式会社\ドキュメント\.claude\scripts\toggle_md_sections.py" "$ARGUMENTS"
```

## Behavior

Cycles through: **open -> closed -> open -> ...**

### Open State (default)
Plain `##` headings with content visible:
```markdown
## Section Title

Content here...
```

### Closed State
`##` headings wrapped in `<details><summary>` tags (collapsible in browsers and many markdown renderers):
```markdown
<details>
<summary>## Section Title</summary>

Content here...
</details>
```

### Toggle Logic
1. **If no `<details>` wrapping found** -> wrap all `##` sections (close them)
2. **If `<details>` wrapping found** -> unwrap all `##` sections (open them)

## Notes

- Only toggles `##` (h2) level headings, not `#`, `###`, etc.
- Preamble content (before the first `##`) is left untouched
- The file is modified in-place (no backup created)
- Works with Obsidian daily logs, session recordings, and any `.md` file
- Report the toggle result to the user after execution
