# 🌐 APIs and HTTP

## 🎯 What You Will Learn
- What an API is and why every AI application uses them
- How HTTP requests and responses work
- How to make API calls with Python's requests library

## ⏱️ Time Required
60 minutes

## 📋 Prerequisites
- [Python Basics](../01_Python_Basics/)

---

## 🧠 The Concept (Plain English First)

An API (Application Programming Interface) is like **a menu at a restaurant**. You (the customer) look at the menu, choose what you want, and place an order. The kitchen (the server) prepares your food and delivers it to you. You never need to know HOW the kitchen works — you just need to know what is on the menu and how to order.

When you use Claude, you are making API calls. Your Python code sends a request ("Hey Claude, answer this question") to Anthropic's servers, and they send back a response ("Here is the answer"). The API is the menu that tells you exactly how to place your order.

HTTP (HyperText Transfer Protocol) is the language your computer uses to talk to servers over the internet. Every time you visit a website, your browser makes HTTP requests behind the scenes. When you call Claude's API, you are making HTTP requests to Anthropic's servers.

---

## 🔍 How It Actually Works (Under the Hood)

```
Your Python Code                    Anthropic's Servers
     |                                      |
     |  1. HTTP POST Request               |
     |  Headers: API Key, Content-Type      |
     |  Body: {"model": "...", ...}         |
     | -----------------------------------> |
     |                                      |
     |  2. Server processes request          |
     |     Claude generates response         |
     |                                      |
     |  3. HTTP Response                     |
     |  Status: 200 OK                       |
     |  Body: {"content": [...]}             |
     | <----------------------------------- |
     |                                      |
```

### HTTP Methods (The Types of Orders):
| Method | Restaurant Analogy | Use Case |
|--------|-------------------|----------|
| **GET** | "Can I see the menu?" | Retrieve data |
| **POST** | "I would like to order the pasta" | Send data / create something |
| **PUT** | "Actually, change my order to pizza" | Update/replace data |
| **DELETE** | "Cancel my order" | Remove data |

Claude's API uses **POST** — you are sending data (your prompt) and creating something (a response).

### HTTP Status Codes:
| Code | Meaning | Restaurant Analogy |
|------|---------|-------------------|
| **200** | OK — Success | "Here is your food!" |
| **400** | Bad Request | "Sorry, that is not on the menu" |
| **401** | Unauthorized | "You need a reservation (API key)" |
| **429** | Rate Limited | "Kitchen is too busy, try again later" |
| **500** | Server Error | "The kitchen caught fire" |

---

## 💻 Your First Example

```python
import requests
import json

# ============================================
# Making a GET request to a public API
# No API key needed — this is a free, public API
# ============================================

# The URL is the "restaurant address"
url = "https://api.open-meteo.com/v1/forecast"

# Parameters are your "order details"
params = {
    "latitude": 40.7128,      # New York City
    "longitude": -74.0060,
    "current_weather": True,   # We want current weather
}

try:
    # Make the request (place the order)
    response = requests.get(url, params=params)
    
    # Check if the order was successful
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 200:
        # Parse the JSON response (open the delivered package)
        data = response.json()
        
        weather = data["current_weather"]
        print(f"Temperature: {weather['temperature']}°C")
        print(f"Wind Speed: {weather['windspeed']} km/h")
        print(f"Weather Code: {weather['weathercode']}")
    else:
        print(f"Error: {response.status_code}")
        print(f"Message: {response.text}")
        
except requests.ConnectionError:
    print("Could not connect to the API. Check your internet connection.")
except requests.Timeout:
    print("The request timed out. The server might be slow.")
except Exception as e:
    print(f"An unexpected error occurred: {e}")
```

---

## 🏗️ Real-World Example (Practical)

This is how a POST request to Claude's API actually looks (the Anthropic SDK wraps this for you):

```python
import requests
import json
import os

def call_claude_raw(prompt, model="claude-3-5-sonnet-20241022", max_tokens=1024):
    """
    Call Claude's API using raw HTTP (without the SDK).
    This shows you exactly what happens under the hood.
    
    In practice, use the anthropic SDK instead — it handles
    all of this for you. This is for learning purposes.
    """
    url = "https://api.anthropic.com/v1/messages"
    
    # Headers are like showing your ID at the restaurant door
    headers = {
        "x-api-key": os.getenv("ANTHROPIC_API_KEY", "your-key-here"),
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    
    # Body is your actual order
    body = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }
    
    try:
        # Send the POST request
        response = requests.post(url, headers=headers, json=body, timeout=30)
        
        # Check for success
        if response.status_code == 200:
            data = response.json()
            return {
                "success": True,
                "text": data["content"][0]["text"],
                "model": data["model"],
                "input_tokens": data["usage"]["input_tokens"],
                "output_tokens": data["usage"]["output_tokens"],
            }
        elif response.status_code == 401:
            return {"success": False, "error": "Invalid API key"}
        elif response.status_code == 429:
            return {"success": False, "error": "Rate limited — too many requests"}
        else:
            return {"success": False, "error": f"HTTP {response.status_code}: {response.text}"}
            
    except requests.ConnectionError:
        return {"success": False, "error": "Could not connect to Anthropic API"}
    except requests.Timeout:
        return {"success": False, "error": "Request timed out after 30 seconds"}
    except Exception as e:
        return {"success": False, "error": str(e)}


# Example usage (will fail without a real API key, and that is okay)
result = call_claude_raw("What is the capital of France?")
if result["success"]:
    print(f"Response: {result['text']}")
    print(f"Tokens used: {result['input_tokens']} in, {result['output_tokens']} out")
else:
    print(f"Note: {result['error']}")
    print("This is expected if you have not set your API key yet.")
    print("You will learn how to do that in 01_Claude_API_Fundamentals!")
```

---

## ⚠️ Common Mistakes Beginners Make

### Mistake 1: Not Checking the Status Code
```python
# ❌ WRONG — assumes every request succeeds
response = requests.get(url)
data = response.json()  # Crashes if response is not JSON (e.g., 500 error)

# ✅ RIGHT — always check status first
response = requests.get(url)
if response.status_code == 200:
    data = response.json()
else:
    print(f"Error: {response.status_code}")
```

### Mistake 2: Not Handling Network Errors
```python
# ❌ WRONG — crashes if there is no internet
data = requests.get("https://api.example.com/data").json()

# ✅ RIGHT — handle connection issues
try:
    response = requests.get("https://api.example.com/data", timeout=10)
    response.raise_for_status()  # Raises exception for 4xx/5xx
    data = response.json()
except requests.exceptions.RequestException as e:
    print(f"Request failed: {e}")
```

### Mistake 3: Hardcoding API Keys in Code
```python
# ❌ WRONG — anyone who sees your code has your key
headers = {"x-api-key": "sk-ant-abc123-real-key-here"}

# ✅ RIGHT — use environment variables
import os
headers = {"x-api-key": os.getenv("ANTHROPIC_API_KEY")}
```

---

## 🧪 Try It Yourself

1. Create a new file called `my_api_call.py`
2. Use the `requests` library to call this free API: `https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true`
3. Parse the JSON response and print the temperature
4. Add error handling for connection errors and non-200 status codes
5. Run it: `python my_api_call.py`

---

## ✅ Key Takeaways

- An API is a menu — it tells you what you can order and how to order it
- HTTP methods: GET (read), POST (send/create), PUT (update), DELETE (remove)
- Always check the status code before processing the response
- Always wrap API calls in try/except for network errors
- Never hardcode API keys — use environment variables

---

## ➡️ Next Steps
[JSON and Data Formats →](../03_JSON_And_Data_Formats/)
