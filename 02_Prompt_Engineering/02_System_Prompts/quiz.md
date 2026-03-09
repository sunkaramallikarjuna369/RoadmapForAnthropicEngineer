# 🧪 Quiz — System Prompts

## Question 1
**Where does the system prompt go in a Claude API call?**

<details>
<summary>Click to reveal answer</summary>

In the **`system` parameter**, separate from the `messages` array. Example:
```python
client.messages.create(
    system="You are a Python tutor.",    # System prompt here
    messages=[{"role": "user", "content": "What is a list?"}]  # User messages here
)
```
</details>

---

## Question 2
**What's the difference between putting instructions in the system prompt vs the user message?**

<details>
<summary>Click to reveal answer</summary>

- **System prompt**: Persists across the entire conversation. Sets overall persona, rules, and tone. Every response follows these instructions.
- **User message**: Specific to one turn. Changes each time.

Put persistent rules in system; put task-specific instructions in user messages.
</details>

---

## Question 3
**What are the key components of a good system prompt?**

<details>
<summary>Click to reveal answer</summary>

1. **Persona** — "You are [role]"
2. **Rules** — Numbered list of behaviors (3-5 rules)
3. **Tone** — Communication style (friendly, formal, concise)
4. **Format** — Output requirements (if consistent)
5. **Forbidden actions** — What NOT to do
</details>

---

## Question 4
**Why should you avoid putting system-level instructions in user messages?**

<details>
<summary>Click to reveal answer</summary>

1. System prompts are processed differently by the model (higher priority)
2. User messages get repeated in conversation history, wasting tokens
3. System-level rules should be persistent, not per-turn
4. Mixing instructions with questions confuses the model
</details>

---

## Question 5
**How do you test if a system prompt is effective?**

<details>
<summary>Click to reveal answer</summary>

1. **A/B test**: Send the same user message with different system prompts and compare
2. **Edge case testing**: Try inputs that should trigger specific rules
3. **Adversarial testing**: Try to make Claude break its rules
4. **Consistency check**: Send the same question 5 times — responses should be consistent
5. **Measure**: Track response length, format compliance, and user satisfaction
</details>
