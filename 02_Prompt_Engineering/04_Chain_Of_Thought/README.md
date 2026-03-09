# 🧠 Chain of Thought

## 🎯 What You Will Learn
- Understanding Chain of Thought and when to use it
- Practical examples with real code
- Common mistakes and how to avoid them
- Hands-on exercises to build skill

## ⏱️ Time Required
25 minutes

## 📋 Prerequisites
- [Few-Shot Prompting](../03_Few_Shot_Prompting/README.md)

---

## 🧠 The Concept (Plain English First)

Chain of Thought (CoT) prompting asks Claude to 'think step by step' before giving a final answer. This forces systematic reasoning and dramatically improves accuracy on complex problems.

**Analogy:** Like asking a math student to show their work — the act of writing out steps catches mistakes that mental math misses.

---

## 🔍 How It Actually Works

This technique works because Claude processes prompts sequentially. By providing structure (few-shot examples, step-by-step thinking, XML tags, or specific parameters), you constrain the output space and get more predictable, higher-quality results.

---

## 💻 Your First Example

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

## ⚠️ Common Mistakes Beginners Make

**Mistake: Not using this technique when needed**
```
❌ "What is the answer to this math problem?"

✅ "Think step by step. Show your reasoning before the final answer."
```

---

## ✅ Key Takeaways
- Chain of Thought (CoT) prompting asks Claude to 'think step by step' before givi
- Practice with real examples to build intuition
- Combine with other prompt engineering techniques for best results
- Always test with different inputs to verify consistency

---

## ➡️ Next Steps
[05 XML Tags And Structure](../05_XML_Tags_And_Structure/README.md)
