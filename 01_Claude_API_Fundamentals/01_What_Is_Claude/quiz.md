# 🧪 Quiz — What Is Claude?

## Question 1
**Which Claude model should you use for real-time spam detection processing 100,000 emails per day?**

<details>
<summary>Click to reveal answer</summary>

**Claude 3 Haiku**

Haiku is the fastest and cheapest model — perfect for high-volume, simple classification tasks. Using Sonnet or Opus for spam detection would cost 10-60x more with no meaningful quality improvement for this task.
</details>

---

## Question 2
**What are the correct model ID strings for the three main Claude models?**

<details>
<summary>Click to reveal answer</summary>

- Haiku: `claude-3-haiku-20240307`
- Sonnet: `claude-3-5-sonnet-20241022`
- Opus: `claude-3-opus-20240229`

These exact strings are required. Common mistakes: using "claude-sonnet", "claude-3.5-sonnet", or forgetting the date suffix. The API will return an error for invalid model names.
</details>

---

## Question 3
**A startup has 3 use cases: customer FAQ bot (5,000 req/day), weekly strategic reports (5 req/day), and social media content (200 req/day). What model mix should they use?**

<details>
<summary>Click to reveal answer</summary>

- **FAQ bot**: Haiku — high volume, simple Q&A, needs to be fast and cheap
- **Strategic reports**: Opus — complex reasoning, low volume, quality critical
- **Social media content**: Sonnet — creative writing task, moderate volume

This targeted approach can be 80%+ cheaper than using Opus for everything.
</details>

---

## Question 4
**What is Anthropic's Constitutional AI and why does it matter?**

<details>
<summary>Click to reveal answer</summary>

Constitutional AI is Anthropic's training approach where Claude learned from a set of principles (a "constitution") about what makes responses helpful, harmless, and honest. Unlike models that rely solely on human labelers to judge outputs, Constitutional AI allows the model to critique and revise its own outputs based on principles. This makes Claude more consistent in refusing harmful requests and explaining its reasoning.
</details>

---

## Question 5
**If Claude 3 Haiku costs $0.25/M input tokens and you process 10 million tokens per day, what is your monthly input cost?**

<details>
<summary>Click to reveal answer</summary>

**$75.00/month**

Calculation:
- Daily: 10,000,000 tokens × ($0.25 / 1,000,000) = $2.50/day
- Monthly: $2.50 × 30 = $75.00/month

This highlights why model selection matters at scale — the same volume with Opus would cost $4,500/month (60x more).
</details>
