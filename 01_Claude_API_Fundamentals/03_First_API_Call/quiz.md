# 🧪 Quiz — First API Call

## Question 1
**What three parameters are required in every `client.messages.create()` call?**

<details>
<summary>Click to reveal answer</summary>

1. **model** — Which Claude model to use (e.g., "claude-3-5-sonnet-20241022")
2. **max_tokens** — Maximum number of tokens in the response
3. **messages** — List of message objects with role and content

Without all three, the API will return an error.
</details>

---

## Question 2
**How do you access the text response from a Claude API call?**

<details>
<summary>Click to reveal answer</summary>

```python
text = message.content[0].text
```

`message.content` is a **list** of content blocks (Claude can return multiple blocks). For a standard text response, you access the first element `[0]` and then `.text`.
</details>

---

## Question 3
**What does `stop_reason: "max_tokens"` mean and why is it a problem?**

<details>
<summary>Click to reveal answer</summary>

It means Claude stopped generating because it hit the `max_tokens` limit — not because it finished naturally. The response is **truncated**. Fix it by increasing `max_tokens`. A natural completion has `stop_reason: "end_turn"`.
</details>

---

## Question 4
**Why should you use exponential backoff when retrying API calls?**

<details>
<summary>Click to reveal answer</summary>

If you retry immediately after a rate limit error, you'll likely get rate-limited again immediately. Exponential backoff (wait 1s, then 2s, then 4s) gives the API server time to recover and reduces load. It's the standard pattern for all API retry logic.
</details>

---

## Question 5
**What is the difference between `input_tokens` and `output_tokens` in the usage object?**

<details>
<summary>Click to reveal answer</summary>

- **input_tokens**: Tokens in your prompt (system prompt + messages you sent)
- **output_tokens**: Tokens in Claude's response

Output tokens cost significantly more than input tokens (e.g., Sonnet: $3/M input vs $15/M output). This is why keeping responses concise saves money — use `max_tokens` to cap output length.
</details>
