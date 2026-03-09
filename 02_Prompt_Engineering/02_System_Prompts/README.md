# 🎭 System Prompts

## 🎯 What You Will Learn
- What system prompts are and why they matter
- How to write effective system prompts for different use cases
- The difference between system prompts and user messages
- Real system prompt examples for production applications

## ⏱️ Time Required
30 minutes

## 📋 Prerequisites
- [What Is A Prompt](../01_What_Is_A_Prompt/README.md)

---

## 🧠 The Concept (Plain English First)

A system prompt is Claude's **permanent briefing document** for the entire conversation. While user messages change each turn, the system prompt stays the same — like an employee handbook that Claude refers to for every response.

**Analogy:** A system prompt is like the sign at a restaurant entrance: "Family-friendly, no profanity, vegetarian options available." It sets the rules for the entire visit, not just one order.

---

## 🔍 How It Actually Works

```python
response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=512,
    system="You are a customer support agent for TechCo. Be friendly and concise.",  # ← System prompt
    messages=[
        {"role": "user", "content": "My order hasn't arrived"}  # ← User message
    ]
)
```

The system prompt is NOT part of the messages array — it's a separate parameter.

---

## 💻 Your First Example

```python
import anthropic
client = anthropic.Anthropic()

# Without system prompt — generic response
response1 = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=200,
    messages=[{"role": "user", "content": "What should I eat for dinner?"}]
)

# With system prompt — persona-specific response
response2 = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=200,
    system="You are a nutritionist specializing in Mediterranean diets. Always suggest healthy, balanced meals with specific ingredients and portions.",
    messages=[{"role": "user", "content": "What should I eat for dinner?"}]
)
```

---

## 🏗️ Real-World Example: Customer Support Bot

```python
SUPPORT_SYSTEM_PROMPT = """You are a customer support agent for CloudStore, an online electronics retailer.

RULES:
1. Always greet the customer warmly
2. If the issue is about returns, reference our 30-day return policy
3. For technical issues, ask for the product model number first
4. Never promise things you can't verify (delivery dates, refunds)
5. If you can't help, say: "Let me connect you with a specialist"
6. Keep responses under 3 sentences unless the customer asks for details

TONE: Friendly, professional, empathetic
"""

response = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=300,
    system=SUPPORT_SYSTEM_PROMPT,
    messages=[{"role": "user", "content": "My laptop screen is flickering. Help!"}]
)
```

---

## ⚠️ Common Mistakes Beginners Make

**Mistake 1: Putting system prompt in messages**
```python
# ❌ Wrong — system instructions in user message
messages=[{"role": "user", "content": "You are a Python expert. What is a decorator?"}]

# ✅ Right — use the system parameter
system="You are a Python expert.",
messages=[{"role": "user", "content": "What is a decorator?"}]
```

**Mistake 2: System prompt too long and unfocused**
```
❌ 2000-word system prompt covering everything imaginable
✅ Focused system prompt: persona + 3-5 clear rules + tone
```

---

## ✅ Key Takeaways
- System prompts set Claude's persona for the entire conversation
- Keep them focused: persona + rules + tone
- Use the `system` parameter, not the messages array
- Test different system prompts — small changes can dramatically affect output

---

## ➡️ Next Steps
[03 — Few-Shot Prompting](../03_Few_Shot_Prompting/README.md)
