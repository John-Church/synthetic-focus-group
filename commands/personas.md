---
name: focus-group:personas
description: Create, view, and manage synthetic customer personas for focus group testing
allowed-tools: Read, Write, Bash, Grep, Glob
---

# Synthetic Focus Group: Persona Management

Manage the synthetic customer personas used in focus group tests.

## Persona Storage

Personas are stored in: `~/.claude/plugins/synthetic-focus-group/data/personas.json`

## Commands

### View Personas
Show current personas: `/focus-group:personas list`

### Add Persona
Add a new persona: `/focus-group:personas add "Enterprise CTO, 500+ employees, evaluates security-first"`

### Create Persona Set
Create a full set for a market: `/focus-group:personas create --market "B2B SaaS" --count 8`

### Reset to Defaults
Reset to startup defaults: `/focus-group:personas reset`

### Import from Description
Generate personas from ICP: `/focus-group:personas from-icp "Our ideal customer is a series A startup with 10-30 employees..."`

## Persona Schema

Each persona should include:

```json
{
  "id": "p1",
  "name": "Technical Sarah",
  "shortDescription": "Solo technical founder building MVP",
  "demographics": {
    "role": "Founder & CTO",
    "companySize": "1-5",
    "industry": "SaaS",
    "experience": "10+ years engineering"
  },
  "psychographics": {
    "goals": ["Ship MVP fast", "Validate idea", "Keep costs low"],
    "frustrations": ["Too many tools", "Enterprise pricing", "Complex setup"],
    "decisionFactors": ["Speed to value", "Developer experience", "Pricing transparency"]
  },
  "behavior": {
    "researchStyle": "Tries free tier immediately, reads docs",
    "purchaseTriggers": ["Clear ROI", "Easy integration", "Good docs"],
    "dealbreakers": ["Requires sales call", "No free tier", "Lock-in"]
  }
}
```

## Default Persona Sets

### Startup Founders (Default)
1. **Technical Solo Founder** - Building MVP alone, values speed and simplicity
2. **Non-Technical Founder** - Has vision, needs execution help
3. **Growth CEO** - 10-50 employees, focused on scaling
4. **Enterprise Buyer** - 100+ employees, procurement process
5. **Developer IC** - Evaluates tools for team adoption
6. **Marketing Manager** - SMB, wears many hats

### B2B SaaS
1. **VP Engineering** - Evaluates dev tools, team of 20+
2. **Product Manager** - Feature prioritization, roadmap
3. **DevOps Lead** - Infrastructure and reliability
4. **Security Officer** - Compliance and risk
5. **CFO** - Budget approval, ROI focus
6. **End User Developer** - Daily tool usage

### Consumer
1. **Early Adopter** - Loves new tech, influences others
2. **Pragmatist** - Needs proven solutions
3. **Price Sensitive** - Comparison shopper
4. **Brand Loyal** - Sticks with what works
5. **Convenience Seeker** - Values ease over features

### Enterprise
1. **C-Suite Sponsor** - Strategic decisions, big picture
2. **Technical Evaluator** - POC and integration assessment
3. **Procurement** - Vendor management, contracts
4. **IT Security** - Risk and compliance
5. **End User Champion** - Internal advocate
6. **Change Management** - Adoption and training

## Output Format

When listing personas:

```markdown
## Current Personas

**Set**: [Set Name] (N=[count])

| # | Name | Role | Key Trait |
|---|------|------|-----------|
| 1 | Technical Sarah | Solo Founder | Speed-focused |
| 2 | Enterprise Ed | IT Director | Security-first |
| ... | ... | ... | ... |

### Detailed Profiles

#### 1. Technical Sarah
- **Role**: Founder & CTO at early-stage startup
- **Company**: 1-5 employees, pre-seed
- **Goals**: Ship MVP fast, validate market
- **Frustrations**: Enterprise pricing, complex setup
- **Decision style**: Tries free tier first, values good docs

[Continue for each persona...]
```

## Creating Personas from ICP

When given an ICP (Ideal Customer Profile), generate personas that represent:
1. **Core ICP** (2-3 personas) - Exact match to description
2. **Adjacent segments** (2-3 personas) - Related but different
3. **Anti-personas** (1-2 personas) - Who this is NOT for (useful for testing rejection)

This gives realistic distribution in focus group results.

## Best Practices

1. **Include variety** - Different roles, company sizes, experience levels
2. **Add anti-personas** - People who SHOULDN'T buy (tests message clarity)
3. **Be specific** - "VP Engineering at Series B fintech" > "tech executive"
4. **Include motivations** - Goals and frustrations drive realistic responses
5. **Update regularly** - Personas should evolve with your market understanding
