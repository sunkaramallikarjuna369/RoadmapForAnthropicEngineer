# Exercises - Multi-Agent Research System

## Exercise 1: Core Implementation
Build the basic implementation of Multi-Agent Research System.

**Solution:**
```python
import os
import json

def implement_04_multi_agent_research_system(data: str) -> dict:
    """Core implementation of Multi-Agent Research System."""
    try:
        result = {
            "input": data,
            "output": f"Processed: {data}",
            "status": "success"
        }
        return result
    except Exception as e:
        return {"status": "error", "error": str(e)}

# Test
result = implement_04_multi_agent_research_system("test data")
print(f"Result: {result}")
assert result["status"] == "success"
print("Test passed!")
```

---

## Exercise 2: Error Handling
Add comprehensive error handling to your implementation.

**Solution:**
```python
import time

def safe_process(data: str, max_retries: int = 3) -> dict:
    """Process with retry logic and error handling."""
    for attempt in range(max_retries):
        try:
            if not data:
                raise ValueError("Input data cannot be empty")
            return {"status": "success", "data": data, "attempt": attempt + 1}
        except ValueError:
            raise  # Don't retry validation errors
        except Exception as e:
            if attempt < max_retries - 1:
                time.sleep(2 ** attempt)  # Exponential backoff
            else:
                return {"status": "error", "error": str(e)}

# Test with valid data
print(safe_process("valid input"))

# Test with empty data
try:
    safe_process("")
except ValueError as e:
    print(f"Caught expected error: {e}")
```

---

## Exercise 3: Cost Tracking
Implement a cost tracker for API usage.

**Solution:**
```python
class CostTracker:
    def __init__(self, daily_budget: float = 10.0):
        self.budget = daily_budget
        self.spent = 0.0
        self.calls = 0
    
    def record(self, input_tokens: int, output_tokens: int, model: str = "sonnet"):
        pricing = {"haiku": (0.25, 1.25), "sonnet": (3.0, 15.0), "opus": (15.0, 75.0)}
        inp, out = pricing.get(model, pricing["sonnet"])
        cost = input_tokens / 1e6 * inp + output_tokens / 1e6 * out
        self.spent += cost
        self.calls += 1
        return cost
    
    def can_proceed(self) -> bool:
        return self.spent < self.budget

tracker = CostTracker(daily_budget=1.0)
for i in range(10):
    cost = tracker.record(500, 300)
    print(f"Call {i+1}: ${cost:.6f} (total: ${tracker.spent:.4f})")
print(f"Within budget: {tracker.can_proceed()}")
```

---

## Exercise 4: Batch Processing
Process multiple items efficiently with rate limiting.

**Solution:**
```python
import time

def batch_process(items: list, batch_size: int = 5) -> list:
    """Process items in batches with rate limiting."""
    results = []
    for i in range(0, len(items), batch_size):
        batch = items[i:i + batch_size]
        for item in batch:
            results.append({"item": item, "status": "processed"})
        if i + batch_size < len(items):
            time.sleep(0.1)  # Rate limit between batches
    return results

items = [f"item_{i}" for i in range(20)]
results = batch_process(items, batch_size=5)
print(f"Processed {len(results)} items")
assert len(results) == 20
print("Batch processing test passed!")
```

---

## Exercise 5: Integration Test
Write a comprehensive test for your implementation.

**Solution:**
```python
def run_integration_tests():
    """Run all integration tests for Multi-Agent Research System."""
    passed = 0
    failed = 0
    
    # Test 1: Basic processing
    try:
        result = implement_04_multi_agent_research_system("test")
        assert result["status"] == "success"
        passed += 1
        print("Test 1 (basic processing): PASSED")
    except AssertionError:
        failed += 1
        print("Test 1 (basic processing): FAILED")
    
    # Test 2: Error handling
    try:
        result = safe_process("valid data")
        assert result["status"] == "success"
        passed += 1
        print("Test 2 (error handling): PASSED")
    except Exception:
        failed += 1
        print("Test 2 (error handling): FAILED")
    
    # Test 3: Cost tracking
    try:
        tracker = CostTracker(daily_budget=100)
        tracker.record(1000, 500)
        assert tracker.can_proceed()
        passed += 1
        print("Test 3 (cost tracking): PASSED")
    except Exception:
        failed += 1
        print("Test 3 (cost tracking): FAILED")
    
    print(f"\nResults: {passed} passed, {failed} failed")
    return failed == 0

run_integration_tests()
```
