# /session-id - Get Claude Code Session IDs

List all session UUIDs for the current project (newest first). Run this single bash command:

```
ls -t ~/.claude/projects/*/*.jsonl 2>/dev/null | head -20 | sed 's/.*\///' | sed 's/\.jsonl$//'
```

Output format:
```
Current:  <first uuid>
Past:     <remaining uuids, one per line>
```
