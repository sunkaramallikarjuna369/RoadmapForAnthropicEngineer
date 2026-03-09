# 🏋️ Exercises — 🌡️ Temperature And Parameters

## Exercise 1: Basic Implementation
Implement the technique shown in this topic with your own example.

**Solution:**
```python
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
    prompt = f"Using Temperature And Parameters:\n\n"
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
