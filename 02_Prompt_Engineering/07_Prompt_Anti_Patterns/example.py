#!/usr/bin/env python3
"""
🚫 Prompt Anti-Patterns — Working examples and utilities.
"""
import os
import json

# ─── Demonstration ───────────────────────────────────────────────────────────

# Anti-pattern 1: Vague instructions
bad1 = "Help me with my code"
good1 = "Debug this Python function that should sort a list but returns None"

# Anti-pattern 2: No output format
bad2 = "What are the pros and cons of React?"
good2 = "List pros and cons of React in a 2-column table (Pro | Con), max 5 rows"

# Anti-pattern 3: Contradictory instructions
bad3 = "Be very brief and give me detailed examples with explanations"
good3 = "Give a concise explanation (under 50 words) with 1 code example"

# Anti-pattern 4: Too much in one prompt
bad4 = "Explain Python, write me a web app, debug this code, and suggest improvements"
good4 = "Explain what Python decorators are with one example"

# Anti-pattern 5: No context
bad5 = "Fix the bug"
good5 = "Fix the TypeError on line 15 of this Flask route handler: [code]"

print("5 Anti-Patterns to avoid!")


# ─── Utility Functions ───────────────────────────────────────────────────────

def demonstrate():
    """Show the technique in action."""
    print("🚫 Prompt Anti-Patterns — Demonstration")
    print("=" * 60)
    print()
    print("Concept: Anti-patterns are common prompting mistakes that lead to poor results. Learning ...")
    print()
    print("Analogy: Like learning to drive — knowing to stop at red lights is good, but knowing NOT ...")
    print()
    print("See example code above for implementation.")
    print()
    print("✅ Key insight: Anti-patterns are common prompting mistakes that lead to poo")


if __name__ == "__main__":
    demonstrate()
