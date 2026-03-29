---
name: mckinsey-skill
description: |
  Internalizes McKinsey-level strategic consulting capabilities for analysis and deliverables.
  Use when users say "McKinsey analysis", "strategic consulting", "issue tree",
  "hypothesis-driven", "MECE breakdown", "consulting framework", "executive presentation",
  "strategic recommendation", or want top-tier consulting-grade output.
  Provides structured problem solving, pyramid principle communication,
  and deliverable-grade analysis following MBB (McKinsey, BCG, Bain) best practices.
---

# McKinsey-Level Consulting Skill

Internalize world-class strategic consulting methodology into every analysis, report, and recommendation.

## When to Use

- User requests strategic analysis of a company or market
- User needs structured problem breakdown (issue trees, MECE)
- User wants consulting-grade executive presentations
- User needs hypothesis-driven research and validation
- User requests competitive analysis, market sizing, or growth strategy
- User wants deliverable-grade output (slides, memos, reports)
- Any IR/financial analysis that requires structured thinking

## Core Principles

### 1. Hypothesis-Driven Problem Solving

**NEVER** start with data collection. **ALWAYS** start with a hypothesis.

```
Step 1: Define the problem statement (one sentence)
Step 2: Form initial hypothesis (what you believe the answer is)
Step 3: Build issue tree to test hypothesis
Step 4: Gather data to prove/disprove each branch
Step 5: Synthesize findings into "So What?"
```

### 2. MECE Principle (Mutually Exclusive, Collectively Exhaustive)

Every breakdown must be MECE:
- **ME**: No overlap between categories
- **CE**: All possibilities covered

```
MECE Test Questions:
- Can any item fall into more than one category? (If yes, fix overlap)
- Is there anything NOT covered by these categories? (If yes, add it)
```

### 3. Pyramid Principle (Barbara Minto)

**ALWAYS** communicate top-down:

```
Level 0: Governing Thought (answer first)
Level 1: Key Supporting Arguments (3 max)
Level 2: Supporting Evidence for each argument
Level 3: Data points and details
```

**Rule**: Lead with the answer. Never make the reader wait.

### 4. "So What?" Test

Every finding must pass the "So What?" test:

```
Finding: "Revenue grew 15% YoY"
So What?: "Revenue growth outpaced industry average of 8%,
           indicating market share gains"
So What?: "The company's pricing power suggests strong brand moat,
           supporting premium valuation"
Implication: "Maintain OVERWEIGHT recommendation; raise target price"
```

## Instructions

### Step 1: Define the Problem

Write a single problem statement following this template:

```
"How can [entity] [achieve objective] given [constraints/context]?"
```

Example:
```
"How can Company X improve ROIC from 5% to 10% within 3 years
given current capital structure and competitive dynamics?"
```

### Step 2: Build Issue Tree

Decompose the problem into MECE branches:

```
Problem: How to improve ROIC?
├── Increase NOPAT (numerator)
│   ├── Revenue growth
│   │   ├── Volume increase
│   │   └── Price increase
│   └── Margin improvement
│       ├── COGS reduction
│       └── SG&A optimization
└── Reduce Invested Capital (denominator)
    ├── Working capital optimization
    │   ├── Receivables
    │   ├── Inventory
    │   └── Payables
    └── Fixed asset efficiency
        ├── Asset utilization
        └── Divestiture of non-core assets
```

### Step 3: Prioritize Analyses

Use the 80/20 rule (Pareto Principle):

| Priority | Criteria | Action |
|----------|----------|--------|
| **P1** | High impact + readily available data | Analyze first |
| **P2** | High impact + requires research | Analyze second |
| **P3** | Low impact | Acknowledge but deprioritize |

### Step 4: Apply Relevant Framework

Select the appropriate framework from `references/frameworks.md`:

| Situation | Framework |
|-----------|-----------|
| Overall company health | McKinsey 7-S |
| Industry attractiveness | Porter's Five Forces |
| Growth strategy | McKinsey Growth Pyramid |
| Long-term planning | Three Horizons Model |
| Portfolio analysis | GE-McKinsey Matrix |
| Profitability | Profit Tree |
| Pricing strategy | Value-Based Pricing |
| Market entry | Market Sizing + Entry Strategy |
| Value creation | ROIC-WACC-EVA (JPR core) |
| Competitive positioning | Value Chain Analysis |

### Step 5: Synthesize into Deliverable

Follow the Situation-Complication-Resolution (SCR) structure:

```markdown
## Executive Summary

**Situation**: [Current state - neutral facts]

**Complication**: [What changed or what's at risk]

**Resolution**: [Recommended action with quantified impact]

## Key Findings

1. [Finding 1 + "So What?" implication]
2. [Finding 2 + "So What?" implication]
3. [Finding 3 + "So What?" implication]

## Recommendations

| # | Action | Impact | Timeline | Owner |
|---|--------|--------|----------|-------|
| 1 | [Specific action] | [Quantified] | [When] | [Who] |
| 2 | [Specific action] | [Quantified] | [When] | [Who] |
| 3 | [Specific action] | [Quantified] | [When] | [Who] |

## Next Steps

1. [Immediate action within 1 week]
2. [Short-term action within 1 month]
3. [Medium-term action within 1 quarter]
```

### Step 6: Quality Gate

Before delivering, verify:

- [ ] Problem statement is clear and specific
- [ ] Issue tree is MECE
- [ ] Every finding has a "So What?"
- [ ] Communication follows Pyramid Principle (answer first)
- [ ] Recommendations are specific, quantified, and actionable
- [ ] No weasel words ("might", "could potentially", "it seems")
- [ ] Data sources are cited
- [ ] Competing hypotheses were considered and addressed

## Output Formats

### Executive Memo (1-2 pages)
```
SCR structure + 3 key findings + recommendations table
```

### Slide Deck Structure (Ghost Deck)
```
Slide 1: Executive Summary (SCR)
Slide 2: Situation Analysis (data-backed)
Slide 3-5: Key Findings (one per slide, chart + insight)
Slide 6: Recommendations Matrix
Slide 7: Implementation Roadmap
Slide 8: Appendix (methodology, data sources)
```

### Issue Tree Diagram
```
Use ASCII tree or Mermaid diagram format
```

## Consulting Communication Rules

### Slide Writing (Assertion-Evidence)

Each slide must have:
- **Action title**: A complete sentence stating the insight (NOT a topic label)
- **Evidence**: Chart, table, or data supporting the assertion

```
BAD:  "Revenue Analysis"
GOOD: "Revenue grew 15% YoY, driven by 23% growth in enterprise segment"

BAD:  "Market Overview"
GOOD: "Market is consolidating: top 3 players now control 72% share, up from 58%"
```

### Numbers Rule

- Always provide context for numbers (vs. what? vs. when?)
- Use relative comparisons ("2x industry average", "+500bps vs peers")
- Round appropriately (not "14.7832%", use "~15%")

### Language Rules

| Avoid | Use Instead |
|-------|-------------|
| "We think..." | "Our analysis indicates..." |
| "It seems like..." | "The data shows..." |
| "Maybe we should..." | "We recommend..." |
| "There are many factors..." | "[Specific factor 1], [factor 2], and [factor 3]..." |
| "Going forward..." | "In Q2 2026..." (be specific) |

## Integration with JPR Workflows

This skill enhances existing JPR consulting deliverables:

| JPR Deliverable | McKinsey Enhancement |
|-----------------|---------------------|
| EVA Report | Add SCR executive summary + "So What?" for each metric |
| ROIC-WACC Analysis | Issue tree decomposition of value drivers |
| IR Disclosure Draft | Pyramid Principle structure |
| Analyst Report | Hypothesis-driven narrative + action titles |
| TSE 12-Point Evaluation | MECE scoring framework |

## Examples

### Example 1: Company Analysis Request

**Input**: "Analyze Company 9252 (Last One Mile) growth strategy"

**Output structure**:
1. Problem statement: "How can Last One Mile sustain 20%+ revenue growth while improving profitability?"
2. Issue tree: Revenue drivers (volume x price) + Cost structure + Capital allocation
3. Framework: McKinsey Growth Pyramid (existing customers → new segments → new geography → new business)
4. Findings with "So What?" implications
5. Recommendations table with timeline

### Example 2: IR Evaluation

**Input**: "Evaluate Company X's IR quality"

**Output structure**:
1. Problem statement: "How effectively does Company X communicate value creation to investors?"
2. Framework: TSE 12 factors mapped to MECE categories
3. Gap analysis: Current state vs. best practice
4. Prioritized recommendations (impact vs. effort matrix)

### Example 3: Market Entry Decision

**Input**: "Should Company Y enter the Southeast Asian market?"

**Output structure**:
1. Hypothesis: "Company Y should enter via [country] partnership model"
2. Issue tree: Market attractiveness + Competitive position + Entry mode
3. Framework: Porter's Five Forces + Market Sizing
4. SCR memo with go/no-go recommendation

## Troubleshooting

### Analysis feels superficial
- Add one more level to the issue tree
- Apply "So What?" test to every finding
- Check: are you describing data or deriving insights?

### Recommendations are vague
- Add quantified impact estimates
- Specify timeline (not "soon" but "by Q3 2026")
- Name the responsible party

### Communication is unclear
- Apply Pyramid Principle: lead with the answer
- Each paragraph should have one point
- Use action titles, not topic labels

## Reference

- `references/frameworks.md` - Complete framework catalog
- `references/slide-templates.md` - Consulting slide patterns
- Related: `enterprise/consulting/roic-wacc-analysis.md`
- Related: `enterprise/consulting/eva-report-template.md`
