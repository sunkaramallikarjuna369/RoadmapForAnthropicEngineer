# 💬 Messages API Deep Dive

## 🎯 What You Will Learn
- How the messages array works as conversation history
- The difference between user and assistant roles
- How to build multi-turn conversations
- System prompts and when to use them
- Token counting and streaming responses

## ⏱️ Time Required
40 minutes

## 📋 Prerequisites
- [First API Call](../03_First_API_Call/README.md)

---

## 🧠 The Concept (Plain English First)

The Messages API is designed around **conversations**. Every call includes the full history — Claude has no memory between calls, so you must send the entire conversation each time.

**Analogy:** Imagine texting someone who has amnesia. Every text you send must include your entire conversation history from the beginning, because they can't remember previous messages.

The `messages` array is a list of turns:
```python
messages = [
    {"role": "user",      "content": "What is Python?"},
    {"role": "assistant", "content": "Python is a programming language..."},
    {"role": "user",      "content": "What can I build with it?"},  # latest
]
```

---

## 🔍 How It Actually Works

The system prompt is separate from messages — it sets Claude's persistent persona:
```python
client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    system="You are a friendly Python tutor. Explain concepts simply.",  # System prompt
    messages=[
        {"role": "user", "content": "What is a list?"}
    ]
)
```

---

## 💻 Your First Example

```python
import anthropic
client = anthropic.Anthropic()

# Build conversation history
history = []

def chat(user_message: str) -> str:
    history.append({"role": "user", "content": user_message})
    
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=512,
        system="You are a helpful coding assistant. Be concise.",
        messages=history
    )
    
    assistant_reply = response.content[0].text
    history.append({"role": "assistant", "content": assistant_reply})
    return assistant_reply

# Multi-turn conversation
print(chat("What is a Python list?"))
print(chat("How do I add items to it?"))
print(chat("How do I remove the last item?"))
```

---

## 🏗️ Real-World Example: Conversation Manager

```python
class ConversationManager:
    def __init__(self, system_prompt: str, model: str = "claude-3-5-sonnet-20241022"):
        self.system = system_prompt
        self.model = model
        self.history = []
        self.client = anthropic.Anthropic()
    
    def chat(self, message: str, max_tokens: int = 512) -> str:
        self.history.append({"role": "user", "content": message})
        
        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            system=self.system,
            messages=self.history
        )
        
        reply = response.content[0].text
        self.history.append({"role": "assistant", "content": reply})
        return reply
    
    def trim_history(self, max_tokens_estimate: int = 50000):
        # Remove oldest pairs if history gets too long
        while len(self.history) > 2:
            total_chars = sum(len(m["content"]) for m in self.history)
            if total_chars // 4 < max_tokens_estimate:
                break
            self.history = self.history[2:]  # Remove oldest pair
    
    def reset(self):
        self.history = []
```

---

## ⚠️ Common Mistakes Beginners Make

**Mistake 1: Not maintaining history**
```python
# ❌ Wrong — Claude forgets everything each call
for question in questions:
    response = client.messages.create(messages=[{"role": "user", "content": question}])

# ✅ Right — send the full history each time
history = []
for question in questions:
    history.append({"role": "user", "content": question})
    response = client.messages.create(messages=history)
    history.append({"role": "assistant", "content": response.content[0].text})
```

**Mistake 2: Messages must alternate roles**
```python
# ❌ Wrong — two user messages in a row
messages = [
    {"role": "user", "content": "Hello"},
    {"role": "user", "content": "How are you?"},  # API error!
]

# ✅ Must alternate user/assistant
messages = [
    {"role": "user", "content": "Hello"},
    {"role": "assistant", "content": "Hello! How can I help?"},
    {"role": "user", "content": "How are you?"},
]
```

---

## ✅ Key Takeaways
- Claude has no memory — you must send the full conversation history every call
- Messages must alternate: user → assistant → user → assistant
- System prompt sets Claude's persona for the entire conversation
- Trim history when it gets too long to avoid hitting context limits

---

## ➡️ Next Steps
[05 — Models And Pricing](../05_Models_And_Pricing/README.md)
