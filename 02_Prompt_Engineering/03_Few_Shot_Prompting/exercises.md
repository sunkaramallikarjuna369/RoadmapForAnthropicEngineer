# 🏋️ Exercises — 🎯 Few-Shot Prompting

## Exercise 1: Basic Implementation
Implement the technique shown in this topic with your own example.

**Solution:**
```python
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
    prompt = f"Using Few-Shot Prompting:\n\n"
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
