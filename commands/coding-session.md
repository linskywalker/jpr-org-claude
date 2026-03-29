# Coding Session

Systematic approach for coding sessions to prevent bugs and ensure proper documentation.

## Purpose

This command addresses common problems during coding sessions:
- Leaving environment with undocumented bugs
- Marking features as done prematurely
- Spending time figuring out how to run the application

## Instructions

At the start of each coding session:

1. **Read Existing State**:
   ```bash
   # Check current project status
   cat features.json
   cat progress_notes.md
   git log --oneline -10
   ```

2. **Run Initial Tests**:
   ```bash
   # Start with init.sh if it exists
   if [ -f init.sh ]; then
       bash init.sh
   fi

   # Run basic test suite
   python -m pytest tests/
   # or
   npm test
   ```

3. **Select Single Feature**:
   - Read features.json
   - Choose ONE feature with status "pending" or "in_progress"
   - Update status to "in_progress"
   - Focus only on this feature during the session

4. **Development Workflow**:
   - Make incremental changes
   - Test after each significant change
   - Document any issues encountered
   - Never mark as "completed" without thorough testing

5. **End of Session Protocol**:
   - Run full test suite
   - Update progress_notes.md
   - Commit changes with descriptive message
   - Update feature status in features.json

## Feature Status Rules

```javascript
// Feature status progression
"pending" -> "in_progress" -> "testing" -> "completed"

// Marking as completed requires:
// 1. All acceptance criteria met
// 2. Tests passing
// 3. Manual verification performed
// 4. No known bugs
```

## Session Checklist

Before starting:
- [ ] Read features.json
- [ ] Read progress_notes.md
- [ ] Check git status
- [ ] Run init.sh

During coding:
- [ ] Focus on single feature
- [ ] Test incrementally
- [ ] Document issues
- [ ] Use TodoWrite for task tracking

Before ending:
- [ ] Run all tests
- [ ] Update progress notes
- [ ] Commit changes
- [ ] Update feature status

## Testing Protocol

```python
def verify_feature(feature_id):
    """
    Self-verification protocol for features
    """
    checks = {
        "unit_tests": run_unit_tests(feature_id),
        "integration_tests": run_integration_tests(feature_id),
        "manual_testing": perform_manual_checks(feature_id),
        "acceptance_criteria": verify_acceptance_criteria(feature_id)
    }

    if all(checks.values()):
        return "completed"
    else:
        return "in_progress"  # or "testing"
```

## Git Commit Template

```
feat|fix|refactor: Brief description

- Detailed change 1
- Detailed change 2

Related to: Feature #ID
Status: In Progress | Testing | Completed
Tests: Passing | Failing | Partial
```

## Example Session Flow

1. Start session:
   ```bash
   cat features.json
   # Feature #3: User Dashboard - Status: pending
   ```

2. Update and begin work:
   ```json
   {
     "id": 3,
     "status": "in_progress",
     "started": "2025-11-28T10:00:00"
   }
   ```

3. Incremental development:
   - Create dashboard component
   - Test component rendering
   - Add data fetching
   - Test data integration
   - Style dashboard
   - Test responsive design

4. End session:
   ```bash
   python -m pytest tests/test_dashboard.py
   git add .
   git commit -m "feat: Implement user dashboard with data fetching"
   ```

5. Update progress notes:
   ```markdown
   ## 2025-11-28

   ### Completed
   - Dashboard component structure
   - Data fetching implementation

   ### In Progress
   - Dashboard styling refinements

   ### Next Steps
   - Complete responsive design
   - Add error handling
   ```

## Important Notes

- **NEVER** mark features as complete without comprehensive testing
- **ALWAYS** run init.sh at session start to understand the environment
- **DOCUMENT** any bugs found during development
- **FOCUS** on one feature at a time to prevent context switching
- **COMMIT** frequently with clear messages