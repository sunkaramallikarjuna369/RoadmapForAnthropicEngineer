# 🧪 Quiz — Messages API Deep Dive

## Question 1
**Why must you send the full conversation history on every API call?**

<details>
<summary>Click to reveal answer</summary>

Claude has **no memory between API calls**. Each call is completely independent. To maintain a conversation, you must send all previous messages every time. The API is stateless — it doesn't store any session data on the server side.
</details>

---

## Question 2
**In what order must messages alternate in the messages array?**

<details>
<summary>Click to reveal answer</summary>

Messages must alternate **user → assistant → user → assistant**. Two consecutive messages with the same role will cause an API error. The conversation must always start with a user message.
</details>

---

## Question 3
**What is the difference between the system prompt and the first user message?**

<details>
<summary>Click to reveal answer</summary>

The **system prompt** is a separate parameter that sets Claude's persistent persona, tone, and rules for the entire conversation. The **first user message** is the conversation starter. System prompts don't appear in `messages` — they go in the separate `system` parameter. Example: `system="You are a Python expert"` + `messages=[{"role":"user","content":"Help me debug this"}]`
</details>

---

## Question 4
**What happens when your conversation history exceeds Claude's context window?**

<details>
<summary>Click to reveal answer</summary>

You'll get a `context_window_exceeded` error. Claude 3 models have a 200,000 token context window. To fix it, implement history trimming — remove the oldest message pairs until the history fits. Always keep the most recent context, since that's most relevant to the current conversation.
</details>

---

## Question 5
**When should you use streaming vs regular API responses?**

<details>
<summary>Click to reveal answer</summary>

Use **streaming** when:
- Building chat interfaces where users should see text as it's generated
- Long responses where waiting feels slow
- Real-time applications

Use **regular** (non-streaming) when:
- Processing responses programmatically
- Running batch jobs
- When you need the complete response before taking action

Streaming uses `client.messages.stream()` instead of `client.messages.create()`.
</details>
