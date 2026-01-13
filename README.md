# Synthetic Focus Group

A Claude Code plugin that tests marketing messages, product concepts, and landing pages against synthetic customer personas using academic-backed methodology.

## What This Does

When you ask an LLM to rate a headline 1-5, it gives useless feedback (everything clusters around 3-4). This plugin uses the **Semantic Similarity Rating (SSR)** methodology from academic research to produce realistic engagement predictions that match human survey responses.

**Instead of:** "Rate this headline 1-5"

**We do:**
1. Generate natural language responses from realistic personas
2. Score those responses semantically against reference statements
3. Produce probability distributions that predict real engagement

Based on the paper: ["Can LLMs Simulate Human Consumer Behavior?"](https://arxiv.org/abs/2510.08338) (arXiv:2510.08338)

## Use Cases

- **Landing page headlines** - Test variants before A/B testing
- **Product positioning** - Find messaging that resonates with your ICP
- **Email subject lines** - Predict open rates by segment
- **Social media posts** - Test engagement before posting
- **Pricing page copy** - Validate value communication
- **New product concepts** - Get early signal on product-market fit

## Installation

### Option 1: Clone from GitHub

```bash
# Clone to your Claude Code plugins folder
git clone https://github.com/johnchurch/synthetic-focus-group ~/.claude/plugins/synthetic-focus-group

# Copy the skill to auto-load location
cp -r ~/.claude/plugins/synthetic-focus-group/skills/focus-group ~/.claude/skills/
```

### Option 2: Manual Installation

1. Download or copy this repository to `~/.claude/plugins/synthetic-focus-group/`
2. Copy `skills/focus-group/` to `~/.claude/skills/focus-group/`
3. Restart Claude Code

## Usage

### Quick Test

Just ask naturally in Claude Code:

```
Test this headline: "Ship 10x faster with AI-powered development"
```

```
What would enterprise buyers think of this landing page?
```

```
Which is better for a cold email: "Save time" or "Move faster"?
```

### Slash Commands

| Command | Description |
|---------|-------------|
| `/focus-group:test "message"` | Test a single message against personas |
| `/focus-group:compare "A" vs "B"` | A/B test multiple variants |
| `/focus-group:analyze file.tsx` | Analyze existing marketing content |
| `/focus-group:personas` | View and manage persona sets |
| `/focus-group:help` | Show help and usage info |

### Examples

**Test a headline:**
```
/focus-group:test "Find your perfect rent-to-own home — no bank required"
```

**Compare variants:**
```
/focus-group:compare "Save time on code review" vs "Ship faster with AI" vs "10x your development speed"
```

**Analyze a landing page:**
```
/focus-group:analyze app/routes/landing.tsx
```

**Test with specific personas:**
```
/focus-group:test "Enterprise-grade security" --personas enterprise
```

## How SSR Scoring Works

### Reference Scale

Each persona's natural language response is scored against these reference statements:

| Score | Meaning |
|-------|---------|
| 5 | "This is exactly what I need. I'm definitely signing up/clicking/buying right now." |
| 4 | "This looks promising and relevant. I'd probably check it out and learn more." |
| 3 | "It's okay, nothing special. I might look if I have time but it's not urgent." |
| 2 | "Not really for me. I'd probably scroll past or close this." |
| 1 | "This is irrelevant or off-putting. I'd actively avoid this." |

### Output Metrics

- **Mean Score** - Average across all personas (aim for 3.5+)
- **Engagement Rate** - % scoring 4-5 (likely to convert)
- **Rejection Rate** - % scoring 1-2 (wrong audience signal)
- **Distribution** - Visual histogram of score spread

### Example Output

```
## Focus Group Results: "Ship 10x faster"

### Distribution
5 ████████░░░░ 25%  <- Definitely engaging
4 ██████████░░ 35%  <- Probably interested
3 ████░░░░░░░░ 15%  <- Neutral
2 ████░░░░░░░░ 15%  <- Probably bouncing
1 ██░░░░░░░░░░ 10%  <- Immediate rejection

Mean: 3.5/5 | Engagement: 60% | Rejection: 25%
```

## Default Personas

The plugin comes with a startup founder persona set:

1. **Technical Sarah** - Solo founder building MVP, values speed and simplicity
2. **Non-Tech Nathan** - Business founder, needs execution help
3. **Growth Grace** - Series A/B CEO, focused on scaling
4. **Enterprise Evan** - IT Director, process and security-driven
5. **Developer Derek** - Senior dev evaluating tools for the team
6. **Marketing Maya** - SMB marketer wearing many hats

Additional persona sets included:
- **B2B Enterprise** - C-suite, technical evaluators, procurement, security
- **Consumer** - Early adopters, pragmatists, price-conscious buyers

### Custom Personas

Edit `~/.claude/plugins/synthetic-focus-group/data/personas.json` or use:

```
/focus-group:personas add "Enterprise CISO, Fortune 500, security-obsessed"
```

## File Structure

```
synthetic-focus-group/
├── .claude-plugin/
│   └── plugin.json        # Plugin manifest
├── commands/
│   ├── test.md            # /focus-group:test
│   ├── compare.md         # /focus-group:compare
│   ├── analyze.md         # /focus-group:analyze
│   ├── personas.md        # /focus-group:personas
│   └── help.md            # /focus-group:help
├── skills/
│   └── focus-group/
│       └── SKILL.md       # Auto-invoked skill
├── scripts/
│   ├── ssr.py             # SSR scoring (optional, for batch)
│   └── generate_responses.py  # Batch response generation
├── data/
│   └── personas.json      # Default persona definitions
└── README.md
```

## Optional: Python Scripts for Batch Processing

For large-scale testing with actual embeddings:

```bash
# Install dependencies
pip install openai anthropic

# Set API key
export OPENAI_API_KEY=sk-...

# Score a single response
python scripts/ssr.py -r "This looks really useful, I'd definitely try it"

# Batch process responses
python scripts/ssr.py --batch responses.json --output results.csv
```

## Tips for Best Results

1. **Test relative performance** - A/B comparisons are more reliable than absolute scores
2. **Specify context** - "cold email subject" behaves differently than "landing page headline"
3. **Use appropriate personas** - B2B vs B2C, enterprise vs SMB matters
4. **Include anti-personas** - Testing who this DOESN'T work for is valuable
5. **Run multiple variants** - Patterns emerge across options

## Citation

Based on methodology from:

```bibtex
@article{brand2025synthetic,
  title={Can LLMs Simulate Human Consumer Behavior?},
  author={Brand, James and others},
  journal={arXiv preprint arXiv:2510.08338},
  year={2025}
}
```

## License

MIT License - Use freely, attribution appreciated.
