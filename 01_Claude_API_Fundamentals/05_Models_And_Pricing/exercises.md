# 🏋️ Exercises — Models And Pricing

## Exercise 1: Cost Calculator
Build a cost calculator that compares all three models for given usage.

**Solution:**
```python
def compare_costs(requests_per_day, avg_in, avg_out):
    pricing = {
        "Haiku":  {"in": 0.25,  "out": 1.25},
        "Sonnet": {"in": 3.00,  "out": 15.00},
        "Opus":   {"in": 15.00, "out": 75.00},
    }
    monthly = requests_per_day * 30
    print(f"Monthly costs ({requests_per_day:,} req/day, {avg_in} in, {avg_out} out):")
    for model, p in pricing.items():
        cost = monthly * (avg_in/1e6*p["in"] + avg_out/1e6*p["out"])
        print(f"  {model}: ${cost:.2f}/month")

compare_costs(1000, 500, 300)
```

---

## Exercise 2: Token Counter
Write a function that estimates token count from text.

**Solution:**
```python
def estimate_tokens(text: str) -> dict:
    chars = len(text)
    words = len(text.split())
    estimated_tokens = chars // 4  # Rough estimate
    return {
        "chars": chars,
        "words": words,
        "estimated_tokens": estimated_tokens,
        "haiku_cost": estimated_tokens / 1e6 * 0.25,
        "sonnet_cost": estimated_tokens / 1e6 * 3.00,
    }

text = "Python is a high-level programming language known for its simplicity and readability."
result = estimate_tokens(text)
for key, val in result.items():
    print(f"{key}: {val}")
```

---

## Exercise 3: Budget Tracker
Build a daily budget tracker that stops calling the API when budget is hit.

**Solution:**
```python
class BudgetTracker:
    def __init__(self, limit=10.0, model="sonnet"):
        self.limit = limit
        self.spent = 0.0
        self.pricing = {"haiku":0.25/1e6, "sonnet":3.00/1e6, "opus":15.00/1e6}
        self.model = model
    
    def record(self, in_tokens, out_tokens):
        p = self.pricing[self.model]
        self.spent += in_tokens * p + out_tokens * (p * 5)
    
    def can_proceed(self):
        return self.spent < self.limit
    
    def status(self):
        return f"Spent ${self.spent:.4f} of ${self.limit} ({self.spent/self.limit*100:.1f}%)"

tracker = BudgetTracker(limit=1.0)
for i in range(20):
    if not tracker.can_proceed():
        print(f"Budget hit at call {i}!")
        break
    tracker.record(500, 300)
print(tracker.status())
```

---

## Exercise 4: Optimization Advisor
Suggest model downgrades to save money.

**Solution:**
```python
def advise_optimization(current_model, monthly_cost, task_description):
    downgrades = {
        "opus": ["sonnet", "haiku"],
        "sonnet": ["haiku"],
        "haiku": [],
    }
    
    cost_ratios = {"haiku": 1, "sonnet": 12, "opus": 60}
    current_ratio = cost_ratios[current_model]
    
    suggestions = []
    for cheaper in downgrades.get(current_model, []):
        ratio = cost_ratios[cheaper]
        savings_pct = (1 - ratio/current_ratio) * 100
        new_cost = monthly_cost * ratio / current_ratio
        suggestions.append({
            "model": cheaper,
            "new_monthly": new_cost,
            "savings_pct": savings_pct,
        })
    return suggestions

advice = advise_optimization("opus", 2100, "email classification")
for s in advice:
    print(f"  Switch to {s['model']}: ${s['new_monthly']:.0f}/mo (save {s['savings_pct']:.0f}%)")
```

---

## Exercise 5: ROI Calculator
Calculate the return on investment for using AI vs manual work.

**Solution:**
```python
def calculate_roi(
    api_monthly_cost: float,
    tasks_per_month: int,
    time_saved_per_task_minutes: float,
    human_hourly_rate: float
) -> dict:
    human_hours_saved = (tasks_per_month * time_saved_per_task_minutes) / 60
    money_saved = human_hours_saved * human_hourly_rate
    net_savings = money_saved - api_monthly_cost
    roi = (net_savings / api_monthly_cost * 100) if api_monthly_cost > 0 else 0
    
    return {
        "api_cost": api_monthly_cost,
        "human_cost_avoided": round(money_saved, 2),
        "net_monthly_savings": round(net_savings, 2),
        "roi_percent": round(roi, 1),
        "break_even_tasks": api_monthly_cost / (time_saved_per_task_minutes/60 * human_hourly_rate),
    }

result = calculate_roi(
    api_monthly_cost=150,
    tasks_per_month=5000,
    time_saved_per_task_minutes=3,
    human_hourly_rate=25
)
print(f"API cost: ${result['api_cost']}/mo")
print(f"Human cost avoided: ${result['human_cost_avoided']}/mo")
print(f"Net savings: ${result['net_monthly_savings']}/mo")
print(f"ROI: {result['roi_percent']}%")
```
