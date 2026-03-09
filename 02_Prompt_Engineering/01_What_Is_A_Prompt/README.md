# 📝 What Is A Prompt?

## 🎯 What You Will Learn
- The anatomy of a good prompt: Role + Task + Context + Format + Constraints
- Why prompt quality directly determines output quality
- Bad prompt vs good prompt with real output comparisons
- The 5 building blocks of effective prompts

## ⏱️ Time Required
30 minutes

## 📋 Prerequisites
- [Models And Pricing](../../01_Claude_API_Fundamentals/05_Models_And_Pricing/README.md)

---

## 🧠 The Concept (Plain English First)

A prompt is the instruction you give to Claude. It's everything you type before pressing "send." The quality of your prompt directly determines the quality of Claude's response — garbage in, garbage out.

**Analogy:** Think of prompting like briefing a new employee on their first day. If you say "do some work," they won't know what to do. But if you say "You're a customer support agent. Read this FAQ document. When customers ask about returns, follow this policy. Keep responses under 3 sentences" — now they can succeed.

Every great prompt has 5 building blocks:
1. **Role** — Who should Claude be? ("You are a senior Python developer")
2. **Task** — What do you want done? ("Review this code for bugs")
3. **Context** — What background info does Claude need? ("This is a Flask API")
4. **Format** — How should the output look? ("Return as a numbered list")
5. **Constraints** — What are the rules? ("Be concise. No jargon.")

---

## 🔍 How It Actually Works (Under the Hood)

Claude processes your prompt as tokens. The model predicts the most likely helpful response based on:
1. Your system prompt (persistent instructions)
2. Your message history (context from previous turns)
3. Your latest message (the current request)

More specific prompts narrow down the space of possible responses, making the output more predictable and useful.

---

## 💻 Your First Example

```python
import anthropic
client = anthropic.Anthropic()

# ❌ BAD PROMPT — vague, no context, no format
bad_response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=256,
    messages=[{"role": "user", "content": "Tell me about Python."}]
)

# ✅ GOOD PROMPT — role, task, context, format, constraints
good_response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=256,
    messages=[{
        "role": "user",
        "content": (
            "You are a Python instructor for beginners. "
            "Explain what a Python list is. "
            "The student knows variables but hasn't learned data structures. "
            "Format: 1 sentence definition, then 2 code examples. "
            "Keep it under 100 words. No jargon."
        )
    }]
)
```

---

## 🏗️ Real-World Example: Prompt Template Builder

```python
def build_prompt(role: str, task: str, context: str = "",
                 output_format: str = "", constraints: str = "") -> str:
    parts = [f"You are {role}."]
    if context:
        parts.append(f"Context: {context}")
    parts.append(f"Task: {task}")
    if output_format:
        parts.append(f"Output format: {output_format}")
    if constraints:
        parts.append(f"Constraints: {constraints}")
    return "\n\n".join(parts)

prompt = build_prompt(
    role="a senior code reviewer",
    task="Review this Python function for bugs and improvements",
    context="This function processes user-uploaded CSV files in a Flask web app",
    output_format="Numbered list of issues, each with: severity (high/medium/low), description, suggested fix",
    constraints="Focus on security issues first. Be specific, not generic."
)
print(prompt)
```

---

## ⚠️ Common Mistakes Beginners Make

**Mistake 1: Too vague**
```
❌ "Summarize this"
✅ "Summarize this customer feedback email in 3 bullet points, focusing on product complaints and suggestions for improvement."
```

**Mistake 2: No output format specified**
```
❌ "What are the pros and cons of Python?"
✅ "List pros and cons of Python in a table with columns: Category, Pro, Con."
```

**Mistake 3: Contradictory instructions**
```
❌ "Be brief. Give me a detailed explanation with examples."
✅ "Give a concise explanation (under 100 words) with one code example."
```

---

## 🧪 Try It Yourself
1. Write a bad prompt and send it to Claude — note the output quality
2. Rewrite it using all 5 building blocks (Role, Task, Context, Format, Constraints)
3. Compare the outputs — the difference should be dramatic

---

## ✅ Key Takeaways
- Every great prompt has: Role + Task + Context + Format + Constraints
- More specific prompts → more useful responses
- Always specify the output format you want
- Test bad vs good prompts to see the difference yourself

---

## ➡️ Next Steps
[02 — System Prompts](../02_System_Prompts/README.md)
