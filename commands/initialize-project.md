# Initialize Project

Set up project structure to prevent premature completion declarations and ensure systematic progress tracking.

## Purpose

This command addresses the common problem where AI agents declare victory on projects too early by establishing a structured framework for tracking features and progress from the start.

## Instructions

When starting a new project or feature implementation, follow these steps:

1. **Create Feature List File** (`features.json`):
   - Based on the input specification, create a structured JSON file
   - List all end-to-end feature descriptions
   - Include status tracking for each feature
   - Define clear acceptance criteria

2. **Set Up Progress Tracking** (`progress_notes.md`):
   - Create a markdown file for tracking daily progress
   - Include sections for completed tasks, ongoing work, and blockers
   - Add timestamps for each update

3. **Initialize Git Repository**:
   ```bash
   git init
   git add .
   git commit -m "Initial project setup with feature tracking"
   ```

4. **Create init.sh Script**:
   ```bash
   #!/bin/bash
   # Development server startup script
   echo "Starting development environment..."

   # Add project-specific startup commands here
   # Example:
   # python -m venv venv
   # source venv/bin/activate
   # pip install -r requirements.txt
   # python manage.py runserver
   ```

## Feature List Template

```json
{
  "project": "PROJECT_NAME",
  "created": "TIMESTAMP",
  "features": [
    {
      "id": 1,
      "name": "Feature Name",
      "description": "End-to-end feature description",
      "acceptance_criteria": [
        "Criterion 1",
        "Criterion 2"
      ],
      "status": "pending",
      "started": null,
      "completed": null,
      "tested": false,
      "notes": ""
    }
  ],
  "overall_status": "in_progress"
}
```

## Progress Notes Template

```markdown
# Project Progress Notes

## [DATE]

### Completed
- Task 1
- Task 2

### In Progress
- Current task with status

### Blockers
- Any blocking issues

### Next Steps
- Planned next actions

---
```

## Usage Example

User: "Build a web application with user authentication and dashboard"

Response:
1. Create `features.json` with authentication and dashboard features
2. Set up `progress_notes.md` for tracking
3. Initialize git repository
4. Create `init.sh` with server startup commands
5. Begin implementation with single feature focus

## Notes

- Never mark project as complete until all features pass testing
- Update progress notes at each session end
- Maintain git history with meaningful commits
- Use TodoWrite tool to track current session tasks