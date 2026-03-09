# 🧪 Quiz — What Is A Prompt?

## Question 1
**What are the 5 building blocks of an effective prompt?**

<details>
<summary>Click to reveal answer</summary>

1. **Role** — Who Claude should be ("You are a senior developer")
2. **Task** — What to do ("Review this code for bugs")
3. **Context** — Background info ("This is a production Flask API")
4. **Format** — Output structure ("Return as a numbered list")
5. **Constraints** — Rules ("Keep under 100 words, no jargon")

Not every prompt needs all 5, but the more you include, the better the output.
</details>

---

## Question 2
**Why does "Summarize this" produce worse results than a detailed prompt?**

<details>
<summary>Click to reveal answer</summary>

"Summarize this" gives Claude no guidance on: how long the summary should be, what to focus on, what format to use, who the audience is, or what level of detail is needed. Claude will guess, and its guess may not match your needs. A better prompt: "Summarize this article in 5 bullet points, focusing on actionable insights for product managers."
</details>

---

## Question 3
**What is the difference between a system prompt and a user prompt?**

<details>
<summary>Click to reveal answer</summary>

- **System prompt**: Persistent instructions that apply to the entire conversation. Sets Claude's persona, rules, and behavior. Goes in the `system` parameter.
- **User prompt**: The specific message/question in each turn. Goes in the `messages` array.

Example: System = "You are a Python tutor. Be concise." User = "What is a decorator?"
</details>

---

## Question 4
**Give an example of contradictory prompt instructions.**

<details>
<summary>Click to reveal answer</summary>

"Be brief. Give me a detailed explanation with lots of examples and edge cases."

The word "brief" conflicts with "detailed with lots of examples." Claude will try to satisfy both and satisfy neither. Fix: choose one — "Give a concise explanation with one example" OR "Give a detailed explanation with 3 examples."
</details>

---

## Question 5
**How does prompt specificity affect Claude's response?**

<details>
<summary>Click to reveal answer</summary>

More specific prompts **narrow down the space of possible responses**, making output more predictable, useful, and relevant. Vague prompts force Claude to guess your intent, leading to generic responses.

Example: "Tell me about Python" → generic overview. "Explain Python list comprehensions with a filtering example for data processing" → exactly what you need.
</details>
