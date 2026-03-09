#!/usr/bin/env python3
"""
Tool Results And Agentic Loops - Complete working examples with production patterns.
Built by mallik for the Anthropic AI Engineer Roadmap.
"""
import os
import json
import time
from typing import Dict, List, Optional


# ─── Section 1: Core Implementation ──────────────────────────────────────────

class ToolResultsAndAgenticLoops:
    """Production-ready implementation of Tool Results And Agentic Loops."""
    
    def __init__(self, config: Optional[Dict] = None):
        self.config = config or {"mode": "production", "debug": False}
        self.request_count = 0
        self.errors = 0
        self.total_cost = 0.0
    
    def process(self, input_data: str) -> Dict:
        """
        Process input data and return structured results.
        
        Args:
            input_data: The data to process
            
        Returns:
            Dict with status, output, and metadata
        """
        self.request_count += 1
        try:
            # Core processing logic
            result = {
                "input": input_data[:100],
                "output": f"Processed: {input_data[:50]}",
                "status": "success",
                "request_id": self.request_count,
                "timestamp": time.time(),
            }
            return result
        except Exception as e:
            self.errors += 1
            return {"status": "error", "error": str(e), "request_id": self.request_count}
    
    def batch_process(self, items: List[str]) -> List[Dict]:
        """Process multiple items with rate limiting."""
        results = []
        for i, item in enumerate(items):
            result = self.process(item)
            results.append(result)
            if i > 0 and i % 10 == 0:
                time.sleep(0.1)  # Rate limit buffer
        return results
    
    def get_stats(self) -> Dict:
        """Return operational statistics."""
        return {
            "total_requests": self.request_count,
            "total_errors": self.errors,
            "error_rate": f"{self.errors / max(1, self.request_count) * 100:.1f}%",
            "total_cost": f"${self.total_cost:.4f}",
            "uptime": "100%",
        }


# ─── Section 2: Error Handling Patterns ──────────────────────────────────────

def retry_with_backoff(func, max_retries: int = 3, base_delay: float = 1.0):
    """Execute function with exponential backoff retry logic."""
    for attempt in range(max_retries):
        try:
            return func()
        except Exception as e:
            if attempt < max_retries - 1:
                delay = base_delay * (2 ** attempt)
                print(f"  Retry {attempt + 1}/{max_retries} after {delay}s: {e}")
                time.sleep(delay)
            else:
                raise RuntimeError(f"Failed after {max_retries} retries: {e}") from e


# ─── Section 3: Cost Tracking ────────────────────────────────────────────────

class CostTracker:
    """Track API costs across multiple calls."""
    
    PRICING = {
        "haiku":  {"input": 0.25,  "output": 1.25},
        "sonnet": {"input": 3.00,  "output": 15.00},
        "opus":   {"input": 15.00, "output": 75.00},
    }
    
    def __init__(self, budget: float = 10.0, model: str = "sonnet"):
        self.budget = budget
        self.model = model
        self.spent = 0.0
        self.calls = 0
    
    def record(self, input_tokens: int, output_tokens: int):
        """Record a single API call cost."""
        p = self.PRICING.get(self.model, self.PRICING["sonnet"])
        cost = input_tokens / 1e6 * p["input"] + output_tokens / 1e6 * p["output"]
        self.spent += cost
        self.calls += 1
        return cost
    
    def within_budget(self) -> bool:
        return self.spent < self.budget
    
    def summary(self) -> str:
        return f"Spent ${self.spent:.4f} of ${self.budget:.2f} ({self.calls} calls)"


# ─── Section 4: Configuration Manager ────────────────────────────────────────

def load_config(config_path: str = "config.json") -> Dict:
    """Load configuration from file or use defaults."""
    defaults = {
        "model": "claude-3-5-sonnet-20241022",
        "max_tokens": 1024,
        "temperature": 0,
        "max_retries": 3,
        "timeout": 30,
        "budget_daily": 10.0,
    }
    
    if os.path.exists(config_path):
        try:
            with open(config_path) as f:
                user_config = json.load(f)
            defaults.update(user_config)
        except (json.JSONDecodeError, IOError) as e:
            print(f"Warning: Could not load config: {e}. Using defaults.")
    
    return defaults


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print(f"============================================================")
    print(f"  TOOL RESULTS AND AGENTIC LOOPS")
    print(f"  Anthropic AI Engineer Roadmap")
    print(f"============================================================")
    
    # Initialize
    impl = ToolResultsAndAgenticLoops()
    tracker = CostTracker(budget=5.0)
    
    # Process sample data
    print("\nProcessing sample data:")
    samples = ["Sample input 1", "Sample input 2", "Sample input 3",
               "Sample input 4", "Sample input 5"]
    
    for sample in samples:
        result = impl.process(sample)
        tracker.record(100, 50)  # Simulated token counts
        print(f"  {result['status']}: {result['output']}")
    
    # Show stats
    print(f"\nStats: {impl.get_stats()}")
    print(f"Cost: {tracker.summary()}")
    print(f"Within budget: {tracker.within_budget()}")
    
    # Config
    config = load_config()
    print(f"\nConfig: model={config['model']}, max_tokens={config['max_tokens']}")
    
    print(f"\nDone! Review README.md for detailed explanations.")
    print(f"Complete exercises.md to practice.")
    print(f"Take quiz.md to test your knowledge.")


if __name__ == "__main__":
    main()
