# 📋 JSON and Data Formats

## 🎯 What You Will Learn
- What JSON is and why every AI API uses it
- How JSON maps to Python dictionaries and lists
- How to parse and create JSON data in Python

## ⏱️ Time Required
45 minutes

## 📋 Prerequisites
- [Python Basics](../01_Python_Basics/)
- [APIs and HTTP](../02_APIs_And_HTTP/)

---

## 🧠 The Concept (Plain English First)

JSON (JavaScript Object Notation) is like **a universal language for data — like a standardized form that every computer can read**. When you fill out a form at the doctor's office, the fields (name, age, address) are always in the same structure. JSON works the same way — it is a structured format that both your Python code and Claude's servers understand.

Every time you call Claude's API, you send JSON (your prompt) and receive JSON (Claude's response). Understanding JSON is not optional — it is the language of AI APIs.

The beauty of JSON is its simplicity. It only has a few data types: strings, numbers, booleans, arrays (lists), objects (dictionaries), and null. That is it. No complex types, no surprises.

---

## 🔍 How It Actually Works (Under the Hood)

### JSON ↔ Python Mapping
```
JSON                    Python
─────────────────       ─────────────────
{ }  (object)     →     dict
[ ]  (array)      →     list
"string"          →     str
123               →     int
12.5              →     float
true / false      →     True / False
null              →     None
```

### Claude API Response Structure (JSON):
```json
{
  "id": "msg_01ABC123",
  "type": "message",
  "role": "assistant",
  "content": [
    {
      "type": "text",
      "text": "Hello! How can I help you?"
    }
  ],
  "model": "claude-3-5-sonnet-20241022",
  "usage": {
    "input_tokens": 12,
    "output_tokens": 8
  }
}
```

---

## 💻 Your First Example

```python
import json

# ============================================
# JSON Basics in Python
# ============================================

# A Python dictionary (this is basically JSON)
claude_response = {
    "id": "msg_01ABC123",
    "type": "message",
    "role": "assistant",
    "content": [
        {
            "type": "text",
            "text": "Python is a programming language."
        }
    ],
    "model": "claude-3-5-sonnet-20241022",
    "usage": {
        "input_tokens": 15,
        "output_tokens": 42
    }
}

# Access nested data
text = claude_response["content"][0]["text"]
print(f"Claude said: {text}")

# Access usage info
tokens_in = claude_response["usage"]["input_tokens"]
tokens_out = claude_response["usage"]["output_tokens"]
print(f"Tokens: {tokens_in} in, {tokens_out} out")

# Convert Python dict → JSON string
json_string = json.dumps(claude_response, indent=2)
print(f"\nJSON string:\n{json_string}")

# Convert JSON string → Python dict
parsed = json.loads(json_string)
print(f"\nParsed back: {parsed['model']}")
```

---

## 🏗️ Real-World Example (Practical)

```python
import json

def parse_claude_response(response_json):
    """
    Parse a Claude API response and extract useful information.
    This is what happens inside the Anthropic SDK.
    
    Args:
        response_json: Raw JSON string from the API
        
    Returns:
        Dictionary with extracted fields
    """
    try:
        data = json.loads(response_json) if isinstance(response_json, str) else response_json
    except json.JSONDecodeError as e:
        return {"success": False, "error": f"Invalid JSON: {e}"}
    
    # Extract the text content
    text_parts = []
    for block in data.get("content", []):
        if block.get("type") == "text":
            text_parts.append(block["text"])
    
    return {
        "success": True,
        "text": "\n".join(text_parts),
        "model": data.get("model", "unknown"),
        "input_tokens": data.get("usage", {}).get("input_tokens", 0),
        "output_tokens": data.get("usage", {}).get("output_tokens", 0),
        "stop_reason": data.get("stop_reason", "unknown"),
    }

# Test with a simulated response
sample_response = json.dumps({
    "id": "msg_example",
    "type": "message",
    "role": "assistant",
    "content": [{"type": "text", "text": "The capital of France is Paris."}],
    "model": "claude-3-5-sonnet-20241022",
    "stop_reason": "end_turn",
    "usage": {"input_tokens": 15, "output_tokens": 8}
})

result = parse_claude_response(sample_response)
print(f"Text: {result['text']}")
print(f"Model: {result['model']}")
print(f"Tokens: {result['input_tokens']} in, {result['output_tokens']} out")
```

---

## ⚠️ Common Mistakes Beginners Make

### Mistake 1: JSON String vs Python Dict
```python
# ❌ WRONG — trying to access a string like a dictionary
json_string = '{"name": "Claude"}'
print(json_string["name"])  # TypeError!

# ✅ RIGHT — parse the string first
data = json.loads(json_string)
print(data["name"])  # "Claude"
```

### Mistake 2: Single Quotes in JSON
```python
# ❌ WRONG — JSON requires double quotes
bad_json = "{'name': 'Claude'}"
data = json.loads(bad_json)  # JSONDecodeError!

# ✅ RIGHT — always use double quotes in JSON
good_json = '{"name": "Claude"}'
data = json.loads(good_json)  # Works!
```

### Mistake 3: Not Handling Missing Keys
```python
# ❌ WRONG — crashes if key does not exist
text = response["content"][0]["text"]

# ✅ RIGHT — use .get() with defaults
content = response.get("content", [])
text = content[0]["text"] if content else "No response"
```

---

## 🧪 Try It Yourself

1. Create a file called `json_practice.py`
2. Create a Python dictionary representing a Claude API request with: model, max_tokens, and messages
3. Convert it to a JSON string with pretty printing
4. Parse it back to a Python dictionary
5. Extract the user's message from the parsed data
6. Run it: `python json_practice.py`

---

## ✅ Key Takeaways

- JSON is the universal language for API data — both sending and receiving
- Python dicts are almost identical to JSON objects
- Use `json.dumps()` to convert Python → JSON string
- Use `json.loads()` to convert JSON string → Python
- Always use `.get()` for safe access to potentially missing keys
- JSON uses double quotes, not single quotes

---

## ➡️ Next Steps
[Git and GitHub →](../04_Git_And_GitHub/)
