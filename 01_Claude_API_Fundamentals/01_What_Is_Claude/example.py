#!/usr/bin/env python3
"""
What Is Claude — Model Comparison and Selection Guide
Demonstrates the three Claude model tiers with real use cases.
"""

import os
import json
import time

# ─── Section 1: Model Overview ───────────────────────────────────────────────

CLAUDE_MODELS = {
    "haiku": {
        "id": "claude-3-haiku-20240307",
        "description": "Fastest and most cost-efficient",
        "input_cost_per_million": 0.25,
        "output_cost_per_million": 1.25,
        "best_for": ["classification", "extraction", "simple Q&A", "real-time apps"],
        "context_window": 200000,
    },
    "sonnet": {
        "id": "claude-3-5-sonnet-20241022",
        "description": "Best balance of intelligence and speed",
        "input_cost_per_million": 3.00,
        "output_cost_per_million": 15.00,
        "best_for": ["writing", "coding", "analysis", "customer support"],
        "context_window": 200000,
    },
    "opus": {
        "id": "claude-3-opus-20240229",
        "description": "Most intelligent model",
        "input_cost_per_million": 15.00,
        "output_cost_per_million": 75.00,
        "best_for": ["complex reasoning", "research", "legal analysis", "strategy"],
        "context_window": 200000,
    },
}


def print_model_comparison():
    """Print a formatted comparison table of all Claude models."""
    print("\n" + "=" * 70)
    print("CLAUDE MODEL COMPARISON TABLE")
    print("=" * 70)
    print(f"{'Model':<10} {'Input $/M':<12} {'Output $/M':<13} {'Best For'}")
    print("-" * 70)
    
    for name, info in CLAUDE_MODELS.items():
        best_for = info["best_for"][0]
        print(f"{name.capitalize():<10} ${info['input_cost_per_million']:<11.2f} ${info['output_cost_per_million']:<12.2f} {best_for}")
    
    print("=" * 70)


# ─── Section 2: Model Selection Logic ────────────────────────────────────────

def recommend_model(task_description: str) -> str:
    """
    Recommend the appropriate Claude model based on task description.
    
    Args:
        task_description: Plain English description of the task
        
    Returns:
        Model name recommendation with reasoning
    """
    task_lower = task_description.lower()
    
    # Tasks that need maximum intelligence
    opus_keywords = ["legal", "medical", "contract", "research", "complex", 
                     "strategy", "audit", "compliance", "nuanced"]
    
    # Tasks that just need speed and cost efficiency
    haiku_keywords = ["classify", "label", "simple", "quick", "real-time",
                      "sentiment", "extract", "yes/no", "filter"]
    
    if any(keyword in task_lower for keyword in opus_keywords):
        return "Opus — complex reasoning required"
    elif any(keyword in task_lower for keyword in haiku_keywords):
        return "Haiku — simple/fast task, save money"
    else:
        return "Sonnet — general production tasks"


def calculate_monthly_cost(
    requests_per_day: int,
    avg_input_tokens: int,
    avg_output_tokens: int,
    model: str = "sonnet"
) -> dict:
    """
    Calculate the estimated monthly cost for API usage.
    
    Args:
        requests_per_day: Number of API calls per day
        avg_input_tokens: Average input tokens per request
        avg_output_tokens: Average output tokens per request
        model: Model name (haiku, sonnet, or opus)
        
    Returns:
        Dictionary with cost breakdown
    """
    if model not in CLAUDE_MODELS:
        raise ValueError(f"Unknown model: {model}. Choose from: {list(CLAUDE_MODELS.keys())}")
    
    pricing = CLAUDE_MODELS[model]
    requests_per_month = requests_per_day * 30
    
    total_input_tokens = requests_per_month * avg_input_tokens
    total_output_tokens = requests_per_month * avg_output_tokens
    
    input_cost = (total_input_tokens / 1_000_000) * pricing["input_cost_per_million"]
    output_cost = (total_output_tokens / 1_000_000) * pricing["output_cost_per_million"]
    
    return {
        "model": model,
        "requests_per_month": requests_per_month,
        "total_input_tokens": total_input_tokens,
        "total_output_tokens": total_output_tokens,
        "input_cost": round(input_cost, 2),
        "output_cost": round(output_cost, 2),
        "total_monthly_cost": round(input_cost + output_cost, 2),
    }


# ─── Section 3: Use Case Examples ────────────────────────────────────────────

USE_CASES = [
    {
        "task": "Classify customer emails as urgent/normal/spam",
        "model": "haiku",
        "reason": "Simple classification, needs to be fast and cheap",
        "daily_volume": 5000,
    },
    {
        "task": "Generate product descriptions for e-commerce",
        "model": "sonnet",
        "reason": "Writing task that needs creativity and quality",
        "daily_volume": 200,
    },
    {
        "task": "Analyze 50-page legal contracts for liability clauses",
        "model": "opus",
        "reason": "Complex reasoning over long documents with legal implications",
        "daily_volume": 10,
    },
    {
        "task": "Power a real-time customer chat widget",
        "model": "haiku",
        "reason": "Latency-sensitive, high volume, simple Q&A",
        "daily_volume": 10000,
    },
    {
        "task": "Code review and bug detection in Python files",
        "model": "sonnet",
        "reason": "Technical analysis needing good reasoning but not Opus-level",
        "daily_volume": 500,
    },
]


def analyze_use_cases():
    """Print analysis and cost breakdown for common use cases."""
    print("\n" + "=" * 70)
    print("USE CASE ANALYSIS WITH COST ESTIMATES")
    print("=" * 70)
    
    for use_case in USE_CASES:
        print(f"\n📌 Task: {use_case['task']}")
        print(f"   Model: {use_case['model'].capitalize()}")
        print(f"   Why: {use_case['reason']}")
        
        # Estimate cost (assume 500 input, 300 output tokens average)
        cost = calculate_monthly_cost(
            requests_per_day=use_case["daily_volume"],
            avg_input_tokens=500,
            avg_output_tokens=300,
            model=use_case["model"]
        )
        print(f"   Monthly cost: ${cost['total_monthly_cost']:,.2f} "
              f"({use_case['daily_volume']:,} req/day)")


# ─── Section 4: Cost Optimization Demo ───────────────────────────────────────

def cost_optimization_demo():
    """
    Show the cost difference between using Opus for everything
    vs using the right model for each task.
    """
    print("\n" + "=" * 70)
    print("COST OPTIMIZATION: RIGHT MODEL vs OPUS FOR EVERYTHING")
    print("=" * 70)
    
    tasks = [
        {"name": "Email classification", "volume": 5000, "optimal": "haiku"},
        {"name": "Blog post writing", "volume": 100, "optimal": "sonnet"},
        {"name": "Contract analysis", "volume": 10, "optimal": "opus"},
        {"name": "Chat responses", "volume": 10000, "optimal": "haiku"},
        {"name": "Code review", "volume": 200, "optimal": "sonnet"},
    ]
    
    optimal_total = 0
    opus_total = 0
    
    for task in tasks:
        optimal_cost = calculate_monthly_cost(
            requests_per_day=task["volume"],
            avg_input_tokens=500,
            avg_output_tokens=200,
            model=task["optimal"]
        )["total_monthly_cost"]
        
        opus_cost = calculate_monthly_cost(
            requests_per_day=task["volume"],
            avg_input_tokens=500,
            avg_output_tokens=200,
            model="opus"
        )["total_monthly_cost"]
        
        optimal_total += optimal_cost
        opus_total += opus_cost
        
        print(f"  {task['name']:<25} Optimal: ${optimal_cost:>8.2f}/mo  "
              f"Opus: ${opus_cost:>8.2f}/mo")
    
    savings = opus_total - optimal_total
    savings_pct = (savings / opus_total) * 100
    
    print(f"\n{'TOTAL':<25} Optimal: ${optimal_total:>8.2f}/mo  "
          f"Opus: ${opus_total:>8.2f}/mo")
    print(f"\n💰 Savings by choosing right model: ${savings:,.2f}/mo ({savings_pct:.0f}% less)")


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("🤖 WHAT IS CLAUDE — Model Guide")
    print("=" * 70)
    
    print_model_comparison()
    
    print("\n📊 MODEL RECOMMENDATIONS:")
    test_tasks = [
        "Classify customer sentiment from product reviews",
        "Write a detailed research report on AI trends",
        "Analyze complex medical records for diagnosis support",
        "Answer simple FAQ questions for a website chatbot",
    ]
    for task in test_tasks:
        recommendation = recommend_model(task)
        print(f"  Task: {task[:50]:<52} → {recommendation}")
    
    analyze_use_cases()
    cost_optimization_demo()
    
    print("\n✅ Key takeaway: Choose the smallest model that gets the job done!")


if __name__ == "__main__":
    main()
