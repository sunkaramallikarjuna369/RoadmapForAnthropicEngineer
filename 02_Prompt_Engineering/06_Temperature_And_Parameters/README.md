# 🌡️ Temperature And Parameters

## 🎯 What You Will Learn
- Understanding Temperature And Parameters and when to use it
- Practical examples with real code
- Common mistakes and how to avoid them
- Hands-on exercises to build skill

## ⏱️ Time Required
25 minutes

## 📋 Prerequisites
- [XML Tags And Structure](../05_XML_Tags_And_Structure/README.md)

---

## 🧠 The Concept (Plain English First)

Temperature controls how creative vs precise Claude's responses are. Temperature 0 = consistent and deterministic. Temperature 1 = creative and varied. Most production apps use 0-0.3.

**Analogy:** Temperature 0 = accountant (same answer every time). Temperature 1 = poet (different beautiful verse each time).

---

## 🔍 How It Actually Works

This technique works because Claude processes prompts sequentially. By providing structure (few-shot examples, step-by-step thinking, XML tags, or specific parameters), you constrain the output space and get more predictable, higher-quality results.

---

## 💻 Your First Example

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

## ⚠️ Common Mistakes Beginners Make

**Mistake: Not using this technique when needed**
```
❌ # Temperature 1 for data extraction (inconsistent results!)
client.messages.create(temperature=1, ...)

✅ # Temperature 0 for data extraction (consistent results)
client.messages.create(temperature=0, ...)
```

---

## ✅ Key Takeaways
- Temperature controls how creative vs precise Claude's responses are. Temperature
- Practice with real examples to build intuition
- Combine with other prompt engineering techniques for best results
- Always test with different inputs to verify consistency

---

## ➡️ Next Steps
[07 Prompt Anti Patterns](../07_Prompt_Anti_Patterns/README.md)
