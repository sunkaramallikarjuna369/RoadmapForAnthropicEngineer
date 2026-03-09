# 🤖 What Is Claude?

## 🎯 What You Will Learn
- The Claude model family and what makes each model unique
- When to use Haiku vs Sonnet vs Opus
- How Claude differs from other AI models
- Anthropic's mission and how it shapes Claude's design

## ⏱️ Time Required
30 minutes

## 📋 Prerequisites
- [Command Line Basics](../../00_Prerequisites/05_Command_Line_Basics/README.md)

---

## 🧠 The Concept (Plain English First)

Claude is an AI assistant created by Anthropic. Unlike a search engine that finds existing information, Claude generates responses by predicting the most helpful text based on your input.

**Analogy:** Think of Claude like choosing a transportation option. **Haiku** is like a bicycle — fast, cheap, great for short distances. **Sonnet** is like a taxi — balanced speed and cost, handles most jobs. **Opus** is like a private jet — most capable, best for complex missions, but costs more.

The Claude family currently includes:
- **Claude 3 Haiku** — Fastest and cheapest. Use for simple tasks, real-time apps, high-volume processing.
- **Claude 3.5 Sonnet** — Best overall balance. Use for most production applications.
- **Claude 3 Opus** — Most intelligent. Use for complex analysis, research, nuanced reasoning.

---

## 🔍 How It Actually Works (Under the Hood)

Claude is a Large Language Model (LLM) trained by Anthropic using:
1. **Pre-training** — Claude learned from a massive corpus of text to predict the next word
2. **RLHF** — Reinforcement Learning from Human Feedback refined responses to be helpful
3. **Constitutional AI** — Anthropic's unique approach where Claude learned from a set of principles

When you send a message, Claude:
1. Tokenizes your input into pieces (tokens ≈ 0.75 words)
2. Processes through many layers of neural network transformations
3. Generates tokens one at a time to form a response

---

## 💻 Your First Example

```python
import anthropic

# Initialize the client
client = anthropic.Anthropic(api_key="your-api-key-here")

# Create a message using Claude 3.5 Sonnet
message = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=256,
    messages=[
        {"role": "user", "content": "What are you and what can you help me with?"}
    ]
)

# The response is in message.content[0].text
print(message.content[0].text)
```

---

## 🏗️ Real-World Example: Choosing the Right Model

```python
import anthropic

client = anthropic.Anthropic(api_key="your-api-key")

def classify_sentiment(text):
    """Use Haiku for simple, fast classification — cheapest option."""
    response = client.messages.create(
        model="claude-3-haiku-20240307",
        max_tokens=10,
        messages=[{"role": "user", "content": f"Classify as positive/negative/neutral: {text}"}]
    )
    return response.content[0].text.strip().lower()

def analyze_contract(contract_text):
    """Use Opus for complex legal analysis — needs highest intelligence."""
    response = client.messages.create(
        model="claude-3-opus-20240229",
        max_tokens=2048,
        messages=[{"role": "user", "content": f"Analyze this contract for risks:\n\n{contract_text}"}]
    )
    return response.content[0].text

def write_product_description(product_info):
    """Use Sonnet for balanced writing tasks — best value."""
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=512,
        messages=[{"role": "user", "content": f"Write a compelling product description for: {product_info}"}]
    )
    return response.content[0].text

print("Model selection guide:")
print("Haiku → fast/cheap tasks (classification, extraction, Q&A)")
print("Sonnet → general production tasks (writing, coding, analysis)")
print("Opus → complex reasoning (research, legal, medical, strategy)")
```

---

## ⚠️ Common Mistakes Beginners Make

**Mistake 1: Using Opus for everything**
```python
# ❌ Wrong — expensive and unnecessary for simple tasks
response = client.messages.create(model="claude-3-opus-20240229", ...)

# ✅ Right — use the smallest model that gets the job done
response = client.messages.create(model="claude-3-haiku-20240307", ...)
```

**Mistake 2: Wrong model names**
```python
# ❌ Wrong model names (will throw an error)
model="claude-sonnet"
model="claude-3.5-sonnet"

# ✅ Correct model names (exact strings required)
model="claude-3-5-sonnet-20241022"
model="claude-3-haiku-20240307"
model="claude-3-opus-20240229"
```

---

## 🧪 Try It Yourself
1. Visit [console.anthropic.com](https://console.anthropic.com) and create a free account
2. Navigate to API Keys and generate your first key
3. Install the Python SDK: `pip install anthropic`
4. Try sending a message using each of the 3 model tiers

---

## ✅ Key Takeaways
- Claude comes in 3 tiers: Haiku (fast/cheap), Sonnet (balanced), Opus (most capable)
- Choose the smallest model that can handle your task — save money and get faster responses
- Model names are exact strings — typos cause errors
- Anthropic's Constitutional AI makes Claude safer and more aligned than other models

---

## ➡️ Next Steps
[02 — API Keys And Setup](../02_API_Keys_And_Setup/README.md)
