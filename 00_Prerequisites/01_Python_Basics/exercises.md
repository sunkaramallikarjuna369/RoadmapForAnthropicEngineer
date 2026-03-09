# 🏋️ Exercises — Python Basics

## Exercise 1: Variable Types
Create variables for an AI chatbot configuration and print them.

**Task:**
```python
# Create these variables:
# - bot_name (string): "Mallik Assistant"
# - max_response_length (integer): 2048
# - creativity_level (float): 0.8
# - is_active (boolean): True
# - supported_languages (list): ["English", "Spanish", "French"]
# Print each variable with its type
```

**Solution:**
```python
bot_name = "Mallik Assistant"
max_response_length = 2048
creativity_level = 0.8
is_active = True
supported_languages = ["English", "Spanish", "French"]

print(f"bot_name: {bot_name} (type: {type(bot_name).__name__})")
print(f"max_response_length: {max_response_length} (type: {type(max_response_length).__name__})")
print(f"creativity_level: {creativity_level} (type: {type(creativity_level).__name__})")
print(f"is_active: {is_active} (type: {type(is_active).__name__})")
print(f"supported_languages: {supported_languages} (type: {type(supported_languages).__name__})")
```

---

## Exercise 2: Build a Prompt Formatter
Write a function that takes a role, task, and context, and returns a formatted prompt.

**Task:**
```python
def format_prompt(role, task, context):
    # Return a formatted string like:
    # "You are a {role}.\n\nContext: {context}\n\nTask: {task}"
    pass

# Test with:
# role = "helpful Python tutor"
# task = "Explain list comprehensions"
# context = "The student knows basic loops but not advanced Python"
```

**Solution:**
```python
def format_prompt(role, task, context):
    """Format a structured prompt for Claude."""
    if not role or not task:
        raise ValueError("Role and task are required")
    
    prompt = f"You are a {role}."
    if context:
        prompt += f"\n\nContext: {context}"
    prompt += f"\n\nTask: {task}"
    
    return prompt

# Test
result = format_prompt(
    role="helpful Python tutor",
    task="Explain list comprehensions",
    context="The student knows basic loops but not advanced Python"
)
print(result)
```

---

## Exercise 3: Token Cost Calculator
Build a function that calculates the cost for multiple API calls.

**Task:**
```python
def calculate_daily_cost(num_requests, avg_input_tokens, avg_output_tokens, model="sonnet"):
    # Calculate total daily cost
    # Pricing (per million tokens):
    #   haiku:  input=$0.25,  output=$1.25
    #   sonnet: input=$3.00,  output=$15.00
    #   opus:   input=$15.00, output=$75.00
    # Return a dictionary with total_input_tokens, total_output_tokens, and total_cost
    pass

# Test: 1000 requests, 500 input tokens each, 200 output tokens each, using sonnet
```

**Solution:**
```python
def calculate_daily_cost(num_requests, avg_input_tokens, avg_output_tokens, model="sonnet"):
    """Calculate the total daily cost for API usage."""
    pricing = {
        "haiku":  {"input": 0.25,  "output": 1.25},
        "sonnet": {"input": 3.00,  "output": 15.00},
        "opus":   {"input": 15.00, "output": 75.00},
    }
    
    if model not in pricing:
        raise ValueError(f"Unknown model: {model}")
    
    total_input = num_requests * avg_input_tokens
    total_output = num_requests * avg_output_tokens
    
    input_cost = (total_input / 1_000_000) * pricing[model]["input"]
    output_cost = (total_output / 1_000_000) * pricing[model]["output"]
    
    return {
        "total_input_tokens": total_input,
        "total_output_tokens": total_output,
        "total_cost": round(input_cost + output_cost, 4),
    }

result = calculate_daily_cost(1000, 500, 200, "sonnet")
print(f"Total input tokens: {result['total_input_tokens']:,}")
print(f"Total output tokens: {result['total_output_tokens']:,}")
print(f"Total daily cost: ${result['total_cost']}")
```

---

## Exercise 4: Message History Manager
Create a class or functions to manage conversation history for a chatbot.

**Task:**
```python
# Build functions to:
# 1. add_message(history, role, content) — add a message to history
# 2. get_last_n_messages(history, n) — return the last n messages
# 3. count_tokens_estimate(history) — estimate total tokens in history
# 4. trim_history(history, max_tokens) — remove oldest messages to stay under limit
```

**Solution:**
```python
def add_message(history, role, content):
    """Add a message to the conversation history."""
    if role not in ("user", "assistant"):
        raise ValueError("Role must be 'user' or 'assistant'")
    if not content.strip():
        raise ValueError("Content cannot be empty")
    history.append({"role": role, "content": content})
    return history

def get_last_n_messages(history, n):
    """Return the last n messages from history."""
    return history[-n:] if n > 0 else []

def count_tokens_estimate(history):
    """Estimate the total tokens in the conversation history."""
    total_chars = sum(len(msg["content"]) for msg in history)
    return int(total_chars / 4)  # Rough estimate: 1 token per 4 chars

def trim_history(history, max_tokens):
    """Remove oldest messages until under the token limit."""
    while count_tokens_estimate(history) > max_tokens and len(history) > 1:
        history.pop(0)
    return history

# Test
history = []
add_message(history, "user", "Hello, Claude!")
add_message(history, "assistant", "Hello! How can I help you today?")
add_message(history, "user", "Explain Python decorators")
add_message(history, "assistant", "Decorators are a way to modify functions...")

print(f"Total messages: {len(history)}")
print(f"Estimated tokens: {count_tokens_estimate(history)}")
print(f"Last 2 messages: {get_last_n_messages(history, 2)}")
```

---

## Exercise 5: Error-Resilient File Reader
Write a function that safely reads a text file and prepares it for AI input.

**Task:**
```python
import re

def read_and_prepare(filepath):
    # 1. Try to read the file
    # 2. If file not found, return an error message (don't crash)
    # 3. Clean the text: remove extra whitespace, normalize quotes
    # 4. Return a dict with: success (bool), content (str), char_count (int), token_estimate (int)
    pass
```

**Solution:**
```python
import re

def read_and_prepare(filepath):
    """Safely read a file and prepare its content for AI input."""
    try:
        with open(filepath, 'r', encoding='utf-8') as f:
            raw_text = f.read()
    except FileNotFoundError:
        return {
            "success": False,
            "content": f"File not found: {filepath}",
            "char_count": 0,
            "token_estimate": 0,
        }
    except PermissionError:
        return {
            "success": False,
            "content": f"Permission denied: {filepath}",
            "char_count": 0,
            "token_estimate": 0,
        }
    except Exception as e:
        return {
            "success": False,
            "content": f"Error reading file: {e}",
            "char_count": 0,
            "token_estimate": 0,
        }
    
    # Clean the text
    cleaned = re.sub(r'\s+', ' ', raw_text).strip()
    cleaned = cleaned.replace('\u201c', '"').replace('\u201d', '"')
    cleaned = cleaned.replace('\u2018', "'").replace('\u2019', "'")
    
    return {
        "success": True,
        "content": cleaned,
        "char_count": len(cleaned),
        "token_estimate": int(len(cleaned) / 4),
    }

# Test with a non-existent file (demonstrates error handling)
result = read_and_prepare("nonexistent.txt")
print(f"Success: {result['success']}")
print(f"Content: {result['content']}")
```
