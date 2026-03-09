"""
JSON and Data Formats — Complete Working Example
==================================================
This script demonstrates JSON parsing, creation, and
manipulation — essential for working with Claude's API.

Run this file: python example.py
"""

import json


# ============================================
# 1. PYTHON DICT ↔ JSON CONVERSION
# ============================================

print("=== 1. Python Dict ↔ JSON ===")

# A Python dictionary (this mirrors a Claude API request)
api_request = {
    "model": "claude-3-5-sonnet-20241022",
    "max_tokens": 1024,
    "messages": [
        {"role": "user", "content": "What is JSON?"}
    ]
}

# Convert to JSON string (what gets sent over HTTP)
json_string = json.dumps(api_request, indent=2)
print(f"JSON string:\n{json_string}\n")

# Convert back to Python dict (what you work with in code)
parsed_back = json.loads(json_string)
print(f"Model: {parsed_back['model']}")
print(f"Message: {parsed_back['messages'][0]['content']}")
print()


# ============================================
# 2. PARSING A CLAUDE API RESPONSE
# ============================================

print("=== 2. Parsing Claude Response ===")

# This is what Claude's API returns (as a JSON string)
raw_response = '''{
    "id": "msg_01XFDUDYJgAACzvnptvVoYEL",
    "type": "message",
    "role": "assistant",
    "content": [
        {
            "type": "text",
            "text": "JSON (JavaScript Object Notation) is a lightweight data format."
        }
    ],
    "model": "claude-3-5-sonnet-20241022",
    "stop_reason": "end_turn",
    "usage": {
        "input_tokens": 12,
        "output_tokens": 15
    }
}'''

# Parse the JSON string into a Python dictionary
response = json.loads(raw_response)

# Extract the text content safely
content_blocks = response.get("content", [])
if content_blocks:
    answer_text = content_blocks[0].get("text", "No text found")
else:
    answer_text = "No content blocks"

print(f"Claude's answer: {answer_text}")
print(f"Model used: {response['model']}")
print(f"Tokens used: {response['usage']['input_tokens']} in, {response['usage']['output_tokens']} out")
print(f"Stop reason: {response['stop_reason']}")
print()


# ============================================
# 3. WORKING WITH NESTED JSON
# ============================================

print("=== 3. Nested JSON (Complex Responses) ===")

# A more complex response with multiple content blocks
complex_response = {
    "id": "msg_complex_example",
    "content": [
        {"type": "text", "text": "Here is a summary:"},
        {"type": "text", "text": "1. JSON is lightweight\n2. JSON is human-readable\n3. JSON is universal"},
    ],
    "usage": {
        "input_tokens": 50,
        "output_tokens": 30,
        "cache_creation_input_tokens": 0,
        "cache_read_input_tokens": 0,
    }
}

# Extract all text blocks
all_text = []
for block in complex_response["content"]:
    if block["type"] == "text":
        all_text.append(block["text"])

full_response = "\n".join(all_text)
print(f"Full response:\n{full_response}")
print()


# ============================================
# 4. SAFE JSON PARSING
# ============================================

print("=== 4. Safe JSON Parsing ===")

def safe_parse_json(raw_string):
    """
    Safely parse a JSON string with error handling.
    Returns (data, error) tuple.
    """
    try:
        data = json.loads(raw_string)
        return data, None
    except json.JSONDecodeError as e:
        return None, f"Invalid JSON at line {e.lineno}, col {e.colno}: {e.msg}"
    except TypeError as e:
        return None, f"Wrong type: {e}"

# Test with valid JSON
data, error = safe_parse_json('{"name": "Claude", "version": 3}')
print(f"Valid JSON: data={data}, error={error}")

# Test with invalid JSON (single quotes)
data, error = safe_parse_json("{'name': 'Claude'}")
print(f"Invalid JSON: data={data}, error={error}")

# Test with empty string
data, error = safe_parse_json("")
print(f"Empty string: data={data}, error={error}")
print()


# ============================================
# 5. BUILDING API REQUESTS
# ============================================

print("=== 5. Building API Requests ===")

def build_messages_request(
    user_message,
    model="claude-3-5-sonnet-20241022",
    max_tokens=1024,
    system_prompt=None,
    temperature=1.0,
    conversation_history=None
):
    """
    Build a properly formatted Claude API request body.
    
    Args:
        user_message: The user's current message
        model: Claude model to use
        max_tokens: Maximum response tokens
        system_prompt: Optional system prompt
        temperature: Creativity level (0-1)
        conversation_history: Optional list of previous messages
    
    Returns:
        Dictionary ready to be sent as JSON
    """
    # Build messages array
    messages = []
    
    # Add conversation history if provided
    if conversation_history:
        messages.extend(conversation_history)
    
    # Add the new user message
    messages.append({"role": "user", "content": user_message})
    
    # Build the request body
    request_body = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": messages,
    }
    
    # Add optional fields
    if system_prompt:
        request_body["system"] = system_prompt
    
    if temperature != 1.0:
        request_body["temperature"] = temperature
    
    return request_body


# Build a simple request
simple_request = build_messages_request("What is Python?")
print(f"Simple request:\n{json.dumps(simple_request, indent=2)}")
print()

# Build a request with conversation history
history = [
    {"role": "user", "content": "Hi, I want to learn about AI"},
    {"role": "assistant", "content": "Great! What aspect of AI interests you?"},
]
complex_request = build_messages_request(
    "Tell me about Claude",
    system_prompt="You are a helpful AI tutor.",
    temperature=0.7,
    conversation_history=history,
)
print(f"Complex request:\n{json.dumps(complex_request, indent=2)}")
print()


# ============================================
# 6. JSON FILES (Save/Load)
# ============================================

print("=== 6. JSON File Operations ===")

# Data to save
config = {
    "default_model": "claude-3-5-sonnet-20241022",
    "max_tokens": 2048,
    "temperature": 0.7,
    "models": {
        "fast": "claude-3-haiku-20240307",
        "balanced": "claude-3-5-sonnet-20241022",
        "powerful": "claude-3-opus-20240229"
    }
}

# Save to file
config_path = "/tmp/ai_config.json"
try:
    with open(config_path, "w") as f:
        json.dump(config, f, indent=2)
    print(f"Saved config to {config_path}")
except IOError as e:
    print(f"Error saving: {e}")

# Load from file
try:
    with open(config_path, "r") as f:
        loaded_config = json.load(f)
    print(f"Loaded model: {loaded_config['default_model']}")
    print(f"Fast model: {loaded_config['models']['fast']}")
except FileNotFoundError:
    print("Config file not found")
except json.JSONDecodeError:
    print("Config file contains invalid JSON")
print()

print("=" * 50)
print("All examples completed successfully!")
print("You are ready to move on to: 04_Git_And_GitHub")
print("=" * 50)
