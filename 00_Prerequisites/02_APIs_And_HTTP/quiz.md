# 📝 Quiz — APIs and HTTP

## Question 1: HTTP Methods
Which HTTP method does Claude's API use when you send a prompt?

<details>
<summary>Show Answer</summary>

**Answer:** POST

**Explanation:** POST is used when you are sending data to the server and expecting it to create/process something. You send your prompt (data) and Claude creates a response. GET is for retrieving data, PUT for updating, and DELETE for removing.
</details>

---

## Question 2: Status Codes
You receive a 429 status code from the API. What should you do?

<details>
<summary>Show Answer</summary>

**Answer:** Wait and retry the request after a delay (exponential backoff).

**Explanation:** 429 means "Too Many Requests" — you have hit the rate limit. The correct response is to wait (typically doubling the wait time each retry: 1s, 2s, 4s) and try again. Do NOT keep sending requests immediately — that will make things worse.
</details>

---

## Question 3: API Keys
What is the safest way to store an API key?

<details>
<summary>Show Answer</summary>

**Answer:** In an environment variable, loaded at runtime.

**Explanation:** Never hardcode API keys in your source code. Use environment variables (`os.getenv("ANTHROPIC_API_KEY")`) or a `.env` file (with `python-dotenv`). Always add `.env` to your `.gitignore` to prevent accidentally committing secrets to Git.
</details>

---

## Question 4: Error Handling
What is wrong with this code?
```python
response = requests.post(url, json=data)
result = response.json()
print(result["content"][0]["text"])
```

<details>
<summary>Show Answer</summary>

**Answer:** It does not check the status code or handle errors.

**Explanation:** If the API returns an error (400, 401, 429, 500), `response.json()` might fail or return an error object without a "content" key, causing a crash. Always check `response.status_code == 200` before parsing, and wrap in try/except.
</details>

---

## Question 5: Request Structure
In a Claude API request, what are the three required fields in the request body?

<details>
<summary>Show Answer</summary>

**Answer:** `model`, `max_tokens`, and `messages`

**Explanation:** Every Claude API request must specify:
1. `model` — which Claude model to use (e.g., "claude-3-5-sonnet-20241022")
2. `max_tokens` — maximum tokens in the response
3. `messages` — array of message objects with `role` and `content`
</details>
