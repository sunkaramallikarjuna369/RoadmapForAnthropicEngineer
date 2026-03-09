# 🚀 First API Call

## 🎯 What You Will Learn
- How to make your first working API call to Claude
- What every parameter in the request means
- How to read and parse the response object
- Common errors and how to fix them

## ⏱️ Time Required
30 minutes

## 📋 Prerequisites
- [API Keys And Setup](../02_API_Keys_And_Setup/README.md)

---

## 🧠 The Concept (Plain English First)

Making an API call is like ordering at a restaurant: you tell the waiter (the API) what you want (your message), who should make it (the model), and any special instructions (parameters). The kitchen (Claude) prepares your order and sends it back.

Every Claude API call needs:
1. **model** — which Claude to use
2. **max_tokens** — maximum length of response
3. **messages** — the conversation (list of role/content pairs)

---

## 🔍 How It Actually Works

```
Your Code → anthropic.Anthropic() → HTTPS Request → Anthropic API → Claude Model → Response JSON → Your Code
```

The response object contains:
- `message.content[0].text` — the actual text response
- `message.usage.input_tokens` — tokens you sent
- `message.usage.output_tokens` — tokens in response
- `message.stop_reason` — why Claude stopped ("end_turn", "max_tokens", etc.)

---

## 💻 Your First Example

```python
import anthropic
import os

# Initialize client (reads ANTHROPIC_API_KEY from env)
client = anthropic.Anthropic()

# Make the API call
message = client.messages.create(
    model="claude-3-5-sonnet-20241022",   # Which model to use
    max_tokens=1024,                        # Max response length
    messages=[                              # The conversation
        {
            "role": "user",                 # Who is speaking
            "content": "Explain APIs in one sentence like I'm 10 years old."
        }
    ]
)

# Access the response text
print(message.content[0].text)

# See usage stats
print(f"Input tokens: {message.usage.input_tokens}")
print(f"Output tokens: {message.usage.output_tokens}")
print(f"Stop reason: {message.stop_reason}")
```

---

## 🏗️ Real-World Example: Robust API Call with Error Handling

```python
import anthropic
import os
import time

client = anthropic.Anthropic()

def call_claude(prompt, model="claude-3-5-sonnet-20241022", max_tokens=1024, retries=3):
    """Make a Claude API call with retry logic."""
    for attempt in range(retries):
        try:
            response = client.messages.create(
                model=model,
                max_tokens=max_tokens,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text
        except anthropic.RateLimitError:
            wait = 2 ** attempt
            print(f"Rate limited. Waiting {wait}s...")
            time.sleep(wait)
        except anthropic.APIError as e:
            print(f"API error: {e}")
            raise
    raise RuntimeError("Failed after all retries")

result = call_claude("What is the capital of France?")
print(result)
```

---

## ⚠️ Common Mistakes Beginners Make

**Mistake 1: Forgetting max_tokens**
```python
# ❌ Will raise an error — max_tokens is required
client.messages.create(model="...", messages=[...])

# ✅ Always include max_tokens
client.messages.create(model="...", max_tokens=1024, messages=[...])
```

**Mistake 2: Wrong response access**
```python
# ❌ Wrong — message.content is a list
print(message.content.text)

# ✅ Access first item in list
print(message.content[0].text)
```

---

## ✅ Key Takeaways
- Every call needs: model, max_tokens, messages
- Response text is at `message.content[0].text`
- Always handle exceptions (RateLimitError, APIError)
- Use `message.usage` to track token consumption

---

## ➡️ Next Steps
[04 — Messages API Deep Dive](../04_Messages_API_Deep_Dive/README.md)
