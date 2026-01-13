---
name: focus-group:help
description: Show help and usage information for the Synthetic Focus Group plugin
---

# Synthetic Focus Group - Help

Display a quick reference guide for the focus group testing plugin.

## Output

```markdown
# Synthetic Focus Group Plugin

Test marketing messages against synthetic personas using SSR methodology.

## Commands

| Command | What it does |
|---------|--------------|
| `/focus-group:test "message"` | Test one message against default personas |
| `/focus-group:compare "A" vs "B"` | A/B test multiple variants |
| `/focus-group:analyze file.tsx` | Analyze existing marketing content |
| `/focus-group:personas` | View and manage persona sets |
| `/focus-group:help` | Show this help |

## Quick Examples

**Test a headline:**
```
/focus-group:test "Ship 10x faster with AI"
```

**Compare variants:**
```
/focus-group:compare "Save time" vs "Move faster" vs "Build more"
```

**Analyze a landing page:**
```
/focus-group:analyze app/routes/_index.tsx
```

**Custom personas:**
```
/focus-group:test "Enterprise security" --personas enterprise
```

## What SSR Scores Mean

| Score | Interpretation |
|-------|----------------|
| 5 | "Definitely engaging" - they'd sign up/click now |
| 4 | "Interested" - would check it out |
| 3 | "Neutral" - might look if convenient |
| 2 | "Probably not" - would scroll past |
| 1 | "Actively avoid" - wrong audience |

## Key Metrics

- **Engagement Rate**: % scoring 4-5 (likely to convert)
- **Rejection Rate**: % scoring 1-2 (wrong audience signal)
- **Mean Score**: Overall appeal (aim for 3.5+)

## Tips

1. Test **relative** performance (A vs B) not absolute scores
2. Use **context** - "email subject" behaves differently than "landing page"
3. Include **anti-personas** - knowing who this ISN'T for is valuable
4. Run **multiple variants** to find patterns in what works

## Files

- Personas: `~/.claude/plugins/synthetic-focus-group/data/personas.json`
- Commands: `~/.claude/plugins/synthetic-focus-group/commands/`

## Learn More

Based on: "Can LLMs Simulate Human Consumer Behavior?" (arXiv:2510.08338)
```
