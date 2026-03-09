#!/usr/bin/env python3
"""
🌡️ Temperature And Parameters — Working examples and utilities.
"""
import os
import json

# ─── Demonstration ───────────────────────────────────────────────────────────

import anthropic
client = anthropic.Anthropic()

# Temperature 0 — deterministic, same output each time
precise = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=100,
    temperature=0,  # Most consistent
    messages=[{"role": "user", "content": "What is 2+2?"}]
)

# Temperature 1 — creative, varied outputs
creative = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=100,
    temperature=1,  # Most creative
    messages=[{"role": "user", "content": "Write a metaphor for coding."}]
)

# Guide:
# 0.0 = Code generation, data extraction, classification
# 0.3 = General tasks, Q&A
# 0.7 = Creative writing, brainstorming
# 1.0 = Maximum creativity and variation


# ─── Utility Functions ───────────────────────────────────────────────────────

def demonstrate():
    """Show the technique in action."""
    print("🌡️ Temperature And Parameters — Demonstration")
    print("=" * 60)
    print()
    print("Concept: Temperature controls how creative vs precise Claude's responses are. Temperature...")
    print()
    print("Analogy: Temperature 0 = accountant (same answer every time). Temperature 1 = poet (diffe...")
    print()
    print("See example code above for implementation.")
    print()
    print("✅ Key insight: Temperature controls how creative vs precise Claude's respon")


if __name__ == "__main__":
    demonstrate()
