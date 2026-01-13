#!/usr/bin/env python3
"""
Generate synthetic persona responses for focus group testing.

This script uses an LLM to generate natural language responses from
personas when they encounter marketing messages.

Usage:
    python generate_responses.py --message "Your headline" --personas personas.json
    python generate_responses.py --variants variants.json --personas personas.json -o responses.json
"""

import argparse
import json
import os
import sys
from pathlib import Path

def get_anthropic_client():
    """Initialize Anthropic client."""
    try:
        import anthropic
        api_key = os.environ.get("ANTHROPIC_API_KEY")
        if not api_key:
            return None
        return anthropic.Anthropic(api_key=api_key)
    except ImportError:
        return None

def get_openai_client():
    """Initialize OpenAI client."""
    try:
        from openai import OpenAI
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            return None
        return OpenAI(api_key=api_key)
    except ImportError:
        return None

def generate_response_anthropic(client, persona: dict, message: str, context: str = "landing page") -> str:
    """Generate response using Claude."""
    persona_desc = format_persona(persona)

    prompt = f"""You are role-playing as this person:

{persona_desc}

You just encountered this {context}:

"{message}"

As this persona, describe your honest, natural reaction in 2-3 sentences.
What do you think? Would you engage with this? Why or why not?

Respond only as this persona - no meta-commentary. Be authentic to their perspective."""

    response = client.messages.create(
        model="claude-sonnet-4-20250514",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.content[0].text

def generate_response_openai(client, persona: dict, message: str, context: str = "landing page") -> str:
    """Generate response using GPT-4."""
    persona_desc = format_persona(persona)

    prompt = f"""You are role-playing as this person:

{persona_desc}

You just encountered this {context}:

"{message}"

As this persona, describe your honest, natural reaction in 2-3 sentences.
What do you think? Would you engage with this? Why or why not?

Respond only as this persona - no meta-commentary. Be authentic to their perspective."""

    response = client.chat.completions.create(
        model="gpt-4o",
        max_tokens=300,
        messages=[{"role": "user", "content": prompt}]
    )

    return response.choices[0].message.content

def format_persona(persona: dict) -> str:
    """Format persona dict into readable description."""
    lines = []

    lines.append(f"**{persona.get('name', 'Unknown')}**")
    lines.append(persona.get('shortDescription', ''))

    if 'demographics' in persona:
        demo = persona['demographics']
        demo_parts = [f"{k}: {v}" for k, v in demo.items()]
        lines.append(f"Demographics: {', '.join(demo_parts)}")

    if 'psychographics' in persona:
        psych = persona['psychographics']
        if 'goals' in psych:
            lines.append(f"Goals: {', '.join(psych['goals'])}")
        if 'frustrations' in psych:
            lines.append(f"Frustrations: {', '.join(psych['frustrations'])}")
        if 'decisionFactors' in psych:
            lines.append(f"Decision factors: {', '.join(psych['decisionFactors'])}")

    if 'behavior' in persona:
        beh = persona['behavior']
        if 'dealbreakers' in beh:
            lines.append(f"Dealbreakers: {', '.join(beh['dealbreakers'])}")

    return "\n".join(lines)

def load_personas(filepath: str) -> list[dict]:
    """Load personas from JSON file."""
    with open(filepath) as f:
        data = json.load(f)

    # Handle both direct list and nested structure
    if isinstance(data, list):
        return data
    elif 'personas' in data:
        return data['personas']
    elif 'sets' in data:
        active_set = data.get('activeSet', list(data['sets'].keys())[0])
        return data['sets'][active_set]['personas']
    else:
        raise ValueError("Cannot parse personas file format")

def generate_all_responses(
    message: str,
    personas: list[dict],
    context: str = "landing page",
    provider: str = "auto"
) -> list[dict]:
    """Generate responses from all personas for a message."""

    # Try to get a client
    client = None
    client_type = None

    if provider in ("auto", "anthropic"):
        client = get_anthropic_client()
        if client:
            client_type = "anthropic"

    if client is None and provider in ("auto", "openai"):
        client = get_openai_client()
        if client:
            client_type = "openai"

    if client is None:
        print("Error: No LLM API key found. Set ANTHROPIC_API_KEY or OPENAI_API_KEY", file=sys.stderr)
        sys.exit(1)

    results = []
    for persona in personas:
        print(f"Generating response for {persona.get('name', 'Unknown')}...", file=sys.stderr)

        if client_type == "anthropic":
            response = generate_response_anthropic(client, persona, message, context)
        else:
            response = generate_response_openai(client, persona, message, context)

        results.append({
            "persona": persona.get('name', 'Unknown'),
            "persona_id": persona.get('id', ''),
            "message": message,
            "context": context,
            "response": response,
        })

    return results

def main():
    parser = argparse.ArgumentParser(description="Generate persona responses for focus group testing")
    parser.add_argument("--message", "-m", help="Message to test")
    parser.add_argument("--variants", "-V", help="JSON file with multiple message variants")
    parser.add_argument("--personas", "-p", required=True, help="Personas JSON file")
    parser.add_argument("--context", "-c", default="landing page", help="Context (landing page, email, social post)")
    parser.add_argument("--output", "-o", help="Output file (JSON)")
    parser.add_argument("--provider", choices=["auto", "anthropic", "openai"], default="auto", help="LLM provider")

    args = parser.parse_args()

    personas = load_personas(args.personas)
    print(f"Loaded {len(personas)} personas", file=sys.stderr)

    all_results = []

    if args.variants:
        with open(args.variants) as f:
            variants = json.load(f)
        for i, variant in enumerate(variants):
            msg = variant if isinstance(variant, str) else variant.get('message', variant.get('text', ''))
            print(f"\nProcessing variant {i+1}/{len(variants)}: {msg[:50]}...", file=sys.stderr)
            results = generate_all_responses(msg, personas, args.context, args.provider)
            for r in results:
                r['variant'] = f"variant_{i+1}"
            all_results.extend(results)
    elif args.message:
        all_results = generate_all_responses(args.message, personas, args.context, args.provider)
    else:
        parser.print_help()
        sys.exit(1)

    if args.output:
        with open(args.output, 'w') as f:
            json.dump(all_results, f, indent=2)
        print(f"\nResults written to {args.output}", file=sys.stderr)
    else:
        print(json.dumps(all_results, indent=2))

if __name__ == "__main__":
    main()
