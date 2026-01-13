#!/usr/bin/env python3
"""
Semantic Similarity Rating (SSR) Implementation

This script implements the SSR methodology from:
"Can LLMs Simulate Human Consumer Behavior?" (arXiv:2510.08338)

Usage:
    python ssr.py --response "User's natural language response"
    python ssr.py --batch responses.json --output results.csv
"""

import argparse
import json
import os
import sys
from typing import Optional

# Reference statements for engagement scale (1-5)
REFERENCE_STATEMENTS = {
    5: "This is exactly what I need. I'm definitely signing up, clicking, or buying right now.",
    4: "This looks promising and relevant. I'd probably check it out and learn more.",
    3: "It's okay, nothing special. I might look if I have time but it's not urgent.",
    2: "Not really for me. I'd probably scroll past or close this.",
    1: "This is irrelevant or off-putting. I'd actively avoid this.",
}

def get_openai_client():
    """Initialize OpenAI client if API key available."""
    try:
        from openai import OpenAI
        api_key = os.environ.get("OPENAI_API_KEY")
        if not api_key:
            return None
        return OpenAI(api_key=api_key)
    except ImportError:
        return None

def get_embedding(client, text: str, model: str = "text-embedding-3-small") -> list[float]:
    """Get embedding vector for text."""
    response = client.embeddings.create(input=text, model=model)
    return response.data[0].embedding

def cosine_similarity(vec1: list[float], vec2: list[float]) -> float:
    """Calculate cosine similarity between two vectors."""
    import math
    dot_product = sum(a * b for a, b in zip(vec1, vec2))
    norm1 = math.sqrt(sum(a * a for a in vec1))
    norm2 = math.sqrt(sum(b * b for b in vec2))
    if norm1 == 0 or norm2 == 0:
        return 0.0
    return dot_product / (norm1 * norm2)

def ssr_score_with_embeddings(response: str, client) -> dict:
    """
    Calculate SSR score using actual embeddings.

    Returns:
        dict with 'score', 'distribution', and 'similarities'
    """
    # Get embedding for the response
    response_embedding = get_embedding(client, response)

    # Get embeddings for reference statements
    similarities = {}
    for score, ref_text in REFERENCE_STATEMENTS.items():
        ref_embedding = get_embedding(client, ref_text)
        sim = cosine_similarity(response_embedding, ref_embedding)
        similarities[score] = sim

    # Convert to probability distribution (softmax-like)
    import math
    total = sum(math.exp(s * 5) for s in similarities.values())  # temperature scaling
    distribution = {k: math.exp(v * 5) / total for k, v in similarities.items()}

    # Calculate expected score
    expected_score = sum(score * prob for score, prob in distribution.items())

    # Determine most likely score
    most_likely = max(similarities.keys(), key=lambda k: similarities[k])

    return {
        "score": most_likely,
        "expected_score": round(expected_score, 2),
        "distribution": {k: round(v, 3) for k, v in distribution.items()},
        "similarities": {k: round(v, 4) for k, v in similarities.items()},
    }

def ssr_score_heuristic(response: str) -> dict:
    """
    Calculate SSR score using keyword heuristics (no API needed).
    Less accurate than embeddings but works offline.
    """
    response_lower = response.lower()

    # Positive signals
    strong_positive = ["definitely", "exactly", "perfect", "love", "need this", "signing up", "buying"]
    moderate_positive = ["interesting", "promising", "would try", "check out", "learn more", "looks good"]
    neutral = ["maybe", "might", "okay", "not sure", "depends"]
    moderate_negative = ["probably not", "not for me", "skip", "pass", "meh"]
    strong_negative = ["no way", "terrible", "waste", "avoid", "hate", "annoying", "spam"]

    scores = {5: 0, 4: 0, 3: 0, 2: 0, 1: 0}

    for word in strong_positive:
        if word in response_lower:
            scores[5] += 2
    for word in moderate_positive:
        if word in response_lower:
            scores[4] += 2
    for word in neutral:
        if word in response_lower:
            scores[3] += 2
    for word in moderate_negative:
        if word in response_lower:
            scores[2] += 2
    for word in strong_negative:
        if word in response_lower:
            scores[1] += 2

    # Default to neutral if no signals
    if sum(scores.values()) == 0:
        scores[3] = 1

    # Normalize to distribution
    total = sum(scores.values())
    distribution = {k: v / total for k, v in scores.items()}

    # Calculate expected score
    expected_score = sum(score * prob for score, prob in distribution.items())
    most_likely = max(scores.keys(), key=lambda k: scores[k])

    return {
        "score": most_likely,
        "expected_score": round(expected_score, 2),
        "distribution": {k: round(v, 3) for k, v in distribution.items()},
        "method": "heuristic",
    }

def score_response(response: str, use_embeddings: bool = True) -> dict:
    """
    Score a response using SSR methodology.
    Falls back to heuristics if embeddings unavailable.
    """
    if use_embeddings:
        client = get_openai_client()
        if client:
            try:
                return ssr_score_with_embeddings(response, client)
            except Exception as e:
                print(f"Warning: Embedding failed ({e}), falling back to heuristics", file=sys.stderr)

    return ssr_score_heuristic(response)

def process_batch(input_file: str, output_file: Optional[str] = None, use_embeddings: bool = True):
    """Process a batch of responses from JSON file."""
    with open(input_file) as f:
        data = json.load(f)

    results = []
    for item in data:
        response = item.get("response", "")
        persona = item.get("persona", "unknown")
        variant = item.get("variant", "default")

        score_result = score_response(response, use_embeddings)
        results.append({
            "persona": persona,
            "variant": variant,
            "response": response[:100] + "..." if len(response) > 100 else response,
            **score_result,
        })

    if output_file:
        if output_file.endswith(".csv"):
            import csv
            with open(output_file, "w", newline="") as f:
                writer = csv.DictWriter(f, fieldnames=results[0].keys())
                writer.writeheader()
                writer.writerows(results)
        else:
            with open(output_file, "w") as f:
                json.dump(results, f, indent=2)
        print(f"Results written to {output_file}")
    else:
        print(json.dumps(results, indent=2))

    return results

def print_distribution(distribution: dict):
    """Print a visual distribution."""
    max_width = 20
    for score in [5, 4, 3, 2, 1]:
        prob = distribution.get(score, 0)
        bar_len = int(prob * max_width)
        bar = "█" * bar_len + "░" * (max_width - bar_len)
        print(f"{score} {bar} {prob*100:5.1f}%")

def main():
    parser = argparse.ArgumentParser(description="SSR Scoring for Focus Group Responses")
    parser.add_argument("--response", "-r", help="Single response to score")
    parser.add_argument("--batch", "-b", help="JSON file with batch of responses")
    parser.add_argument("--output", "-o", help="Output file (JSON or CSV)")
    parser.add_argument("--no-embeddings", action="store_true", help="Use heuristics instead of embeddings")
    parser.add_argument("--verbose", "-v", action="store_true", help="Verbose output")

    args = parser.parse_args()
    use_embeddings = not args.no_embeddings

    if args.batch:
        process_batch(args.batch, args.output, use_embeddings)
    elif args.response:
        result = score_response(args.response, use_embeddings)
        if args.verbose:
            print(f"\nResponse: {args.response[:100]}...")
            print(f"\nSSR Score: {result['score']}/5")
            print(f"Expected Score: {result['expected_score']}")
            print("\nDistribution:")
            print_distribution(result["distribution"])
            if "similarities" in result:
                print("\nRaw Similarities:")
                for score, sim in sorted(result["similarities"].items(), reverse=True):
                    print(f"  {score}: {sim:.4f}")
        else:
            print(json.dumps(result, indent=2))
    else:
        parser.print_help()
        sys.exit(1)

if __name__ == "__main__":
    main()
