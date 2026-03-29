# Claude-Mem Concepts & Privacy Tags

Rules extracted from [thedotmack/claude-mem](https://github.com/thedotmack/claude-mem) plugin.

## Privacy Tags

Use privacy tags to exclude sensitive content from memory storage:

```
<private>sensitive content here</private>
```

Content within `<private>` tags will be stripped before storage.

## Observation Types

When recording work, categorize observations using these types:

| Type | Emoji | Description |
|------|-------|-------------|
| `bugfix` | 🔴 | Something was broken, now fixed |
| `feature` | 🟣 | New capability or functionality added |
| `refactor` | 🔄 | Code restructured, behavior unchanged |
| `change` | ✅ | Generic modification (docs, config, misc) |
| `discovery` | 🔵 | Learning about existing system |
| `decision` | ⚖️ | Architectural/design choice with rationale |

## Observation Concepts

Tag observations with knowledge-type categories:

| Concept | Description |
|---------|-------------|
| `how-it-works` | Understanding mechanisms |
| `why-it-exists` | Purpose or rationale |
| `what-changed` | Modifications made |
| `problem-solution` | Issues and their fixes |
| `gotcha` | Traps or edge cases |
| `pattern` | Reusable approach |
| `trade-off` | Pros/cons of a decision |

## Recording Focus

Focus on deliverables and capabilities:

- What the system NOW DOES differently (new capabilities)
- What shipped to users/production (features, fixes, configs, docs)
- Changes in technical domains (auth, data, UI, infra, DevOps, docs)

**Use verbs like**: implemented, fixed, deployed, configured, migrated, optimized, added, refactored

### ✅ Good Examples

- "Authentication now supports OAuth2 with PKCE flow"
- "Deployment pipeline runs canary releases with auto-rollback"
- "Database indexes optimized for common query patterns"

### ❌ Bad Examples

- "Analyzed authentication implementation and stored findings"
- "Tracked deployment steps and logged outcomes"
- "Monitored database performance and recorded metrics"

## When to Skip

Skip routine operations:

- Empty status checks
- Package installations with no errors
- Simple file listings
- Repetitive operations already documented
- File research that comes back empty
