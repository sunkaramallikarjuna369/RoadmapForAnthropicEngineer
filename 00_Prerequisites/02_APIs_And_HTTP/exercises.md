# 🏋️ Exercises — APIs and HTTP

## Exercise 1: Make a GET Request
Call a public API and print the response.

**Task:**
```python
# Use urllib (built-in) to call: https://api.open-meteo.com/v1/forecast
# Parameters: latitude=51.5074, longitude=-0.1278, current_weather=true
# Print the temperature in London
```

**Solution:**
```python
import json
from urllib.request import urlopen
from urllib.parse import urlencode

base_url = "https://api.open-meteo.com/v1/forecast"
params = {"latitude": 51.5074, "longitude": -0.1278, "current_weather": "true"}
url = f"{base_url}?{urlencode(params)}"

try:
    response = urlopen(url, timeout=10)
    data = json.loads(response.read().decode("utf-8"))
    weather = data["current_weather"]
    print(f"London Temperature: {weather['temperature']}°C")
    print(f"Wind Speed: {weather['windspeed']} km/h")
except Exception as e:
    print(f"Error: {e}")
```

---

## Exercise 2: Status Code Handler
Write a function that returns a human-readable message for any HTTP status code.

**Task:**
```python
def handle_status(code):
    # Return a tuple of (category, message)
    # Categories: "success", "redirect", "client_error", "server_error"
    pass

# Test with: 200, 301, 404, 429, 500
```

**Solution:**
```python
def handle_status(code):
    """Return category and human-readable message for HTTP status codes."""
    status_map = {
        200: ("success", "Request successful"),
        201: ("success", "Resource created successfully"),
        301: ("redirect", "Resource has moved permanently"),
        400: ("client_error", "Bad request — check your parameters"),
        401: ("client_error", "Unauthorized — check your API key"),
        403: ("client_error", "Forbidden — insufficient permissions"),
        404: ("client_error", "Not found — endpoint does not exist"),
        429: ("client_error", "Rate limited — slow down your requests"),
        500: ("server_error", "Internal server error — try again later"),
        502: ("server_error", "Bad gateway — upstream server issue"),
        503: ("server_error", "Service unavailable — server is down"),
    }
    
    if code in status_map:
        return status_map[code]
    elif 200 <= code < 300:
        return ("success", f"Success (code {code})")
    elif 300 <= code < 400:
        return ("redirect", f"Redirect (code {code})")
    elif 400 <= code < 500:
        return ("client_error", f"Client error (code {code})")
    else:
        return ("server_error", f"Server error (code {code})")

for code in [200, 301, 404, 429, 500]:
    category, message = handle_status(code)
    print(f"  {code}: [{category}] {message}")
```

---

## Exercise 3: Build a Request Builder
Create a function that constructs a Claude API request (without sending it).

**Task:**
```python
def build_claude_request(prompt, model="claude-3-5-sonnet-20241022", max_tokens=1024, system=None):
    # Return a dictionary with: url, method, headers, body
    # Headers should include: x-api-key, anthropic-version, content-type
    # Body should include: model, max_tokens, messages
    pass
```

**Solution:**
```python
import os

def build_claude_request(prompt, model="claude-3-5-sonnet-20241022", max_tokens=1024, system=None):
    """Build a Claude API request dictionary."""
    headers = {
        "x-api-key": os.getenv("ANTHROPIC_API_KEY", "YOUR_API_KEY"),
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    
    body = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [{"role": "user", "content": prompt}],
    }
    
    if system:
        body["system"] = system
    
    return {
        "url": "https://api.anthropic.com/v1/messages",
        "method": "POST",
        "headers": headers,
        "body": body,
    }

request = build_claude_request(
    prompt="What is Python?",
    system="You are a helpful coding tutor."
)
print(f"URL: {request['url']}")
print(f"Method: {request['method']}")
print(f"Model: {request['body']['model']}")
print(f"System: {request['body'].get('system', 'None')}")
```

---

## Exercise 4: Retry with Exponential Backoff
Implement a retry mechanism that waits progressively longer between retries.

**Task:**
```python
def retry_request(url, max_retries=3):
    # Try the request up to max_retries times
    # Wait 1s, 2s, 4s between retries (exponential backoff)
    # Return the response data or raise the last error
    pass
```

**Solution:**
```python
import json
import time
from urllib.request import urlopen
from urllib.error import URLError

def retry_request(url, max_retries=3):
    """Make a request with exponential backoff retry."""
    last_error = None
    
    for attempt in range(max_retries + 1):
        try:
            response = urlopen(url, timeout=10)
            data = json.loads(response.read().decode("utf-8"))
            return {"success": True, "data": data, "attempts": attempt + 1}
        except (URLError, Exception) as e:
            last_error = e
            if attempt < max_retries:
                wait = 2 ** attempt  # 1, 2, 4 seconds
                print(f"  Attempt {attempt + 1} failed. Retrying in {wait}s...")
                time.sleep(min(wait, 1))  # Cap for demo
    
    return {"success": False, "error": str(last_error), "attempts": max_retries + 1}

result = retry_request("https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true")
print(f"Success: {result['success']}, Attempts: {result['attempts']}")
```

---

## Exercise 5: Multi-City Weather Fetcher
Build a function that fetches weather for multiple cities and returns a summary.

**Task:**
```python
cities = {
    "New York": {"lat": 40.7128, "lon": -74.0060},
    "London": {"lat": 51.5074, "lon": -0.1278},
    "Tokyo": {"lat": 35.6762, "lon": 139.6503},
}

def get_multi_city_weather(cities_dict):
    # For each city, fetch the current weather
    # Return a list of dicts with: city, temperature, windspeed
    # Handle errors for individual cities without crashing
    pass
```

**Solution:**
```python
import json
from urllib.request import urlopen
from urllib.parse import urlencode

cities = {
    "New York": {"lat": 40.7128, "lon": -74.0060},
    "London": {"lat": 51.5074, "lon": -0.1278},
    "Tokyo": {"lat": 35.6762, "lon": 139.6503},
}

def get_multi_city_weather(cities_dict):
    """Fetch weather for multiple cities."""
    results = []
    
    for city, coords in cities_dict.items():
        try:
            params = urlencode({
                "latitude": coords["lat"],
                "longitude": coords["lon"],
                "current_weather": "true",
            })
            url = f"https://api.open-meteo.com/v1/forecast?{params}"
            response = urlopen(url, timeout=10)
            data = json.loads(response.read().decode("utf-8"))
            weather = data["current_weather"]
            
            results.append({
                "city": city,
                "temperature": weather["temperature"],
                "windspeed": weather["windspeed"],
                "status": "success",
            })
        except Exception as e:
            results.append({
                "city": city,
                "temperature": None,
                "windspeed": None,
                "status": f"error: {e}",
            })
    
    return results

weather_data = get_multi_city_weather(cities)
for w in weather_data:
    if w["status"] == "success":
        print(f"  {w['city']}: {w['temperature']}°C, Wind: {w['windspeed']} km/h")
    else:
        print(f"  {w['city']}: {w['status']}")
```
