---
name: focus-group:compare
description: A/B test multiple message variants against the same personas to find the winner
allowed-tools: Read, Write, Bash, Grep, Glob
---

# Synthetic Focus Group: Compare Variants

Run an A/B (or A/B/C/D) test comparing multiple message variants against the **same set of personas** to determine which performs best.

## Your Task

Compare 2-5 message variants using identical personas and SSR methodology to produce a statistically meaningful comparison.

## Process

### Step 1: Identify Variants
Extract all variants the user wants to compare. These could be:
- Direct text in the prompt
- File paths to read
- Sections of code (like different headline options)

Label them: **Variant A**, **Variant B**, etc.

### Step 2: Establish Consistent Personas
Load or create personas that will evaluate ALL variants. Consistency is critical for valid comparison.

Use `~/.claude/plugins/synthetic-focus-group/data/personas.json` if available, or create appropriate ones.

### Step 3: Run SSR for Each Variant
For each variant, follow the full SSR methodology:
1. Generate natural responses from each persona
2. Score against reference statements
3. Calculate metrics

**IMPORTANT**: Use the SAME persona descriptions for all variants. The only variable should be the message being tested.

### Step 4: Statistical Comparison
Calculate for each variant:
- Mean score
- Engagement rate (% scoring 4-5)
- Rejection rate (% scoring 1-2)
- Score distribution

Then compare:
- **Winner**: Highest mean score
- **Confidence**: How much separation between variants
- **Segment winners**: Which variant wins for specific persona types

### Step 5: Detailed Analysis
For each variant pair, analyze:
- Why did personas prefer one over another?
- Which specific words/phrases drove the difference?
- Are there segments where the "loser" actually wins?

## Output Format

```markdown
## A/B Test Results: [Test Name]

### Variants Tested

| Variant | Message |
|---------|---------|
| A | "[message A]" |
| B | "[message B]" |
| C | "[message C]" |

### Personas (N=[count])
[Brief list of personas used]

---

## Head-to-Head Results

### Overall Winner: Variant [X]

| Metric | Variant A | Variant B | Variant C | Winner |
|--------|-----------|-----------|-----------|--------|
| Mean Score | X.X | X.X | X.X | [X] |
| Engagement (4-5) | XX% | XX% | XX% | [X] |
| Rejection (1-2) | XX% | XX% | XX% | [X] |

### Score Distributions

**Variant A: "[short summary]"**
```
5 ████████░░░░ 25%
4 ██████████░░ 35%
3 ████░░░░░░░░ 15%
2 ████░░░░░░░░ 15%
1 ██░░░░░░░░░░ 10%
```
Mean: X.X | Engagement: XX%

**Variant B: "[short summary]"**
```
5 ██████░░░░░░ 20%
4 ████████████ 40%
3 ██████░░░░░░ 20%
2 ████░░░░░░░░ 15%
1 █░░░░░░░░░░░ 5%
```
Mean: X.X | Engagement: XX%

---

## Segment Analysis

| Persona Segment | Prefers | Why |
|-----------------|---------|-----|
| Technical founders | Variant A | [reason] |
| Enterprise buyers | Variant B | [reason] |
| Growth-stage CEOs | Variant A | [reason] |

---

## Individual Responses (Detailed)

### [Persona 1 Name]

| Variant | Response | Score |
|---------|----------|-------|
| A | "[response]" | X/5 |
| B | "[response]" | X/5 |

[Continue for each persona...]

---

## Recommendations

### Use Variant [X] because:
1. [Key reason]
2. [Key reason]

### Consider Variant [Y] if:
- Your target audience is primarily [segment]
- You're optimizing for [specific goal]

### Suggested Improvements
Based on what worked across variants:
1. [Specific suggestion combining best elements]
2. [Specific suggestion]
```

## Arguments

The user may provide:
- Multiple messages in quotes
- Multiple file paths
- A single file with multiple variants marked
- Specific personas to use
- Context for the test

## Example Usage

User: `/focus-group:compare "Ship faster with AI" vs "10x your development speed" vs "AI code review that actually works"`

User: `/focus-group:compare headline-a.md headline-b.md --personas enterprise`

User: `/focus-group:compare --file variants.md` (file contains multiple options)

## Handling File Inputs

If given a file, look for variants marked with:
- `## Option A` / `## Option B` headers
- `Variant 1:` / `Variant 2:` labels
- Numbered lists
- Code comments like `// Option A`
