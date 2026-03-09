"""
Python Basics — Complete Working Example
=========================================
This script demonstrates all the Python fundamentals you need
before starting your Anthropic AI Engineer journey.

Run this file: python example.py
"""

import re
from typing import Optional


# ============================================
# 1. VARIABLES AND DATA TYPES
# ============================================

# Strings — text data (most common in AI work)
model_name = "claude-3-5-sonnet-20241022"
user_question = "What is machine learning?"

# Numbers — for calculations
max_tokens = 1024
temperature = 0.7
cost_per_million_tokens = 3.00

# Booleans — True/False flags
is_streaming = False
has_system_prompt = True

# Lists — ordered collections
available_models = ["claude-3-haiku-20240307", "claude-3-5-sonnet-20241022", "claude-3-opus-20240229"]

# Dictionaries — key-value pairs (like JSON, which you will use constantly)
api_config = {
    "model": model_name,
    "max_tokens": max_tokens,
    "temperature": temperature,
    "stream": is_streaming,
}

print("=== Variables and Data Types ===")
print(f"Model: {model_name}")
print(f"Config: {api_config}")
print()


# ============================================
# 2. FUNCTIONS
# ============================================

def estimate_tokens(text: str) -> int:
    """
    Estimate the number of tokens in a text string.
    
    Rule of thumb: 1 token is roughly 4 characters in English.
    This is an approximation — the actual tokenizer is more complex.
    
    Args:
        text: The input string to estimate tokens for
        
    Returns:
        Estimated number of tokens
    """
    # Simple estimation: split by spaces and punctuation
    words = text.split()
    # Average English word is about 1.3 tokens
    estimated_tokens = int(len(words) * 1.3)
    return estimated_tokens


def calculate_api_cost(
    input_tokens: int,
    output_tokens: int,
    model: str = "sonnet"
) -> float:
    """
    Calculate the cost of an API call based on token usage.
    
    Args:
        input_tokens: Number of tokens in the prompt
        output_tokens: Number of tokens in the response
        model: Which Claude model ('haiku', 'sonnet', or 'opus')
        
    Returns:
        Cost in US dollars
    """
    # Pricing per million tokens (as of 2024)
    pricing = {
        "haiku": {"input": 0.25, "output": 1.25},
        "sonnet": {"input": 3.00, "output": 15.00},
        "opus": {"input": 15.00, "output": 75.00},
    }
    
    if model not in pricing:
        raise ValueError(f"Unknown model: {model}. Choose from: {list(pricing.keys())}")
    
    input_cost = (input_tokens / 1_000_000) * pricing[model]["input"]
    output_cost = (output_tokens / 1_000_000) * pricing[model]["output"]
    
    return round(input_cost + output_cost, 6)


print("=== Functions ===")
sample_text = "Explain quantum computing to me like I am five years old"
tokens = estimate_tokens(sample_text)
print(f"Text: '{sample_text}'")
print(f"Estimated tokens: {tokens}")

cost = calculate_api_cost(input_tokens=500, output_tokens=200, model="sonnet")
print(f"API call cost (Sonnet, 500 in / 200 out): ${cost}")
print()


# ============================================
# 3. CONDITIONALS
# ============================================

def recommend_model(budget_per_day: float, needs_vision: bool = False) -> str:
    """
    Recommend a Claude model based on budget and requirements.
    
    Args:
        budget_per_day: Daily budget in US dollars
        needs_vision: Whether the use case requires image understanding
        
    Returns:
        Recommended model name
    """
    if budget_per_day < 1:
        recommendation = "claude-3-haiku-20240307"
        reason = "Most cost-effective for simple tasks"
    elif budget_per_day < 20:
        recommendation = "claude-3-5-sonnet-20241022"
        reason = "Best balance of cost and capability"
    else:
        recommendation = "claude-3-opus-20240229"
        reason = "Most capable for complex reasoning"
    
    if needs_vision:
        reason += " (all Claude 3+ models support vision)"
    
    return f"{recommendation} — {reason}"


print("=== Conditionals ===")
print(f"Budget $0.50/day: {recommend_model(0.50)}")
print(f"Budget $10/day: {recommend_model(10)}")
print(f"Budget $50/day with vision: {recommend_model(50, needs_vision=True)}")
print()


# ============================================
# 4. LOOPS
# ============================================

def batch_estimate_costs(prompts: list, model: str = "sonnet") -> list:
    """
    Estimate costs for a batch of prompts.
    
    Args:
        prompts: List of prompt strings
        model: Claude model to use
        
    Returns:
        List of dictionaries with prompt info and estimated cost
    """
    results = []
    
    for i, prompt in enumerate(prompts, 1):
        input_tokens = estimate_tokens(prompt)
        # Assume output is roughly 2x input for estimation
        output_tokens = input_tokens * 2
        cost = calculate_api_cost(input_tokens, output_tokens, model)
        
        results.append({
            "prompt_number": i,
            "prompt_preview": prompt[:50] + "..." if len(prompt) > 50 else prompt,
            "estimated_input_tokens": input_tokens,
            "estimated_output_tokens": output_tokens,
            "estimated_cost": cost,
        })
    
    return results


print("=== Loops ===")
sample_prompts = [
    "What is Python?",
    "Explain the difference between a list and a tuple in Python with examples",
    "Write a complete REST API using FastAPI that handles user authentication with JWT tokens",
]

costs = batch_estimate_costs(sample_prompts)
total_cost = 0
for result in costs:
    print(f"  Prompt {result['prompt_number']}: {result['prompt_preview']}")
    print(f"    Tokens: {result['estimated_input_tokens']} in / {result['estimated_output_tokens']} out")
    print(f"    Cost: ${result['estimated_cost']}")
    total_cost += result['estimated_cost']

print(f"  Total estimated cost: ${total_cost:.6f}")
print()


# ============================================
# 5. ERROR HANDLING
# ============================================

def safe_api_call(prompt: str, model: str = "sonnet") -> Optional[str]:
    """
    Simulate a safe API call with proper error handling.
    
    In real code, this would call the Anthropic API.
    Here we simulate it to show error handling patterns.
    
    Args:
        prompt: The user's prompt
        model: The model to use
        
    Returns:
        The response text, or None if the call failed
    """
    try:
        # Validate inputs before making the call
        if not prompt or not prompt.strip():
            raise ValueError("Prompt cannot be empty")
        
        if len(prompt) > 100000:
            raise ValueError("Prompt is too long (max 100,000 characters)")
        
        if model not in ["haiku", "sonnet", "opus"]:
            raise ValueError(f"Invalid model: {model}")
        
        # Simulate API call (in real code, this would be client.messages.create())
        response = f"[Simulated response to: '{prompt[:30]}...']"
        return response
        
    except ValueError as e:
        print(f"  Validation error: {e}")
        return None
    except ConnectionError:
        print("  Connection error: Could not reach the API. Check your internet.")
        return None
    except Exception as e:
        print(f"  Unexpected error: {type(e).__name__}: {e}")
        return None


print("=== Error Handling ===")
# Test with valid input
result = safe_api_call("Tell me about Python")
print(f"  Valid call result: {result}")

# Test with empty input
result = safe_api_call("")
print(f"  Empty call result: {result}")

# Test with invalid model
result = safe_api_call("Hello", model="invalid")
print(f"  Invalid model result: {result}")
print()


# ============================================
# 6. TEXT CLEANING FOR AI (Real-world utility)
# ============================================

def clean_text_for_ai(raw_text: str) -> str:
    """
    Clean and prepare text before sending to an AI model.
    
    Why: AI models work better with clean, well-formatted text.
    Raw text from websites or documents often has extra whitespace,
    weird characters, and formatting issues.
    
    Args:
        raw_text: The messy text from a document, website, or user input
        
    Returns:
        Cleaned text ready to send to Claude
    """
    if not raw_text:
        return ""
    
    # Step 1: Remove extra whitespace (multiple spaces become one)
    cleaned = re.sub(r'\s+', ' ', raw_text)
    
    # Step 2: Remove leading/trailing whitespace
    cleaned = cleaned.strip()
    
    # Step 3: Remove null bytes and other control characters
    cleaned = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', cleaned)
    
    # Step 4: Normalize quotes (smart quotes to straight quotes)
    cleaned = cleaned.replace('\u201c', '"').replace('\u201d', '"')
    cleaned = cleaned.replace('\u2018', "'").replace('\u2019', "'")
    
    # Step 5: Limit length (Claude has context limits)
    max_chars = 100000
    if len(cleaned) > max_chars:
        cleaned = cleaned[:max_chars] + "... [truncated]"
    
    return cleaned


print("=== Text Cleaning ===")
messy_text = """
    This   is    some   messy   text   from   a    website.

    It has    weird spacing     and


    lots of blank lines.    Plus some \u201csmart quotes\u201d that might cause issues.
"""

clean = clean_text_for_ai(messy_text)
print(f"  Original length: {len(messy_text)} characters")
print(f"  Cleaned length: {len(clean)} characters")
print(f"  Cleaned text: {clean}")
print()

print("=" * 50)
print("All examples completed successfully!")
print("You are ready to move on to: 02_APIs_And_HTTP")
print("=" * 50)
