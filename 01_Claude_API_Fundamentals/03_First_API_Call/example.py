#!/usr/bin/env python3
"""
First API Call — Complete working examples with error handling.
"""
import os
import time
import json

try:
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", "demo-key"))
    HAS_CLIENT = bool(os.environ.get("ANTHROPIC_API_KEY"))
except Exception:
    HAS_CLIENT = False


# ─── Section 1: Basic Call ───────────────────────────────────────────────────

def basic_api_call(prompt: str) -> dict:
    """Make a basic API call and return structured result."""
    if not HAS_CLIENT:
        return {"text": f"[DEMO] Response to: {prompt}", "input_tokens": 10, "output_tokens": 20}
    
    try:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=512,
            messages=[{"role": "user", "content": prompt}]
        )
        return {
            "text": response.content[0].text,
            "input_tokens": response.usage.input_tokens,
            "output_tokens": response.usage.output_tokens,
            "stop_reason": response.stop_reason,
        }
    except Exception as e:
        return {"error": str(e)}


# ─── Section 2: API Call with Retries ────────────────────────────────────────

def call_with_retry(prompt: str, model: str = "claude-3-5-sonnet-20241022",
                    max_tokens: int = 512, max_retries: int = 3) -> str:
    """Make API call with exponential backoff retry logic."""
    if not HAS_CLIENT:
        return f"[DEMO] Response to: {prompt[:50]}"
    
    for attempt in range(max_retries):
        try:
            response = client.messages.create(
                model=model,
                max_tokens=max_tokens,
                messages=[{"role": "user", "content": prompt}]
            )
            return response.content[0].text
        except anthropic.RateLimitError:
            if attempt < max_retries - 1:
                wait_time = 2 ** attempt
                print(f"Rate limited. Waiting {wait_time}s (attempt {attempt + 1}/{max_retries})...")
                time.sleep(wait_time)
            else:
                raise
        except anthropic.BadRequestError as e:
            raise ValueError(f"Invalid request: {e}") from e
    
    raise RuntimeError("Exceeded maximum retries")


# ─── Section 3: Inspect Response Object ──────────────────────────────────────

def inspect_response(prompt: str = "Say hello in exactly 3 words."):
    """Show the full structure of a Claude API response."""
    print("\n📦 Response Object Inspection:")
    print("-" * 50)
    
    if not HAS_CLIENT:
        print("  [DEMO mode — API key not configured]")
        print("  message.id = 'msg_demo123'")
        print("  message.type = 'message'")
        print("  message.role = 'assistant'")
        print("  message.content[0].type = 'text'")
        print("  message.content[0].text = 'Hello there friend!'")
        print("  message.model = 'claude-3-5-sonnet-20241022'")
        print("  message.stop_reason = 'end_turn'")
        print("  message.usage.input_tokens = 15")
        print("  message.usage.output_tokens = 5")
        return
    
    try:
        response = client.messages.create(
            model="claude-3-5-sonnet-20241022",
            max_tokens=50,
            messages=[{"role": "user", "content": prompt}]
        )
        
        print(f"  message.id = {response.id!r}")
        print(f"  message.type = {response.type!r}")
        print(f"  message.role = {response.role!r}")
        print(f"  message.content[0].type = {response.content[0].type!r}")
        print(f"  message.content[0].text = {response.content[0].text!r}")
        print(f"  message.model = {response.model!r}")
        print(f"  message.stop_reason = {response.stop_reason!r}")
        print(f"  message.usage.input_tokens = {response.usage.input_tokens}")
        print(f"  message.usage.output_tokens = {response.usage.output_tokens}")
    except Exception as e:
        print(f"  Error: {e}")


# ─── Section 4: Cost Calculator ──────────────────────────────────────────────

def estimate_call_cost(input_tokens: int, output_tokens: int,
                       model: str = "sonnet") -> float:
    """Estimate cost of a single API call."""
    pricing = {
        "haiku":  {"input": 0.25,  "output": 1.25},
        "sonnet": {"input": 3.00,  "output": 15.00},
        "opus":   {"input": 15.00, "output": 75.00},
    }
    p = pricing.get(model, pricing["sonnet"])
    cost = (input_tokens / 1_000_000 * p["input"] +
            output_tokens / 1_000_000 * p["output"])
    return round(cost, 6)


# ─── Section 5: Streaming Response ──────────────────────────────────────────

def stream_response(prompt: str):
    """Demonstrate streaming API responses."""
    print("\n📡 Streaming Response:")
    print("-" * 50)
    
    if not HAS_CLIENT:
        demo_text = "Streaming responses let you display text as it's generated, improving perceived speed for users."
        for word in demo_text.split():
            print(word, end=" ", flush=True)
            time.sleep(0.05)
        print()
        return
    
    try:
        with client.messages.stream(
            model="claude-3-5-sonnet-20241022",
            max_tokens=200,
            messages=[{"role": "user", "content": prompt}]
        ) as stream:
            for text in stream.text_stream:
                print(text, end="", flush=True)
        print()
    except Exception as e:
        print(f"Streaming error: {e}")


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("🚀 FIRST API CALL — Working Examples")
    print("=" * 60)
    
    # Basic call
    print("\n1️⃣  Basic API Call:")
    result = basic_api_call("What is 2+2? Just the number.")
    if "error" in result:
        print(f"  Error: {result['error']}")
    else:
        print(f"  Response: {result['text']}")
        print(f"  Tokens used: {result['input_tokens']} in, {result['output_tokens']} out")
        cost = estimate_call_cost(result["input_tokens"], result["output_tokens"])
        print(f"  Estimated cost: ${cost:.6f}")
    
    # Inspect response structure
    inspect_response()
    
    # Cost examples
    print("\n💰 Cost Estimates for Common Calls:")
    examples = [
        ("haiku",  10,  5,  "Simple yes/no question"),
        ("sonnet", 500, 300, "Document summarization"),
        ("opus",   2000, 1500, "Complex contract analysis"),
    ]
    print(f"  {'Model':<8} {'In':<6} {'Out':<6} {'Cost':<10} Task")
    print("  " + "-" * 55)
    for model, inp, out, task in examples:
        cost = estimate_call_cost(inp, out, model)
        print(f"  {model.capitalize():<8} {inp:<6} {out:<6} ${cost:<9.6f} {task}")
    
    # Streaming (demo)
    stream_response("Explain what API streaming means in 2 sentences.")
    
    print("\n✅ Done! You now know how to make Claude API calls.")


if __name__ == "__main__":
    main()
