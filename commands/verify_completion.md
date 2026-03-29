# /verify-completion Command

Verify that a task meets all completion criteria per ai_rules.md

## Usage
```
/verify-completion [task_id]
```

## Verification Process
1. List all task requirements
2. Check each requirement satisfaction
3. Verify all outputs exist and are valid
4. Confirm no errors present
5. Validate quality standards met
6. Apply mathematical completeness formula

## Mathematical Completeness Check
```
Complete(Task) ⟺
  ∀r ∈ Requirements: Verified(r) = True
  ∧ ∀o ∈ Outputs: Exists(o) ∧ Valid(o) = True
  ∧ ∀c ∈ Checks: Passed(c) = True
  ∧ ErrorCount = 0
```

## Output Format
```
=== Task Completion Verification ===
Task: [task_description]

Requirements Checklist:
□ Requirement 1: [status]
□ Requirement 2: [status]

Output Verification:
□ File exists: [yes/no]
□ Content valid: [yes/no]
□ Size > 0: [yes/no]

Quality Checks:
□ Level 1 (Existence): [pass/fail]
□ Level 2 (Format): [pass/fail]
□ Level 3 (Content): [pass/fail]
□ Level 4 (Consistency): [pass/fail]
□ Level 5 (Completeness): [pass/fail]

Verdict: ✅ COMPLETE / ❌ INCOMPLETE

[If incomplete, list what's missing]
```