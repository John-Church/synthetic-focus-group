---
name: focus-group:analyze
description: Analyze existing marketing content (landing pages, emails, copy) with synthetic focus group feedback
allowed-tools: Read, Write, Bash, Grep, Glob, WebFetch
---

# Synthetic Focus Group: Content Analysis

Perform a comprehensive focus group analysis on existing marketing content - landing pages, email sequences, product pages, or any marketing material.

## Your Task

Analyze the provided content as a synthetic focus group would, providing actionable feedback on:
1. **First Impressions** - What personas think in the first 5 seconds
2. **Value Proposition Clarity** - Is it clear what you're offering?
3. **Objection Points** - Where do personas hesitate or bounce?
4. **Call-to-Action Effectiveness** - Will they click/convert?
5. **Overall Engagement Prediction** - SSR scores

## Analysis Process

### Step 1: Load Content
- If given a file path, read the file
- If given a URL, fetch and parse it
- If given component code (JSX/TSX), extract the user-visible text

### Step 2: Identify Key Elements
Parse the content to identify:
- **Headline/H1** - Primary message
- **Subheadline** - Supporting message
- **Value props** - Key benefits listed
- **Social proof** - Testimonials, logos, stats
- **CTA** - Call to action buttons/links
- **Objection handlers** - FAQs, guarantees, etc.

### Step 3: Run Persona Walk-throughs
For each persona, simulate their experience:

1. **First Impression (0-5 seconds)**
   - What catches their eye?
   - Immediate reaction to headline
   - Do they understand what this is?

2. **Scanning Phase (5-30 seconds)**
   - What do they look for?
   - Do they find it?
   - Any confusion or friction?

3. **Evaluation Phase (if they stay)**
   - Does this solve their problem?
   - Is it credible?
   - What objections arise?

4. **Decision Point**
   - Would they click the CTA?
   - What would stop them?
   - What would convince them?

### Step 4: Score Using SSR
Apply SSR methodology to generate engagement predictions for each persona and overall.

### Step 5: Generate Recommendations
Prioritized, specific suggestions to improve conversion.

## Output Format

```markdown
## Content Analysis: [Page/Content Name]

### Content Summary
- **Type**: [Landing page / Email / Product page / etc.]
- **Primary CTA**: [The main action you want users to take]
- **Target Audience**: [Who this appears to be for]

---

## Key Elements Identified

| Element | Content | Assessment |
|---------|---------|------------|
| Headline | "[headline]" | [strong/weak/unclear] |
| Subheadline | "[subheadline]" | [strong/weak/unclear] |
| Value Prop 1 | "[prop]" | [resonates/generic/confusing] |
| CTA | "[button text]" | [compelling/weak/unclear] |
| Social Proof | [description] | [credible/weak/missing] |

---

## Persona Walk-throughs

### [Persona 1: Technical Sarah]
**Profile**: Solo technical founder, building MVP

**First Impression (0-5s)**
> "[What they think/feel immediately]"

**Scanning Behavior**
- Looks for: [what they scan for]
- Finds: [what they actually find]
- Misses: [what they don't notice]

**Key Objections**
1. [Objection 1]
2. [Objection 2]

**Decision**
- **Would convert?** [Yes/No/Maybe]
- **Why**: [reasoning]
- **SSR Score**: X/5

---

[Continue for each persona...]

---

## Aggregate Analysis

### SSR Results
| Metric | Score |
|--------|-------|
| Mean Engagement | X.X / 5 |
| Conversion Prediction | XX% |
| Bounce Risk | XX% |

### Distribution
```
5 ████████░░░░ 25%  <- "Definitely converting"
4 ██████████░░ 35%  <- "Probably interested"
3 ████░░░░░░░░ 15%  <- "Meh, might bounce"
2 ████░░░░░░░░ 15%  <- "Probably leaving"
1 ██░░░░░░░░░░ 10%  <- "Immediate bounce"
```

### Segment Performance
| Segment | Score | Conversion Pred. |
|---------|-------|------------------|
| Technical founders | X.X | XX% |
| Enterprise buyers | X.X | XX% |
| Marketing managers | X.X | XX% |

---

## Critical Issues

### 1. [Issue Name]
**Impact**: [High/Medium/Low]
**What's wrong**: [Description]
**Personas affected**: [Which ones]
**Suggested fix**: [Specific recommendation]

### 2. [Issue Name]
...

---

## Recommendations (Prioritized)

### Quick Wins (Implement Today)
1. **[Change]**: [Why it helps] - Expected impact: +X% conversion
2. **[Change]**: [Why it helps] - Expected impact: +X% conversion

### Medium Effort
1. **[Change]**: [Why and how]
2. **[Change]**: [Why and how]

### Larger Improvements
1. **[Change]**: [Why and how]

---

## Suggested A/B Tests

Based on this analysis, consider testing:

1. **Headline**: "[Current]" vs "[Suggested alternative]"
2. **CTA**: "[Current]" vs "[Suggested alternative]"
3. **Value prop order**: [Current order] vs [Suggested order]
```

## Handling Different Content Types

### Landing Pages (JSX/TSX/HTML)
- Extract visible text content
- Identify component structure
- Note visual hierarchy from code

### Emails
- Subject line analysis (critical)
- Preview text analysis
- Body content flow
- CTA placement

### Product Pages
- Feature presentation
- Pricing clarity
- Comparison to alternatives
- Purchase flow friction

### Social Media Posts
- Hook effectiveness (first line)
- Engagement drivers
- Call-to-action clarity

## Example Usage

```
/focus-group:analyze app/routes/landing.tsx
/focus-group:analyze https://mysite.com/pricing
/focus-group:analyze marketing/email-sequence.md
/focus-group:analyze --file homepage.html --personas enterprise
```
