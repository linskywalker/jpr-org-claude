# /check-rules Command

Verify current compliance with ai_rules.md

## Usage
```
/check-rules
```

## What it does
1. Scans current context for rule violations
2. Checks for prohibited phrases
3. Verifies all claimed completions
4. Reports compliance status
5. Suggests corrections if violations found

## Output Format
```
=== AI Rules Compliance Check ===
Status: ✅ COMPLIANT / ❌ VIOLATIONS FOUND

Checked Items:
✓ No prohibited phrases found
✓ All file operations verified
✓ All completions properly validated
✗ Found unverified claim in line X

Violations:
- [Description of any violations]

Required Actions:
- [What must be done to comply]
```