"""
APIs and HTTP — Complete Working Example
=========================================
This script demonstrates how to make HTTP requests,
handle responses, and work with APIs — the foundation
for calling Claude's API.

Run this file: python example.py
Requirements: pip install requests
"""

import json
import time
from urllib.request import urlopen, Request
from urllib.error import URLError, HTTPError
from urllib.parse import urlencode


# ============================================
# 1. MAKING A SIMPLE GET REQUEST
# ============================================

def make_get_request(base_url, params=None):
    """
    Make a GET request using only Python's built-in urllib.
    No external libraries needed!
    
    Args:
        base_url: The API endpoint URL
        params: Optional dictionary of query parameters
        
    Returns:
        Dictionary with success status, data, and metadata
    """
    try:
        # Build the full URL with query parameters
        if params:
            query_string = urlencode(params)
            full_url = f"{base_url}?{query_string}"
        else:
            full_url = base_url
        
        # Create the request object
        request = Request(full_url)
        request.add_header("User-Agent", "PythonLearner/1.0")
        
        # Make the request
        start_time = time.time()
        response = urlopen(request, timeout=10)
        elapsed = time.time() - start_time
        
        # Read and parse the response
        raw_data = response.read().decode("utf-8")
        data = json.loads(raw_data)
        
        return {
            "success": True,
            "status_code": response.status,
            "data": data,
            "elapsed_seconds": round(elapsed, 3),
        }
        
    except HTTPError as e:
        return {
            "success": False,
            "status_code": e.code,
            "error": f"HTTP Error: {e.reason}",
        }
    except URLError as e:
        return {
            "success": False,
            "status_code": None,
            "error": f"Connection Error: {e.reason}",
        }
    except json.JSONDecodeError:
        return {
            "success": False,
            "status_code": 200,
            "error": "Response was not valid JSON",
        }
    except Exception as e:
        return {
            "success": False,
            "status_code": None,
            "error": f"Unexpected error: {e}",
        }


print("=== 1. Simple GET Request ===")
result = make_get_request(
    "https://api.open-meteo.com/v1/forecast",
    params={
        "latitude": 40.7128,
        "longitude": -74.0060,
        "current_weather": "true",
    }
)

if result["success"]:
    weather = result["data"].get("current_weather", {})
    print(f"  Status: {result['status_code']}")
    print(f"  Response time: {result['elapsed_seconds']}s")
    print(f"  Temperature: {weather.get('temperature', 'N/A')}°C")
    print(f"  Wind Speed: {weather.get('windspeed', 'N/A')} km/h")
else:
    print(f"  Error: {result['error']}")
print()


# ============================================
# 2. UNDERSTANDING HTTP STATUS CODES
# ============================================

def explain_status_code(code):
    """
    Explain what an HTTP status code means in plain English.
    
    Args:
        code: HTTP status code (integer)
        
    Returns:
        Human-readable explanation
    """
    status_codes = {
        200: ("OK", "Success! The server processed your request."),
        201: ("Created", "Success! A new resource was created."),
        204: ("No Content", "Success! But there is nothing to return."),
        301: ("Moved Permanently", "This URL has moved. Use the new one."),
        400: ("Bad Request", "Your request was malformed. Check your data."),
        401: ("Unauthorized", "You need a valid API key to access this."),
        403: ("Forbidden", "Your API key is valid but lacks permission."),
        404: ("Not Found", "This endpoint does not exist."),
        429: ("Too Many Requests", "Slow down! You hit the rate limit."),
        500: ("Internal Server Error", "Something broke on the server side."),
        502: ("Bad Gateway", "The server got an invalid response from upstream."),
        503: ("Service Unavailable", "The server is temporarily down."),
    }
    
    if code in status_codes:
        name, description = status_codes[code]
        return f"{code} {name}: {description}"
    elif 200 <= code < 300:
        return f"{code}: Success (specific code not in our list)"
    elif 300 <= code < 400:
        return f"{code}: Redirect (the resource moved)"
    elif 400 <= code < 500:
        return f"{code}: Client Error (something wrong with your request)"
    elif 500 <= code < 600:
        return f"{code}: Server Error (something wrong on their end)"
    else:
        return f"{code}: Unknown status code"


print("=== 2. HTTP Status Codes ===")
for code in [200, 401, 429, 500]:
    print(f"  {explain_status_code(code)}")
print()


# ============================================
# 3. SIMULATING API CALL TO CLAUDE (Structure)
# ============================================

def simulate_claude_api_call(prompt, model="claude-3-5-sonnet-20241022", max_tokens=1024):
    """
    Simulate what happens when you call Claude's API.
    This shows the exact request structure without needing a real API key.
    
    In real code, the Anthropic SDK builds this request for you.
    """
    # This is exactly what the Anthropic SDK sends
    request_body = {
        "model": model,
        "max_tokens": max_tokens,
        "messages": [
            {
                "role": "user",
                "content": prompt
            }
        ]
    }
    
    # This is what the headers look like
    request_headers = {
        "x-api-key": "sk-ant-***hidden***",
        "anthropic-version": "2023-06-01",
        "content-type": "application/json",
    }
    
    # This is what a typical response looks like
    simulated_response = {
        "id": "msg_01XFDUDYJgAACzvnptvVoYEL",
        "type": "message",
        "role": "assistant",
        "content": [
            {
                "type": "text",
                "text": f"[Simulated response to: {prompt[:50]}...]"
            }
        ],
        "model": model,
        "stop_reason": "end_turn",
        "usage": {
            "input_tokens": len(prompt.split()) * 2,
            "output_tokens": 50,
        }
    }
    
    return {
        "request": {
            "method": "POST",
            "url": "https://api.anthropic.com/v1/messages",
            "headers": request_headers,
            "body": request_body,
        },
        "response": {
            "status_code": 200,
            "body": simulated_response,
        }
    }


print("=== 3. Claude API Request Structure ===")
result = simulate_claude_api_call("Explain quantum computing in simple terms")

print("  REQUEST:")
print(f"    Method: {result['request']['method']}")
print(f"    URL: {result['request']['url']}")
print(f"    Headers: {json.dumps(result['request']['headers'], indent=6)}")
print(f"    Body: {json.dumps(result['request']['body'], indent=6)}")
print()
print("  RESPONSE:")
print(f"    Status: {result['response']['status_code']}")
response_body = result["response"]["body"]
print(f"    Model: {response_body['model']}")
print(f"    Text: {response_body['content'][0]['text']}")
print(f"    Tokens: {response_body['usage']['input_tokens']} in, {response_body['usage']['output_tokens']} out")
print()


# ============================================
# 4. RETRY LOGIC (Essential for Production)
# ============================================

def request_with_retry(url, max_retries=3, backoff_factor=1.0):
    """
    Make a request with automatic retry on failure.
    Uses exponential backoff: wait longer between each retry.
    
    This is ESSENTIAL for production AI applications because:
    - APIs can be temporarily overloaded (429)
    - Network connections can be flaky
    - Servers can have brief outages (503)
    
    Args:
        url: The URL to request
        max_retries: Maximum number of retry attempts
        backoff_factor: Base time to wait between retries (seconds)
        
    Returns:
        Response data or error information
    """
    for attempt in range(max_retries + 1):
        try:
            request = Request(url)
            response = urlopen(request, timeout=10)
            data = json.loads(response.read().decode("utf-8"))
            
            if attempt > 0:
                print(f"    Succeeded on attempt {attempt + 1}")
            
            return {"success": True, "data": data, "attempts": attempt + 1}
            
        except (URLError, HTTPError) as e:
            wait_time = backoff_factor * (2 ** attempt)  # Exponential backoff
            
            if attempt < max_retries:
                print(f"    Attempt {attempt + 1} failed: {e}. Retrying in {wait_time}s...")
                time.sleep(min(wait_time, 0.5))  # Cap at 0.5s for demo
            else:
                return {
                    "success": False,
                    "error": str(e),
                    "attempts": attempt + 1,
                }
    
    return {"success": False, "error": "Max retries exceeded", "attempts": max_retries + 1}


print("=== 4. Retry Logic ===")
# This will succeed on first try (valid URL)
result = request_with_retry(
    "https://api.open-meteo.com/v1/forecast?latitude=52.52&longitude=13.41&current_weather=true"
)
print(f"  Success: {result['success']}, Attempts: {result['attempts']}")
print()


# ============================================
# 5. BUILDING A SIMPLE API CLIENT CLASS
# ============================================

class SimpleAPIClient:
    """
    A reusable API client that handles common patterns:
    - Base URL configuration
    - Default headers
    - Error handling
    - Response parsing
    
    This pattern is what the Anthropic SDK uses internally.
    """
    
    def __init__(self, base_url, default_headers=None):
        self.base_url = base_url.rstrip("/")
        self.default_headers = default_headers or {}
    
    def get(self, endpoint, params=None):
        """Make a GET request to the API."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        if params:
            url += "?" + urlencode(params)
        
        try:
            request = Request(url)
            for key, value in self.default_headers.items():
                request.add_header(key, value)
            
            response = urlopen(request, timeout=10)
            return {
                "success": True,
                "status": response.status,
                "data": json.loads(response.read().decode("utf-8")),
            }
        except Exception as e:
            return {"success": False, "error": str(e)}
    
    def __repr__(self):
        return f"SimpleAPIClient(base_url='{self.base_url}')"


print("=== 5. Simple API Client ===")
client = SimpleAPIClient("https://api.open-meteo.com")
print(f"  Client: {client}")

result = client.get("/v1/forecast", params={
    "latitude": 35.6762,
    "longitude": 139.6503,
    "current_weather": "true",
})

if result["success"]:
    weather = result["data"].get("current_weather", {})
    print(f"  Tokyo Weather: {weather.get('temperature', 'N/A')}°C")
else:
    print(f"  Error: {result['error']}")
print()

print("=" * 50)
print("All examples completed successfully!")
print("You are ready to move on to: 03_JSON_And_Data_Formats")
print("=" * 50)
