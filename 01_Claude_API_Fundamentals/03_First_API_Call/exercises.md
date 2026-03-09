# 🏋️ Exercises — First API Call

## Exercise 1: Basic Call
Make a Claude API call asking for a haiku about Python programming.

**Solution:**
```python
import anthropic
client = anthropic.Anthropic()

response = client.messages.create(
    model="claude-3-haiku-20240307",
    max_tokens=100,
    messages=[{"role": "user", "content": "Write a haiku about Python programming."}]
)
print(response.content[0].text)
```

---

## Exercise 2: Response Parser
Write a function that extracts key info from a Claude response object.

**Solution:**
```python
def parse_response(response) -> dict:
    return {
        "text": response.content[0].text,
        "input_tokens": response.usage.input_tokens,
        "output_tokens": response.usage.output_tokens,
        "stop_reason": response.stop_reason,
        "model": response.model,
    }

response = client.messages.create(
    model="claude-3-haiku-20240307",
    max_tokens=50,
    messages=[{"role": "user", "content": "Say hi"}]
)
info = parse_response(response)
print(info)
```

---

## Exercise 3: Cost Tracker
Build a function that tracks cumulative cost across multiple API calls.

**Solution:**
```python
class CostTracker:
    PRICING = {
        "haiku":  {"input": 0.25,  "output": 1.25},
        "sonnet": {"input": 3.00,  "output": 15.00},
        "opus":   {"input": 15.00, "output": 75.00},
    }
    
    def __init__(self):
        self.total_input = 0
        self.total_output = 0
        self.calls = 0
    
    def track(self, response):
        self.total_input += response.usage.input_tokens
        self.total_output += response.usage.output_tokens
        self.calls += 1
    
    def get_cost(self, model="sonnet"):
        p = self.PRICING.get(model, self.PRICING["sonnet"])
        return (self.total_input / 1e6 * p["input"] +
                self.total_output / 1e6 * p["output"])

tracker = CostTracker()
# tracker.track(response1)
# tracker.track(response2)
print(f"Estimated cost: ${tracker.get_cost():.4f}")
```

---

## Exercise 4: Retry Wrapper
Build a retry wrapper with exponential backoff.

**Solution:**
```python
import time
import anthropic

def call_with_retry(prompt, model="claude-3-haiku-20240307",
                    max_tokens=200, retries=3):
    client = anthropic.Anthropic()
    for attempt in range(retries):
        try:
            return client.messages.create(
                model=model,
                max_tokens=max_tokens,
                messages=[{"role": "user", "content": prompt}]
            )
        except anthropic.RateLimitError:
            if attempt < retries - 1:
                time.sleep(2 ** attempt)
            else:
                raise
        except anthropic.APIError as e:
            raise RuntimeError(f"API error: {e}") from e

response = call_with_retry("What is 1+1?")
print(response.content[0].text)
```

---

## Exercise 5: Batch Processor
Process a list of prompts and collect all responses.

**Solution:**
```python
import time
import anthropic

def batch_process(prompts: list, model="claude-3-haiku-20240307") -> list:
    client = anthropic.Anthropic()
    results = []
    for i, prompt in enumerate(prompts):
        try:
            resp = client.messages.create(
                model=model,
                max_tokens=100,
                messages=[{"role": "user", "content": prompt}]
            )
            results.append({"prompt": prompt, "response": resp.content[0].text, "error": None})
        except Exception as e:
            results.append({"prompt": prompt, "response": None, "error": str(e)})
        time.sleep(0.5)  # Rate limit buffer
    return results

prompts = ["Capital of France?", "Capital of Japan?", "Capital of Brazil?"]
results = batch_process(prompts)
for r in results:
    print(f"Q: {r['prompt']} → A: {r['response']}")
```
