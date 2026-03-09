# 🏋️ Exercises — 🧠 Chain of Thought

## Exercise 1: Basic Implementation
Implement the technique shown in this topic with your own example.

**Solution:**
```python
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
    prompt = f"Using Chain of Thought:\n\n"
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
