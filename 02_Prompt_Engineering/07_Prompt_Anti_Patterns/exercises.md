# 🏋️ Exercises — 🚫 Prompt Anti-Patterns

## Exercise 1: Basic Implementation
Implement the technique shown in this topic with your own example.

**Solution:**
```python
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
```

---

## Exercise 2: Compare With and Without
Test the same prompt with and without this technique to see the difference.

**Solution:**
```python
without = "Answer this question directly."
with_technique = "Use the technique from this topic to structure your response."

# Compare:
# - Response quality
# - Consistency across runs
# - Format compliance
print("Without technique: Less structured, more variable")
print("With technique: More structured, more consistent")
```

---

## Exercise 3: Edge Case Testing
Test the technique with unusual or tricky inputs.

**Solution:**
```python
edge_cases = [
    "",              # Empty input
    "a" * 10000,    # Very long input
    "\n\n\n",       # Only whitespace
    "<script>",      # Potential injection
]

for case in edge_cases:
    print(f"Testing: {repr(case[:20])}")
    # Apply technique and check if it handles gracefully
```

---

## Exercise 4: Production Template
Build a reusable template incorporating this technique.

**Solution:**
```python
def apply_technique(user_input: str, context: str = "") -> str:
    prompt = f"Using Prompt Anti-Patterns:\n\n"
    if context:
        prompt += f"Context: {context}\n\n"
    prompt += f"Input: {user_input}"
    return prompt

result = apply_technique("Sample input", "Sample context")
print(result)
```

---

## Exercise 5: Combination
Combine this technique with other prompt engineering methods.

**Solution:**
```python
def combined_prompt(user_input: str) -> str:
    return f"""You are a helpful AI assistant.

<instructions>
Apply the technique from this topic to process the following input.
Think step by step before answering.
</instructions>

<input>
{user_input}
</input>

<output_format>
Provide structured output with clear sections.
</output_format>"""

print(combined_prompt("Example query"))
```
