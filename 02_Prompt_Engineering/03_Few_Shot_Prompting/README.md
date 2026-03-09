# 🎯 Few-Shot Prompting

## 🎯 What You Will Learn
- Understanding Few-Shot Prompting and when to use it
- Practical examples with real code
- Common mistakes and how to avoid them
- Hands-on exercises to build skill

## ⏱️ Time Required
30 minutes

## 📋 Prerequisites
- [System Prompts](../02_System_Prompts/README.md)

---

## 🧠 The Concept (Plain English First)

Few-shot prompting means teaching Claude by example. Instead of explaining rules, you show 2-3 examples of input→output pairs, and Claude learns the pattern.

**Analogy:** Like showing a new chef 3 example dishes before asking them to cook — they learn your style from examples rather than long descriptions.

---

## 🔍 How It Actually Works

This technique works because Claude processes prompts sequentially. By providing structure (few-shot examples, step-by-step thinking, XML tags, or specific parameters), you constrain the output space and get more predictable, higher-quality results.

---

## 💻 Your First Example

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

## ⚠️ Common Mistakes Beginners Make

**Mistake: Not using this technique when needed**
```
❌ # Zero-shot (inconsistent format)
"Classify: 'Great product!'"

✅ # Few-shot (consistent format)
"Examples:\nInput: 'Love it' → POSITIVE\nInput: 'Hate it' → NEGATIVE\nNow classify: 'Great product!'"
```

---

## ✅ Key Takeaways
- Few-shot prompting means teaching Claude by example. Instead of explaining rules
- Practice with real examples to build intuition
- Combine with other prompt engineering techniques for best results
- Always test with different inputs to verify consistency

---

## ➡️ Next Steps
[04 Chain Of Thought](../04_Chain_Of_Thought/README.md)
