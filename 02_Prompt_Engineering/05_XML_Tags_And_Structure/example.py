#!/usr/bin/env python3
"""
🏷️ XML Tags And Structure — Working examples and utilities.
"""
import os
import json

# ─── Demonstration ───────────────────────────────────────────────────────────

prompt = """<context>
You are reviewing code for a Python Flask web application.
The app handles user authentication and payment processing.
</context>

<instructions>
Review the code for:
1. Security vulnerabilities
2. Performance issues
3. Code style problems
</instructions>

<code>
def login(username, password):
    query = f"SELECT * FROM users WHERE name='{username}'"
    result = db.execute(query)
    return result
</code>

<output_format>
For each issue found:
- Severity: HIGH/MEDIUM/LOW
- Description: What's wrong
- Fix: How to fix it
</output_format>"""

print(prompt)


# ─── Utility Functions ───────────────────────────────────────────────────────

def demonstrate():
    """Show the technique in action."""
    print("🏷️ XML Tags And Structure — Demonstration")
    print("=" * 60)
    print()
    print("Concept: XML tags let you organize complex prompts into clear sections. Claude was traine...")
    print()
    print("Analogy: Like using labeled folders in a filing cabinet — everything has a clear place, a...")
    print()
    print("See example code above for implementation.")
    print()
    print("✅ Key insight: XML tags let you organize complex prompts into clear section")


if __name__ == "__main__":
    demonstrate()
