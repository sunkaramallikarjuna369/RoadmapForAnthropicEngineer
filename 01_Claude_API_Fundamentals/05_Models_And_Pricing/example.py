#!/usr/bin/env python3
"""
Models And Pricing — Cost calculation and optimization strategies.
"""
import os
from typing import Optional


# ─── Section 1: Pricing Data ─────────────────────────────────────────────────

MODELS = {
    "claude-3-haiku-20240307": {
        "name": "haiku",
        "input_per_million": 0.25,
        "output_per_million": 1.25,
        "context_window": 200_000,
        "best_for": "Fast, cheap tasks (classification, simple Q&A)",
    },
    "claude-3-5-sonnet-20241022": {
        "name": "sonnet",
        "input_per_million": 3.00,
        "output_per_million": 15.00,
        "context_window": 200_000,
        "best_for": "General production tasks (writing, coding, analysis)",
    },
    "claude-3-opus-20240229": {
        "name": "opus",
        "input_per_million": 15.00,
        "output_per_million": 75.00,
        "context_window": 200_000,
        "best_for": "Complex reasoning (legal, medical, research)",
    },
}


# ─── Section 2: Cost Calculator ──────────────────────────────────────────────

def calculate_cost(input_tokens: int, output_tokens: int,
                   model_id: str = "claude-3-5-sonnet-20241022") -> float:
    """
    Calculate cost for a single API call.
    
    Args:
        input_tokens: Number of input tokens
        output_tokens: Number of output tokens
        model_id: Full model ID string
        
    Returns:
        Cost in USD
    """
    if model_id not in MODELS:
        raise ValueError(f"Unknown model: {model_id}")
    
    pricing = MODELS[model_id]
    input_cost = input_tokens / 1_000_000 * pricing["input_per_million"]
    output_cost = output_tokens / 1_000_000 * pricing["output_per_million"]
    return input_cost + output_cost


def estimate_monthly_cost(
    requests_per_day: int,
    avg_input_tokens: int,
    avg_output_tokens: int,
    model_id: str = "claude-3-5-sonnet-20241022"
) -> dict:
    """Calculate projected monthly costs."""
    daily_requests = requests_per_day
    monthly_requests = requests_per_day * 30
    
    per_call = calculate_cost(avg_input_tokens, avg_output_tokens, model_id)
    daily_cost = per_call * daily_requests
    monthly_cost = per_call * monthly_requests
    
    return {
        "model": MODELS[model_id]["name"],
        "per_call_cost": round(per_call, 6),
        "daily_cost": round(daily_cost, 2),
        "monthly_cost": round(monthly_cost, 2),
        "annual_cost": round(monthly_cost * 12, 2),
    }


# ─── Section 3: Model Comparison ─────────────────────────────────────────────

def compare_all_models(requests: int, avg_in: int, avg_out: int) -> list:
    """Compare costs across all models for a given usage pattern."""
    results = []
    for model_id, info in MODELS.items():
        cost = estimate_monthly_cost(requests, avg_in, avg_out, model_id)
        results.append({
            "model": info["name"],
            "monthly_cost": cost["monthly_cost"],
            "per_call": cost["per_call_cost"],
            "best_for": info["best_for"],
        })
    return sorted(results, key=lambda x: x["monthly_cost"])


def print_comparison_table(requests: int, avg_in: int, avg_out: int):
    """Print formatted model comparison."""
    print(f"\n📊 Cost Comparison ({requests:,} req/day, {avg_in} in tokens, {avg_out} out tokens)")
    print("=" * 75)
    print(f"  {'Model':<10} {'Per Call':<12} {'Monthly':<12} {'Annual':<12} Best For")
    print("-" * 75)
    
    results = compare_all_models(requests, avg_in, avg_out)
    for r in results:
        annual = r["monthly_cost"] * 12
        print(f"  {r['model'].capitalize():<10} ${r['per_call']:<11.6f} ${r['monthly_cost']:<11.2f} ${annual:<11.2f} {r['best_for'][:30]}")


# ─── Section 4: Optimization Strategies ──────────────────────────────────────

def calculate_savings_from_downgrade(
    current_model: str,
    new_model: str,
    requests_per_day: int,
    avg_in: int,
    avg_out: int
) -> dict:
    """Calculate savings from switching to a cheaper model."""
    current = estimate_monthly_cost(requests_per_day, avg_in, avg_out, current_model)
    new = estimate_monthly_cost(requests_per_day, avg_in, avg_out, new_model)
    
    savings = current["monthly_cost"] - new["monthly_cost"]
    savings_pct = savings / current["monthly_cost"] * 100 if current["monthly_cost"] > 0 else 0
    
    return {
        "current_model": MODELS[current_model]["name"],
        "new_model": MODELS[new_model]["name"],
        "current_monthly": current["monthly_cost"],
        "new_monthly": new["monthly_cost"],
        "monthly_savings": round(savings, 2),
        "annual_savings": round(savings * 12, 2),
        "savings_percent": round(savings_pct, 1),
    }


def max_tokens_sensitivity(base_input: int, base_output: int,
                           model_id: str = "claude-3-5-sonnet-20241022"):
    """Show how max_tokens setting affects cost."""
    print(f"\n💡 Output Token Cost Sensitivity ({MODELS[model_id]['name']})")
    print("  max_tokens setting → cost per 1000 calls:")
    
    for max_tokens in [128, 256, 512, 1024, 2048, 4096]:
        # Assume average output = 60% of max_tokens
        estimated_output = min(int(max_tokens * 0.6), base_output)
        cost_per_1000 = calculate_cost(base_input, estimated_output, model_id) * 1000
        bar = "█" * int(cost_per_1000 / 0.5)
        print(f"  max_tokens={max_tokens:<5} → ${cost_per_1000:>6.2f}  {bar}")


# ─── Section 5: Cost Budget Manager ──────────────────────────────────────────

class BudgetManager:
    """Track API spending and enforce daily/monthly budgets."""
    
    def __init__(self, daily_budget: float = 10.0, model_id: str = "claude-3-5-sonnet-20241022"):
        self.daily_budget = daily_budget
        self.model_id = model_id
        self.daily_spent = 0.0
        self.total_spent = 0.0
        self.call_count = 0
        self.blocked_count = 0
    
    def can_afford(self, estimated_input: int = 500, estimated_output: int = 300) -> bool:
        """Check if a call would stay within budget."""
        estimated_cost = calculate_cost(estimated_input, estimated_output, self.model_id)
        return (self.daily_spent + estimated_cost) <= self.daily_budget
    
    def record_call(self, input_tokens: int, output_tokens: int):
        """Record an API call's cost."""
        cost = calculate_cost(input_tokens, output_tokens, self.model_id)
        self.daily_spent += cost
        self.total_spent += cost
        self.call_count += 1
    
    def get_status(self) -> dict:
        return {
            "daily_budget": self.daily_budget,
            "daily_spent": round(self.daily_spent, 4),
            "daily_remaining": round(self.daily_budget - self.daily_spent, 4),
            "budget_used_pct": round(self.daily_spent / self.daily_budget * 100, 1),
            "total_calls": self.call_count,
            "blocked_calls": self.blocked_count,
        }
    
    def reset_daily(self):
        """Reset daily spending counter (call at midnight)."""
        self.daily_spent = 0.0


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("💰 MODELS AND PRICING GUIDE")
    print("=" * 75)
    
    # Cost for typical calls
    print("\n📋 Cost Per Call Examples:")
    examples = [
        (10, 5,    "haiku",  "Simple yes/no question"),
        (500, 300, "haiku",  "Document classification (haiku)"),
        (500, 300, "sonnet", "Document summarization (sonnet)"),
        (2000, 1500, "opus", "Contract analysis (opus)"),
    ]
    
    model_ids = {
        "haiku": "claude-3-haiku-20240307",
        "sonnet": "claude-3-5-sonnet-20241022",
        "opus": "claude-3-opus-20240229",
    }
    
    print(f"  {'In':<6} {'Out':<6} {'Model':<8} {'Cost':<12} Task")
    print("  " + "-" * 55)
    for in_tok, out_tok, model_name, task in examples:
        model_id = model_ids[model_name]
        cost = calculate_cost(in_tok, out_tok, model_id)
        print(f"  {in_tok:<6} {out_tok:<6} {model_name.capitalize():<8} ${cost:<11.6f} {task}")
    
    # Model comparison
    print_comparison_table(requests=1000, avg_in=500, avg_out=300)
    
    # Savings from optimization
    print("\n📉 Savings From Model Optimization:")
    savings = calculate_savings_from_downgrade(
        current_model="claude-3-opus-20240229",
        new_model="claude-3-5-sonnet-20241022",
        requests_per_day=1000,
        avg_in=500,
        avg_out=300
    )
    print(f"  Switching {savings['current_model']} → {savings['new_model']}:")
    print(f"  Monthly savings: ${savings['monthly_savings']:,}")
    print(f"  Annual savings: ${savings['annual_savings']:,}")
    print(f"  Cost reduction: {savings['savings_percent']}%")
    
    # Max tokens sensitivity
    max_tokens_sensitivity(500, 500)
    
    # Budget manager demo
    print("\n💼 Budget Manager Demo:")
    budget = BudgetManager(daily_budget=5.0)
    
    # Simulate some calls
    for i in range(5):
        if budget.can_afford(500, 300):
            budget.record_call(500, 300)
        else:
            budget.blocked_count += 1
    
    status = budget.get_status()
    for key, val in status.items():
        print(f"  {key}: {val}")
    
    print("\n✅ Pricing guide complete!")


if __name__ == "__main__":
    main()
