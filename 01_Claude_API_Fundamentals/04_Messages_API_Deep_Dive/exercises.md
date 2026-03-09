# 🏋️ Exercises — Messages API Deep Dive

## Exercise 1: Build a Chatbot
Create a simple multi-turn chatbot using ConversationManager pattern.

**Solution:**
```python
import anthropic, os

client = anthropic.Anthropic()
history = []

def chat(user_msg, system="You are a helpful assistant."):
    history.append({"role": "user", "content": user_msg})
    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=256,
        system=system,
        messages=history
    )
    reply = response.content[0].text
    history.append({"role": "assistant", "content": reply})
    return reply

# Test it
print(chat("What's a Python list?"))
print(chat("How do I add to it?"))
print(f"History length: {len(history)} messages")
```

---

## Exercise 2: Message Validator
Build a function that validates message array format.

**Solution:**
```python
def validate_messages(messages):
    if not messages:
        return False, "Empty messages"
    if messages[0]["role"] != "user":
        return False, "Must start with user"
    for i in range(1, len(messages)):
        if messages[i]["role"] == messages[i-1]["role"]:
            return False, f"Same role twice at index {i}"
    return True, "Valid"

tests = [
    [{"role": "user", "content": "Hi"}],
    [{"role": "user", "content": "Hi"}, {"role": "user", "content": "Again"}],
]
for t in tests:
    print(validate_messages(t))
```

---

## Exercise 3: History Trimmer
Write a function that trims conversation history to stay under a token limit.

**Solution:**
```python
def trim_history(history, max_chars=50000):
    while len(history) > 2:
        total = sum(len(m["content"]) for m in history)
        if total <= max_chars:
            break
        history = history[2:]  # Remove oldest pair
    return history

history = [{"role": "user" if i%2==0 else "assistant", "content": "X"*1000} for i in range(20)]
print(f"Before: {len(history)} messages")
trimmed = trim_history(history, max_chars=5000)
print(f"After: {len(trimmed)} messages")
```

---

## Exercise 4: System Prompt Tester
Test how different system prompts change Claude's responses.

**Solution:**
```python
import anthropic
client = anthropic.Anthropic()

def test_system_prompt(question, system_prompts):
    results = {}
    for name, system in system_prompts.items():
        response = client.messages.create(
            model="claude-3-haiku-20240307",
            max_tokens=100,
            system=system,
            messages=[{"role": "user", "content": question}]
        )
        results[name] = response.content[0].text[:80]
    return results

prompts = {
    "formal": "You are a formal academic professor. Use technical language.",
    "casual": "You are a casual friend. Use simple everyday language.",
    "brief": "You are extremely concise. Answer in max 10 words.",
}

results = test_system_prompt("What is machine learning?", prompts)
for style, answer in results.items():
    print(f"{style}: {answer}")
```

---

## Exercise 5: Conversation Export
Save and reload a conversation to/from JSON.

**Solution:**
```python
import json

def save_conversation(history, system, filepath):
    data = {"system": system, "messages": history}
    with open(filepath, "w") as f:
        json.dump(data, f, indent=2)
    print(f"Saved {len(history)} messages to {filepath}")

def load_conversation(filepath):
    with open(filepath) as f:
        data = json.load(f)
    return data["system"], data["messages"]

history = [
    {"role": "user", "content": "What is RAG?"},
    {"role": "assistant", "content": "RAG stands for Retrieval Augmented Generation..."}
]
save_conversation(history, "You are a helpful assistant.", "conversation.json")
system, loaded = load_conversation("conversation.json")
print(f"Loaded {len(loaded)} messages with system: {system[:30]}")
```
