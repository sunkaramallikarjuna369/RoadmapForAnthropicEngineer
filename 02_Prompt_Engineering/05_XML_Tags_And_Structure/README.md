# 🏷️ XML Tags And Structure

## 🎯 What You Will Learn
- Understanding XML Tags And Structure and when to use it
- Practical examples with real code
- Common mistakes and how to avoid them
- Hands-on exercises to build skill

## ⏱️ Time Required
25 minutes

## 📋 Prerequisites
- [Chain of Thought](../04_Chain_Of_Thought/README.md)

---

## 🧠 The Concept (Plain English First)

XML tags let you organize complex prompts into clear sections. Claude was trained on XML-heavy data, so it understands and respects XML structure extremely well.

**Analogy:** Like using labeled folders in a filing cabinet — everything has a clear place, and Claude knows exactly where to find each piece of information.

---

## 🔍 How It Actually Works

This technique works because Claude processes prompts sequentially. By providing structure (few-shot examples, step-by-step thinking, XML tags, or specific parameters), you constrain the output space and get more predictable, higher-quality results.

---

## 💻 Your First Example

```python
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
```

---

## ⚠️ Common Mistakes Beginners Make

**Mistake: Not using this technique when needed**
```
❌ # Everything mashed together
"Review this code for bugs. The code is a Flask app. Here's the code: def login..."

✅ # Clear XML structure
"<context>Flask app</context>\n<code>def login...</code>\n<instructions>Find bugs</instructions>"
```

---

## ✅ Key Takeaways
- XML tags let you organize complex prompts into clear sections. Claude was traine
- Practice with real examples to build intuition
- Combine with other prompt engineering techniques for best results
- Always test with different inputs to verify consistency

---

## ➡️ Next Steps
[06 Temperature And Parameters](../06_Temperature_And_Parameters/README.md)
