# 🏋️ Exercises — What Is Claude?

## Exercise 1: Model Selection Quiz
For each task, choose the best Claude model (haiku/sonnet/opus) and explain why.

**Tasks:**
1. Detect if a tweet is spam or legitimate
2. Write a 2,000-word technical blog post about machine learning
3. Analyze legal liability in a 100-page contract
4. Answer "What are your store hours?" from a customer
5. Generate a personalized learning plan for a student

**Solution:**
```python
recommendations = {
    "spam_detection": {
        "model": "haiku",
        "reason": "Binary classification, needs to be fast and cheap at high volume"
    },
    "blog_post": {
        "model": "sonnet",
        "reason": "Writing task needing creativity and quality but not Opus-level reasoning"
    },
    "legal_analysis": {
        "model": "opus",
        "reason": "Complex legal reasoning over long documents with high stakes"
    },
    "store_hours_faq": {
        "model": "haiku",
        "reason": "Simple Q&A, fast response needed, very cheap"
    },
    "learning_plan": {
        "model": "sonnet",
        "reason": "Personalization requires good reasoning, Sonnet balances quality and cost"
    },
}

for task, info in recommendations.items():
    print(f"Task: {task}")
    print(f"  Model: {info['model'].capitalize()}")
    print(f"  Reason: {info['reason']}\n")
```

---

## Exercise 2: Cost Calculator
Build a function that estimates monthly API costs given usage parameters.

**Task:**
```python
def estimate_monthly_cost(requests_per_day, avg_tokens_in, avg_tokens_out, model):
    # Pricing per million tokens:
    # haiku:  input=$0.25,  output=$1.25
    # sonnet: input=$3.00,  output=$15.00
    # opus:   input=$15.00, output=$75.00
    # Return: {"monthly_requests": X, "monthly_cost": Y, "daily_cost": Z}
    pass
```

**Solution:**
```python
def estimate_monthly_cost(requests_per_day, avg_tokens_in, avg_tokens_out, model):
    pricing = {
        "haiku":  {"input": 0.25,  "output": 1.25},
        "sonnet": {"input": 3.00,  "output": 15.00},
        "opus":   {"input": 15.00, "output": 75.00},
    }
    if model not in pricing:
        raise ValueError(f"Unknown model: {model}")
    
    monthly_requests = requests_per_day * 30
    total_in = monthly_requests * avg_tokens_in
    total_out = monthly_requests * avg_tokens_out
    
    cost = (total_in / 1_000_000 * pricing[model]["input"] +
            total_out / 1_000_000 * pricing[model]["output"])
    
    return {
        "monthly_requests": monthly_requests,
        "monthly_cost": round(cost, 2),
        "daily_cost": round(cost / 30, 2),
    }

# Test
result = estimate_monthly_cost(1000, 500, 300, "sonnet")
print(f"Monthly: ${result['monthly_cost']}, Daily: ${result['daily_cost']}")
```

---

## Exercise 3: Build a Model Recommender
Create a function that takes a task description and returns a model recommendation.

**Solution:**
```python
def recommend_model(task: str) -> dict:
    task_lower = task.lower()
    
    opus_signals = ["legal", "medical", "contract", "research", "audit",
                    "compliance", "complex", "nuanced", "strategy"]
    haiku_signals = ["classify", "simple", "quick", "filter", "yes/no",
                     "sentiment", "extract", "label", "tag", "real-time"]
    
    if any(s in task_lower for s in opus_signals):
        return {"model": "claude-3-opus-20240229", "tier": "opus",
                "reason": "Complex reasoning detected"}
    elif any(s in task_lower for s in haiku_signals):
        return {"model": "claude-3-haiku-20240307", "tier": "haiku",
                "reason": "Simple/fast task — cost efficient"}
    else:
        return {"model": "claude-3-5-sonnet-20241022", "tier": "sonnet",
                "reason": "General production task — best balance"}

# Test
tasks = [
    "Classify product reviews as positive or negative",
    "Write a comprehensive market analysis report",
    "Review medical records for compliance issues",
]
for task in tasks:
    rec = recommend_model(task)
    print(f"Task: {task[:45]}")
    print(f"  → {rec['tier'].capitalize()}: {rec['reason']}\n")
```

---

## Exercise 4: Savings Calculator
Build a tool that calculates savings from optimizing model selection.

**Solution:**
```python
def calculate_savings(use_cases: list) -> dict:
    """
    Compare cost of optimal model selection vs using Opus for everything.
    Each use_case: {"name": str, "volume": int, "optimal_model": str}
    """
    pricing = {
        "haiku":  {"input": 0.25,  "output": 1.25},
        "sonnet": {"input": 3.00,  "output": 15.00},
        "opus":   {"input": 15.00, "output": 75.00},
    }
    
    def cost(model, requests, input_t=500, output_t=300):
        monthly = requests * 30
        return ((monthly * input_t / 1_000_000 * pricing[model]["input"]) +
                (monthly * output_t / 1_000_000 * pricing[model]["output"]))
    
    optimal_total = sum(cost(uc["optimal_model"], uc["volume"]) for uc in use_cases)
    opus_total = sum(cost("opus", uc["volume"]) for uc in use_cases)
    savings = opus_total - optimal_total
    
    return {
        "optimal_monthly": round(optimal_total, 2),
        "opus_monthly": round(opus_total, 2),
        "savings": round(savings, 2),
        "savings_percent": round(savings / opus_total * 100, 1),
    }

use_cases = [
    {"name": "Email classifier", "volume": 5000, "optimal_model": "haiku"},
    {"name": "Blog writer", "volume": 100, "optimal_model": "sonnet"},
    {"name": "Legal analyzer", "volume": 10, "optimal_model": "opus"},
]
result = calculate_savings(use_cases)
print(f"Optimal: ${result['optimal_monthly']}/mo")
print(f"Opus-only: ${result['opus_monthly']}/mo")
print(f"Savings: ${result['savings']}/mo ({result['savings_percent']}%)")
```

---

## Exercise 5: Context Window Awareness
Write a function that warns when input might exceed Claude's context window.

**Solution:**
```python
def check_context_fit(text: str, model: str = "sonnet") -> dict:
    """Check if text fits within the model's context window."""
    context_windows = {
        "haiku": 200_000,
        "sonnet": 200_000,
        "opus": 200_000,
    }
    # Rough token estimate: 1 token per 4 characters
    estimated_tokens = len(text) // 4
    limit = context_windows.get(model, 200_000)
    fits = estimated_tokens < limit * 0.9  # 10% safety buffer
    
    return {
        "estimated_tokens": estimated_tokens,
        "context_limit": limit,
        "fits": fits,
        "usage_percent": round(estimated_tokens / limit * 100, 1),
        "recommendation": "OK" if fits else "Split into chunks",
    }

sample_text = "A" * 50000  # Simulate a 50,000 char document
result = check_context_fit(sample_text, "haiku")
print(f"Estimated tokens: {result['estimated_tokens']:,}")
print(f"Context limit: {result['context_limit']:,}")
print(f"Usage: {result['usage_percent']}%")
print(f"Fits: {result['fits']}")
```
