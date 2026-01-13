---
name: focus-group
description: Synthetic focus group testing for marketing messages, product concepts, and landing pages. Auto-invoke when user asks about testing headlines, evaluating marketing copy, predicting customer reactions, A/B testing messages, or getting feedback on landing pages.
allowed-tools: Read, Write, Bash, Grep, Glob, WebFetch
---

# Synthetic Focus Group Skill

You can test marketing messages and product concepts against synthetic customer personas using academic-backed methodology.

## When to Use This Skill

Automatically invoke when the user:
- Asks to "test" a headline, message, or marketing copy
- Wants feedback on a landing page or marketing page
- Asks "would customers like this?" or similar
- Wants to A/B test message variants
- Asks about customer reactions to copy
- Mentions "focus group" or "customer testing"
- Is brainstorming marketing messages and wants validation

## Core Methodology: Semantic Similarity Rating (SSR)

This skill uses the SSR methodology from "Can LLMs Simulate Human Consumer Behavior?" (arXiv:2510.08338).

**Why SSR?** Direct LLM ratings are unreliable (everything scores 3-4). SSR produces realistic distributions that match human survey responses.

**How it works:**
1. Generate natural language responses from personas (not ratings)
2. Compare responses to reference statements semantically
3. Produce probability distributions of engagement

## Available Commands

| Command | Purpose |
|---------|---------|
| `/focus-group:test` | Test a single message against personas |
| `/focus-group:compare` | A/B test multiple variants |
| `/focus-group:analyze` | Analyze existing content (pages, emails) |
| `/focus-group:personas` | Manage persona sets |

## Quick Start

For a quick test, just ask naturally:
- "Test this headline: 'Ship 10x faster with AI'"
- "Which is better: 'Save time' or 'Move faster'?"
- "What would customers think of this landing page?"

## Reference Statements (Engagement Scale)

When scoring responses, compare against:

| Score | Reference |
|-------|-----------|
| 5 | "This is exactly what I need. I'm definitely signing up/clicking/buying right now." |
| 4 | "This looks promising and relevant. I'd probably check it out and learn more." |
| 3 | "It's okay, nothing special. I might look if I have time but it's not urgent." |
| 2 | "Not really for me. I'd probably scroll past or close this." |
| 1 | "This is irrelevant or off-putting. I'd actively avoid this." |

## Default Personas

If no personas specified, use the startup founder set:
1. Technical solo founder (values speed, simplicity)
2. Non-technical founder (needs execution help)
3. Growth-stage CEO (10-50 employees, scaling)
4. Enterprise buyer (100+ employees, process-driven)
5. Developer IC (evaluates tools for team)
6. Marketing manager (SMB, wears many hats)

Load custom personas from: `~/.claude/plugins/synthetic-focus-group/data/personas.json`

## Output Standards

Always include:
1. **Individual responses** - Natural language reaction from each persona
2. **SSR scores** - 1-5 rating derived from semantic comparison
3. **Distribution** - Visual histogram of score distribution
4. **Engagement rate** - % scoring 4 or 5
5. **Key insights** - What worked, what didn't, why
6. **Recommendations** - Specific, actionable improvements

## Example Output

```
## Focus Group Results: "Ship 10x faster"

### Distribution
5 ████████░░░░ 25%  <- Definitely engaging
4 ██████████░░ 35%  <- Probably interested
3 ████░░░░░░░░ 15%  <- Neutral
2 ████░░░░░░░░ 15%  <- Probably bouncing
1 ██░░░░░░░░░░ 10%  <- Immediate rejection

**Mean: 3.5/5 | Engagement: 60% | Rejection: 25%**
```

## Tips for Best Results

1. **Be specific about context** - "cold email subject" vs "landing page headline" matters
2. **Test variants together** - Relative comparison is more reliable than absolute scores
3. **Use appropriate personas** - B2B vs B2C, enterprise vs SMB
4. **Include anti-personas** - Testing who this DOESN'T work for is valuable
