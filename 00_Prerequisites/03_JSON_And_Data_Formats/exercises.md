# 🏋️ Exercises — JSON and Data Formats

## Exercise 1: Parse a Claude Response
Extract the answer text from a raw JSON response string.

**Task:**
```python
import json
raw = '{"content": [{"type": "text", "text": "Paris is the capital of France."}], "usage": {"input_tokens": 10, "output_tokens": 8}}'
# Parse the JSON and print the text and token counts
```

**Solution:**
```python
import json
raw = '{"content": [{"type": "text", "text": "Paris is the capital of France."}], "usage": {"input_tokens": 10, "output_tokens": 8}}'
data = json.loads(raw)
text = data["content"][0]["text"]
tokens_in = data["usage"]["input_tokens"]
tokens_out = data["usage"]["output_tokens"]
print(f"Answer: {text}")
print(f"Tokens: {tokens_in} in, {tokens_out} out")
```

---

## Exercise 2: Build a Request Body
Create a function to build a Claude API request body.

**Task:**
```python
def build_request(prompt, model="claude-3-5-sonnet-20241022", max_tokens=1024):
    # Return a dict with model, max_tokens, messages
    pass
```

**Solution:**
```python
import json

def build_request(prompt, model="claude-3-5-sonnet-20241022", max_tokens=1024):
    return {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}]
    }

req = build_request("Explain JSON")
print(json.dumps(req, indent=2))
```

---

## Exercise 3: Safe JSON Parser
Write a function that safely parses JSON and returns a default on failure.

**Task:**
```python
def safe_parse(json_string, default=None):
    # Try to parse JSON, return default if it fails
    pass
```

**Solution:**
```python
import json

def safe_parse(json_string, default=None):
    try:
        return json.loads(json_string)
    except (json.JSONDecodeError, TypeError):
        return default if default is not None else {}

print(safe_parse('{"valid": true}'))
print(safe_parse('not json', {"error": "invalid"}))
print(safe_parse(None))
```

---

## Exercise 4: Conversation History Manager
Build functions to manage a conversation as a JSON-compatible list.

**Task:**
```python
def create_conversation():
    # Return empty messages list
    pass

def add_turn(messages, role, content):
    # Add a message, validate role is "user" or "assistant"
    pass

def to_json(messages):
    # Convert to formatted JSON string
    pass
```

**Solution:**
```python
import json

def create_conversation():
    return []

def add_turn(messages, role, content):
    if role not in ("user", "assistant"):
        raise ValueError(f"Invalid role: {role}")
    messages.append({"role": role, "content": content})
    return messages

def to_json(messages):
    return json.dumps(messages, indent=2)

conv = create_conversation()
add_turn(conv, "user", "Hello!")
add_turn(conv, "assistant", "Hi! How can I help?")
add_turn(conv, "user", "Explain JSON")
print(to_json(conv))
```

---

## Exercise 5: Config File Manager
Create a system to save and load AI configuration from JSON files.

**Task:**
```python
def save_config(config_dict, filepath):
    # Save config to a JSON file
    pass

def load_config(filepath, defaults=None):
    # Load config from file, use defaults if file missing
    pass
```

**Solution:**
```python
import json

def save_config(config_dict, filepath):
    try:
        with open(filepath, "w") as f:
            json.dump(config_dict, f, indent=2)
        return True
    except IOError as e:
        print(f"Error saving config: {e}")
        return False

def load_config(filepath, defaults=None):
    try:
        with open(filepath, "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return defaults or {}
    except json.JSONDecodeError:
        print("Warning: Config file corrupted, using defaults")
        return defaults or {}

config = {"model": "sonnet", "max_tokens": 2048, "temperature": 0.7}
save_config(config, "/tmp/test_config.json")
loaded = load_config("/tmp/test_config.json")
print(f"Loaded: {loaded}")
missing = load_config("/tmp/nonexistent.json", defaults={"model": "haiku"})
print(f"Missing file defaults: {missing}")
```
