# Synthetic Focus Group Plugin

Test marketing messages, product concepts, and landing pages against synthetic customer personas using academic-backed methodology.

## What is this?

This Claude Code plugin implements the **Semantic Similarity Rating (SSR)** methodology from the paper ["Can LLMs Simulate Human Consumer Behavior?"](https://arxiv.org/abs/2510.08338).

**The problem:** When you ask an LLM to rate a headline 1-5, it clusters around 3-4 and gives useless feedback.

**The solution:** Generate natural language responses from personas, then score those responses semantically against reference statements. This produces realistic distributions that match human survey responses.

## Commands

| Command | Description |
|---------|-------------|
| `/focus-group:test "message"` | Test a single message against personas |
| `/focus-group:compare "A" vs "B"` | A/B test multiple variants |
| `/focus-group:analyze file.tsx` | Analyze existing marketing content |
| `/focus-group:personas` | View and manage persona sets |

## Quick Start

```
/focus-group:test "Ship 10x faster with AI-powered development"
```

Or just ask naturally:
- "Test this headline against startup founders"
- "Which is better: 'Save time' or 'Move faster'?"
- "What would enterprise buyers think of my landing page?"

## How SSR Works

1. **Generate natural responses**: Each persona writes 2-3 sentences about their reaction
2. **Score semantically**: Compare responses to reference statements (1-5 scale)
3. **Aggregate**: Calculate engagement rates and distributions

### Reference Scale

| Score | Meaning |
|-------|---------|
| 5 | "Definitely engaging - signing up/clicking/buying now" |
| 4 | "Promising - would check it out and learn more" |
| 3 | "Neutral - might look if I have time" |
| 2 | "Not for me - would scroll past" |
| 1 | "Actively avoiding - irrelevant or off-putting" |

## Default Personas

The startup founder set includes:
1. **Technical Sarah** - Solo founder building MVP
2. **Non-Tech Nathan** - Business founder needing execution
3. **Growth Grace** - Series A/B CEO scaling
4. **Enterprise Evan** - IT Director, procurement-driven
5. **Developer Derek** - IC evaluating tools
6. **Marketing Maya** - SMB marketer wearing many hats

Additional sets: B2B Enterprise, Consumer

## File Structure

```
~/.claude/plugins/synthetic-focus-group/
├── commands/           # Slash command definitions
│   ├── test.md
│   ├── compare.md
│   ├── personas.md
│   └── analyze.md
├── skills/            # Auto-invoked skill
│   └── focus-group/
│       └── SKILL.md
├── data/              # Persona storage
│   └── personas.json
└── scripts/           # Python helpers (optional)
    ├── ssr.py
    └── generate_responses.py
```

## Python Scripts (Optional)

For batch processing with actual embeddings:

```bash
# Install dependencies
pip install openai anthropic

# Set API key
export OPENAI_API_KEY=sk-...

# Score a single response
python scripts/ssr.py -r "This looks really useful, I'd definitely try it"

# Batch process
python scripts/ssr.py --batch responses.json --output results.csv
```

## Customizing Personas

Edit `~/.claude/plugins/synthetic-focus-group/data/personas.json` or use:

```
/focus-group:personas add "Enterprise CISO, Fortune 500, security-obsessed"
/focus-group:personas from-icp "Our ideal customer is a YC startup..."
```

## Use Cases

- **Landing page headlines** - Test variants before A/B testing
- **Product positioning** - Find messaging that resonates
- **Email subject lines** - Predict open rates by segment
- **Social media posts** - Test engagement before posting
- **Pricing pages** - Validate value communication
- **Feature announcements** - Test excitement levels

## Citation

Based on methodology from:
```
@article{brand2025synthetic,
  title={Can LLMs Simulate Human Consumer Behavior?},
  author={Brand, James and others},
  journal={arXiv preprint arXiv:2510.08338},
  year={2025}
}
```
