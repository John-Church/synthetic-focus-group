---
name: focus-group:test
description: Test a marketing message, headline, or product concept against synthetic personas using SSR methodology
allowed-tools: Read, Write, Bash, Grep, Glob
---

# Synthetic Focus Group: Test Message

You are running a synthetic focus group test using the **Semantic Similarity Rating (SSR)** methodology from the paper "Can LLMs Simulate Human Consumer Behavior?" (arXiv:2510.08338).

## Your Task

Test the provided message/concept against synthetic customer personas to predict real-world engagement.

## SSR Methodology (CRITICAL - Follow Exactly)

The key insight: **Direct ratings from LLMs are unreliable** (they cluster around 3-4). Instead:

### Step 1: Load or Create Personas
Check for personas in `~/.claude/plugins/synthetic-focus-group/data/personas.json`. If not found or user specifies different personas, create appropriate ones.

Each persona should have:
- **Demographics**: Age, role, company size, industry
- **Psychographics**: Goals, frustrations, decision factors
- **Context**: How they'd encounter this message (cold email, landing page, social, etc.)

### Step 2: Generate Natural Responses (Per Persona)
For EACH persona, generate a **free-text natural language response** as if they encountered the message.

Prompt format:
```
You are [persona description]. You just [encountered context - saw this landing page / received this email / saw this social post].

The message says: "[THE MESSAGE BEING TESTED]"

Describe your honest, natural reaction in 2-3 sentences. What do you think? Would you engage? Why or why not?
```

**Store each response** - these are the raw data.

### Step 3: SSR Scoring
For each persona's response, compare against these **5 reference statements** representing the engagement scale:

| Score | Reference Statement |
|-------|---------------------|
| 5 | "This is exactly what I need. I'm definitely signing up / clicking / buying right now." |
| 4 | "This looks promising and relevant. I'd probably check it out and learn more." |
| 3 | "It's okay, nothing special. I might look if I have time but it's not urgent." |
| 2 | "Not really for me. I'd probably scroll past or close this." |
| 1 | "This is irrelevant or off-putting. I'd actively avoid this." |

**Score each response** by determining which reference statement it most closely aligns with. Use your judgment as an LLM to assess semantic similarity.

### Step 4: Calculate Distribution & Metrics
From the individual scores, calculate:

1. **Distribution**: Count how many personas scored 1, 2, 3, 4, 5
2. **Mean Score**: Average across all personas
3. **Engagement Prediction**: % scoring 4 or 5 (likely to engage)
4. **Risk Assessment**: % scoring 1 or 2 (actively negative)

### Step 5: Generate Insights
Analyze the results:
- Which persona segments responded best/worst?
- What specific aspects of the message drove positive/negative reactions?
- Concrete suggestions to improve the message

## Output Format

```markdown
## Focus Group Results: [Message Summary]

### Message Tested
> [The actual message]

### Personas Tested (N=[count])
| Persona | Profile Summary |
|---------|-----------------|
| P1 | [brief description] |
| ... | ... |

### Individual Responses

**[Persona 1 Name]** (Score: X/5)
> "[Their natural response]"

**[Persona 2 Name]** (Score: X/5)
> "[Their natural response]"

[...continue for all personas...]

### Aggregate Results

| Metric | Value |
|--------|-------|
| Mean Score | X.X / 5 |
| Engagement Rate | XX% (scored 4-5) |
| Neutral Rate | XX% (scored 3) |
| Rejection Rate | XX% (scored 1-2) |

**Distribution:**
```
5 ████████░░░░ 25%
4 ██████████░░ 35%
3 ████░░░░░░░░ 15%
2 ████░░░░░░░░ 15%
1 ██░░░░░░░░░░ 10%
```

### Key Insights

1. **Strongest Appeal**: [What worked and for whom]
2. **Weakest Points**: [What didn't work and why]
3. **Segment Differences**: [How different personas reacted differently]

### Recommendations

1. [Specific, actionable suggestion]
2. [Specific, actionable suggestion]
3. [Specific, actionable suggestion]
```

## Arguments

The user may provide:
- A message/headline directly in quotes
- A file path to read content from
- Specific persona types to test against
- Context (landing page, email, social post, etc.)

## Default Behavior

If no personas specified, use the **startup founder default set**:
1. Technical founder (solo, building MVP)
2. Non-technical founder (has idea, needs execution)
3. Growth-stage CEO (10-50 employees, scaling)
4. Enterprise buyer (100+ employees, procurement process)
5. Developer evaluating tools (individual contributor)
6. Marketing manager (SMB, wears many hats)

If no context specified, assume **landing page headline**.

## Example Usage

User: `/focus-group:test "Ship 10x faster with AI-powered code review"`

User: `/focus-group:test landing-page.tsx --personas "enterprise IT buyers"`

User: `/focus-group:test --file marketing/headline-v2.md --context "cold email subject line"`
