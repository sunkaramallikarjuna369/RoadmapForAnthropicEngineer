# 🚫 Prompt Anti-Patterns

## 🎯 What You Will Learn
- Understanding Prompt Anti-Patterns and when to use it
- Practical examples with real code
- Common mistakes and how to avoid them
- Hands-on exercises to build skill

## ⏱️ Time Required
25 minutes

## 📋 Prerequisites
- [Temperature And Parameters](../06_Temperature_And_Parameters/README.md)

---

## 🧠 The Concept (Plain English First)

Anti-patterns are common prompting mistakes that lead to poor results. Learning what NOT to do is just as important as learning what to do.

**Analogy:** Like learning to drive — knowing to stop at red lights is good, but knowing NOT to text while driving is just as critical.

---

## 🔍 How It Actually Works

This technique works because Claude processes prompts sequentially. By providing structure (few-shot examples, step-by-step thinking, XML tags, or specific parameters), you constrain the output space and get more predictable, higher-quality results.

---

## 💻 Your First Example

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

## ⚠️ Common Mistakes Beginners Make

**Mistake: Not using this technique when needed**
```
❌ "Help me with my code"  # No context, no specifics, no format

✅ "Debug line 15 of this Flask handler. Return: bug description + fixed code."
```

---

## ✅ Key Takeaways
- Anti-patterns are common prompting mistakes that lead to poor results. Learning 
- Practice with real examples to build intuition
- Combine with other prompt engineering techniques for best results
- Always test with different inputs to verify consistency

---

## ➡️ Next Steps
[07 Prompt Anti Patterns](../07_Prompt_Anti_Patterns/README.md)
