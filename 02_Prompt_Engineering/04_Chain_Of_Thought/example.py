#!/usr/bin/env python3
"""
🧠 Chain of Thought — Working examples and utilities.
"""
import os
import json

# ─── Demonstration ───────────────────────────────────────────────────────────

# Without CoT — may get wrong answer
prompt_no_cot = "What is 17 * 28 + 15 - 9 * 3?"

# With CoT — forces step-by-step reasoning
prompt_cot = """Solve: 17 * 28 + 15 - 9 * 3

Think step by step:
1. First, calculate each multiplication
2. Then, add and subtract left to right
3. Show your work
4. Give the final answer"""

print("Without CoT: Just gives answer (may be wrong)")
print("With CoT: Shows work, catches errors")


# ─── Utility Functions ───────────────────────────────────────────────────────

def demonstrate():
    """Show the technique in action."""
    print("🧠 Chain of Thought — Demonstration")
    print("=" * 60)
    print()
    print("Concept: Chain of Thought (CoT) prompting asks Claude to 'think step by step' before givi...")
    print()
    print("Analogy: Like asking a math student to show their work — the act of writing out steps cat...")
    print()
    print("See example code above for implementation.")
    print()
    print("✅ Key insight: Chain of Thought (CoT) prompting asks Claude to 'think step ")


if __name__ == "__main__":
    demonstrate()
