# -*- coding: utf-8 -*-
"""
Toggle all ## sections in a markdown file between open and closed states.

Open  = plain ## headings with content visible
Closed = ## headings wrapped in <details><summary>...</summary>...</details>

Cycle: open -> close -> open -> ...
"""

import sys
import re
from pathlib import Path


def parse_sections(lines):
    """Parse markdown into sections split by ## headings."""
    sections = []
    current_heading = None
    current_content = []
    preamble = []

    for line in lines:
        if re.match(r'^## ', line):
            if current_heading is not None:
                sections.append((current_heading, current_content))
            else:
                sections.append((None, preamble))
            current_heading = line
            current_content = []
        else:
            if current_heading is not None:
                current_content.append(line)
            else:
                preamble.append(line)

    if current_heading is not None:
        sections.append((current_heading, current_content))
    elif not sections:
        sections.append((None, preamble))

    return sections


def detect_state(text):
    """Detect if ## sections are wrapped in <details> tags."""
    return bool(re.search(r'<details>\s*<summary>\s*##\s', text))


def close_sections(lines):
    """Wrap each ## section in <details><summary> tags."""
    sections = parse_sections(lines)
    result = []

    for heading, content in sections:
        if heading is None:
            result.extend(content)
        else:
            heading_text = heading.rstrip('\n')
            result.append(f'<details>\n')
            result.append(f'<summary>{heading_text}</summary>\n')
            result.append('\n')
            result.extend(content)

            # strip trailing blank lines before closing tag
            while result and result[-1].strip() == '':
                result.pop()
            result.append('\n')
            result.append('</details>\n')
            result.append('\n')

    return result


def open_sections(text):
    """Remove <details><summary> wrapping from ## sections."""
    # Pattern: <details>\n<summary>## Heading</summary>\n\ncontent\n</details>
    pattern = re.compile(
        r'<details>\s*\n'
        r'<summary>(## .+?)</summary>\s*\n'
        r'(.*?)'
        r'</details>\s*\n?',
        re.DOTALL
    )

    def replacer(match):
        heading = match.group(1)
        content = match.group(2)
        return f'{heading}\n{content}'

    return pattern.sub(replacer, text)


def main():
    if len(sys.argv) < 2:
        print("Usage: python toggle_md_sections.py <fullpath_to_md>")
        sys.exit(1)

    filepath = Path(sys.argv[1])
    if not filepath.exists():
        print(f"Error: File not found: {filepath}")
        sys.exit(1)

    if not filepath.suffix == '.md':
        print(f"Error: Not a markdown file: {filepath}")
        sys.exit(1)

    text = filepath.read_text(encoding='utf-8')

    if detect_state(text):
        # Currently closed -> open
        new_text = open_sections(text)
        print(f"TOGGLED: closed -> open ({filepath})")
    else:
        # Currently open -> close
        lines = text.splitlines(keepends=True)
        new_lines = close_sections(lines)
        new_text = ''.join(new_lines)
        print(f"TOGGLED: open -> closed ({filepath})")

    filepath.write_text(new_text, encoding='utf-8')

    # Count ## sections (both plain and inside <summary> tags)
    plain = len(re.findall(r'^## ', new_text, re.MULTILINE))
    wrapped = len(re.findall(r'<summary>## ', new_text))
    count = plain + wrapped
    print(f"Sections toggled: {count}")


if __name__ == '__main__':
    main()
