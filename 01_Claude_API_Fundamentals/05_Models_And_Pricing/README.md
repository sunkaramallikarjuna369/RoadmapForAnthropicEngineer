# 💰 Models And Pricing

## 🎯 What You Will Learn
- Complete Claude model comparison table with pricing
- How to calculate API costs for your application
- Strategies to reduce costs without sacrificing quality
- How to choose the right model for each use case

## ⏱️ Time Required
25 minutes

## 📋 Prerequisites
- [Messages API Deep Dive](../04_Messages_API_Deep_Dive/README.md)

---

## 🧠 The Concept (Plain English First)

API pricing works like a taxi meter — you pay for distance traveled (tokens processed). But there are two meters: one for the tokens you send (input) and one for Claude's reply (output). Output tokens cost more.

**Analogy:** Sending a fax used to cost more to receive than to send. Similarly, Claude's output costs more because generating each word requires more computation than reading your input.

**Key pricing insight:** Output tokens typically cost 3-5x more than input tokens. This means long responses are expensive — use `max_tokens` wisely.

---

## 🔍 Current Model Pricing (Per Million Tokens)

| Model | Input $/M | Output $/M | Context Window |
|-------|-----------|------------|----------------|
| Claude 3 Haiku | $0.25 | $1.25 | 200K |
| Claude 3.5 Sonnet | $3.00 | $15.00 | 200K |
| Claude 3 Opus | $15.00 | $75.00 | 200K |

---

## 💻 Your First Example

```python
def calculate_cost(input_tokens: int, output_tokens: int, model: str) -> float:
    pricing = {
        "haiku":  {"input": 0.25,  "output": 1.25},
        "sonnet": {"input": 3.00,  "output": 15.00},
        "opus":   {"input": 15.00, "output": 75.00},
    }
    p = pricing[model]
    return (input_tokens / 1_000_000 * p["input"] +
            output_tokens / 1_000_000 * p["output"])

# Example: 500 input, 300 output with Sonnet
cost = calculate_cost(500, 300, "sonnet")
print(f"Cost per call: ${cost:.6f}")  # $0.006000
print(f"Daily cost (1000 calls): ${cost * 1000:.2f}")  # $6.00
print(f"Monthly cost (30K calls): ${cost * 30000:.2f}")  # $180.00
```

---

## 🏗️ Real-World Example: Cost Optimization

```python
# Scenario: Optimize a chatbot from Opus to Sonnet
# Monthly stats: 50,000 requests, avg 800 input + 400 output tokens

def compare_models(requests, avg_in, avg_out):
    models = ["haiku", "sonnet", "opus"]
    for model in models:
        monthly_cost = calculate_cost(avg_in, avg_out, model) * requests
        print(f"  {model.capitalize():<8} ${monthly_cost:>8.2f}/month")

print("Cost comparison (50K req/mo, 800 in + 400 out tokens):")
compare_models(50_000, 800, 400)
# Haiku:   $18.75/month
# Sonnet:  $420.00/month
# Opus:    $2,100.00/month
```

---

## ⚠️ Common Mistakes Beginners Make

**Mistake 1: Ignoring output token costs**
```python
# ❌ Assuming input is the main cost — WRONG
# Output tokens cost 5x more for Sonnet ($15 vs $3)

# ✅ Set max_tokens to control output costs
client.messages.create(max_tokens=256, ...)  # Cap expensive output tokens
```

**Mistake 2: Not tracking cumulative costs**
```python
# ❌ No cost tracking until the bill arrives
for prompt in prompts:
    client.messages.create(...)

# ✅ Track costs in real-time
total_cost = 0.0
for prompt in prompts:
    resp = client.messages.create(...)
    total_cost += calculate_cost(resp.usage.input_tokens, resp.usage.output_tokens, "sonnet")
    if total_cost > 10.0:  # $10 daily budget
        break
```

---

## ✅ Key Takeaways
- Output tokens cost 3-5x more than input tokens — keep responses concise
- Use `max_tokens` to cap output and control costs
- Claude 3 Haiku is 60x cheaper than Opus for simple tasks
- Track costs per request in production to avoid bill surprises
- Prompt caching (beta) can reduce input costs by 90% for repeated prompts

---

## ➡️ Next Steps
[02 — Prompt Engineering](../../02_Prompt_Engineering/01_What_Is_A_Prompt/README.md)
