# 🐍 Python Basics

## 🎯 What You Will Learn
- How to write Python variables, functions, loops, and conditionals
- Why Python is the #1 language for AI and machine learning
- How to write a function that cleans text for AI input

## ⏱️ Time Required
60 minutes

## 📋 Prerequisites
- A computer with Python 3.8+ installed
- A text editor (VS Code recommended)

---

## 🧠 The Concept (Plain English First)

Python is a programming language that reads almost like English. Think of it as **giving instructions to a very literal friend**. If you say "make me a sandwich," a human knows what you mean. But Python needs exact instructions: "Open the bread bag. Take out two slices. Put peanut butter on one slice..."

Python is the most popular language for AI because almost every AI library (including Anthropic's SDK) is built for Python first. Learning Python is your ticket to the entire AI ecosystem.

The beauty of Python is its simplicity. Where other languages need lots of boilerplate code (like Java or C++), Python lets you focus on *what* you want to do rather than *how* to tell the computer to do it.

---

## 🔍 How It Actually Works (Under the Hood)

Python is an **interpreted language**, meaning your code runs line by line:

```
Your Python Code (.py file)
        ↓
Python Interpreter reads line 1
        ↓
Executes line 1
        ↓
Python Interpreter reads line 2
        ↓
Executes line 2
        ↓
... and so on until the end
```

Key building blocks:

1. **Variables** — Named containers for data (`name = "Claude"`)
2. **Functions** — Reusable blocks of instructions (`def greet(name):`)
3. **Loops** — Repeat actions (`for item in list:`)
4. **Conditionals** — Make decisions (`if condition:`)
5. **Data types** — Strings, integers, floats, lists, dictionaries

---

## 💻 Your First Example

```python
# ============================================
# Python Basics — Your First Script
# ============================================

# --- VARIABLES ---
# Variables store data. Think of them as labeled boxes.
name = "Claude"          # A string (text)
version = 3              # An integer (whole number)
temperature = 0.7        # A float (decimal number)
is_ai = True             # A boolean (True or False)

# Print them out
print(f"Name: {name}")
print(f"Version: {version}")
print(f"Temperature: {temperature}")
print(f"Is AI: {is_ai}")

# --- LISTS ---
# Lists hold multiple items, like a shopping list
models = ["haiku", "sonnet", "opus"]
print(f"\nAvailable models: {models}")
print(f"First model: {models[0]}")    # Index starts at 0
print(f"Last model: {models[-1]}")    # Negative index = from the end

# --- DICTIONARIES ---
# Dictionaries map keys to values, like a real dictionary maps words to definitions
model_info = {
    "name": "claude-3-5-sonnet",
    "max_tokens": 8192,
    "supports_vision": True
}
print(f"\nModel name: {model_info['name']}")

# --- CONDITIONALS ---
# Make decisions based on conditions
user_budget = 50  # dollars per month

if user_budget < 10:
    print("\nRecommendation: Use Haiku (cheapest)")
elif user_budget < 100:
    print("\nRecommendation: Use Sonnet (best value)")
else:
    print("\nRecommendation: Use Opus (most capable)")

# --- LOOPS ---
# Repeat actions for each item
print("\n--- Model List ---")
for i, model in enumerate(models, 1):
    print(f"{i}. {model}")

# --- FUNCTIONS ---
# Reusable blocks of code
def calculate_cost(input_tokens, output_tokens, price_per_million_input=3.0, price_per_million_output=15.0):
    """Calculate the cost of an API call based on token usage."""
    input_cost = (input_tokens / 1_000_000) * price_per_million_input
    output_cost = (output_tokens / 1_000_000) * price_per_million_output
    total_cost = input_cost + output_cost
    return total_cost

# Use the function
cost = calculate_cost(input_tokens=1000, output_tokens=500)
print(f"\nAPI call cost: ${cost:.6f}")

# --- ERROR HANDLING ---
# Gracefully handle things that might go wrong
try:
    result = 10 / 0  # This will cause an error
except ZeroDivisionError:
    print("\nError: Cannot divide by zero!")
except Exception as e:
    print(f"\nUnexpected error: {e}")
finally:
    print("This always runs, error or not.")
```

---

## 🏗️ Real-World Example (Practical)

Here is a function you would actually use in AI projects — cleaning text before sending it to Claude:

```python
def clean_text_for_ai(raw_text):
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
    # Step 1: Remove extra whitespace (multiple spaces become one)
    import re
    cleaned = re.sub(r'\s+', ' ', raw_text)
    
    # Step 2: Remove leading/trailing whitespace
    cleaned = cleaned.strip()
    
    # Step 3: Remove null bytes and other control characters
    cleaned = re.sub(r'[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]', '', cleaned)
    
    # Step 4: Normalize quotes (smart quotes → straight quotes)
    cleaned = cleaned.replace('\u201c', '"').replace('\u201d', '"')
    cleaned = cleaned.replace('\u2018', "'").replace('\u2019', "'")
    
    # Step 5: Limit length (Claude has token limits)
    max_chars = 100000  # ~25,000 tokens approximately
    if len(cleaned) > max_chars:
        cleaned = cleaned[:max_chars] + "... [truncated]"
    
    return cleaned


# Test it with messy text
messy_text = """
    This   is    some   messy   text   from   a    website.

    It has    weird spacing     and
    
    
    lots of blank lines.    Plus some \u201csmart quotes\u201d that might cause issues.
"""

clean = clean_text_for_ai(messy_text)
print("Original length:", len(messy_text))
print("Cleaned length:", len(clean))
print("Cleaned text:", clean)
```

---

## ⚠️ Common Mistakes Beginners Make

### Mistake 1: Mutable Default Arguments
```python
# ❌ WRONG — the list is shared across all calls!
def add_message(message, history=[]):
    history.append(message)
    return history

result1 = add_message("Hello")
result2 = add_message("World")
print(result2)  # ['Hello', 'World'] — 'Hello' leaked in!

# ✅ RIGHT — use None and create a new list each time
def add_message(message, history=None):
    if history is None:
        history = []
    history.append(message)
    return history
```

### Mistake 2: Forgetting to Handle Errors
```python
# ❌ WRONG — crashes if the API is down
response = call_api(prompt)
print(response.text)

# ✅ RIGHT — handle potential failures
try:
    response = call_api(prompt)
    print(response.text)
except ConnectionError:
    print("Could not connect to API. Check your internet.")
except Exception as e:
    print(f"Something went wrong: {e}")
```

### Mistake 3: String vs Integer Confusion
```python
# ❌ WRONG — "3" is a string, not a number
max_tokens = "1024"
total = max_tokens + 100  # TypeError!

# ✅ RIGHT — use the correct type
max_tokens = 1024
total = max_tokens + 100  # Works: 1124
```

---

## 🧪 Try It Yourself

1. Create a new file called `my_first_script.py`
2. Write a function called `format_prompt` that takes a `question` string and a `context` string, and returns a formatted prompt string like: `"Context: {context}\n\nQuestion: {question}\n\nAnswer:"`
3. Test it with a sample question and context
4. Add error handling for empty strings
5. Run it: `python my_first_script.py`

---

## ✅ Key Takeaways

- Python reads like English — focus on **what** you want, not complex syntax
- Variables, functions, loops, and conditionals are your four building blocks
- Always use `try/except` for code that might fail (especially API calls)
- Python is the #1 language for AI — every Anthropic tool uses it
- Clean, well-commented code saves you hours of debugging later

---

## ➡️ Next Steps
[APIs and HTTP →](../02_APIs_And_HTTP/)
