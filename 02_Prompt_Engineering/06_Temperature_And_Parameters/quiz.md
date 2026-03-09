# 🧪 Quiz — 🌡️ Temperature And Parameters

## Question 1
**What is the core idea behind this technique?**

<details>
<summary>Click to reveal answer</summary>

Temperature controls how creative vs precise Claude's responses are. Temperature 0 = consistent and deterministic. Temperature 1 = creative and varied. Most production apps use 0-0.3.
</details>

---

## Question 2
**When should you use this technique?**

<details>
<summary>Click to reveal answer</summary>

Use this technique when you need more structured, consistent, or accurate outputs from Claude. It's particularly effective for tasks where the default (zero-shot, unstructured) approach gives inconsistent or low-quality results.
</details>

---

## Question 3
**What real-world analogy describes this technique?**

<details>
<summary>Click to reveal answer</summary>

Temperature 0 = accountant (same answer every time). Temperature 1 = poet (different beautiful verse each time).
</details>

---

## Question 4
**What's a common mistake when using this technique?**

<details>
<summary>Click to reveal answer</summary>

A common mistake is: # Temperature 1 for data extraction (inconsistent results!)
client.messages.crea

The correct approach is: # Temperature 0 for data extraction (consistent results)
client.messages.create(
</details>

---

## Question 5
**How does this technique improve Claude's output quality?**

<details>
<summary>Click to reveal answer</summary>

By providing more structure and constraint to the prompt, this technique narrows the space of possible responses. Claude can then focus on generating the most relevant, accurate, and well-formatted output rather than guessing at the user's intent and desired format.
</details>
