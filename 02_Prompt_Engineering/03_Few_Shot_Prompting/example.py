#!/usr/bin/env python3
"""
🎯 Few-Shot Prompting — Working examples and utilities.
"""
import os
import json

# ─── Demonstration ───────────────────────────────────────────────────────────

def few_shot_classify(text):
    prompt = """Classify the sentiment of customer reviews.

Examples:
Review: "This product changed my life! Amazing quality."
Sentiment: POSITIVE

Review: "Broke after 2 days. Terrible customer service."
Sentiment: NEGATIVE

Review: "It's okay. Does the job but nothing special."
Sentiment: NEUTRAL

Review: "{text}"
Sentiment:"""
    return prompt.format(text=text)

# Test
print(few_shot_classify("Love this! Best purchase ever."))


# ─── Utility Functions ───────────────────────────────────────────────────────

def demonstrate():
    """Show the technique in action."""
    print("🎯 Few-Shot Prompting — Demonstration")
    print("=" * 60)
    print()
    print("Concept: Few-shot prompting means teaching Claude by example. Instead of explaining rules...")
    print()
    print("Analogy: Like showing a new chef 3 example dishes before asking them to cook — they learn...")
    print()
    print("See example code above for implementation.")
    print()
    print("✅ Key insight: Few-shot prompting means teaching Claude by example. Instead")


if __name__ == "__main__":
    demonstrate()
