# 🧪 Quiz — Models And Pricing

## Question 1
**Why do output tokens cost more than input tokens?**

<details>
<summary>Click to reveal answer</summary>

Generating each output token requires running a forward pass through the entire neural network to predict the next token. Reading input tokens (prefilling) is more efficient computationally. For Claude 3.5 Sonnet, output costs $15/M vs $3/M for input — 5x more expensive.
</details>

---

## Question 2
**You run a chatbot with 10,000 requests/day averaging 400 input + 200 output tokens using Sonnet. What's the approximate monthly cost?**

<details>
<summary>Click to reveal answer</summary>

Monthly requests: 10,000 × 30 = 300,000

Input cost: 300,000 × 400 / 1,000,000 × $3 = $360
Output cost: 300,000 × 200 / 1,000,000 × $15 = $900
Total: **$1,260/month**

This shows why output tokens dominate costs — output was only 33% of volume but 71% of cost.
</details>

---

## Question 3
**What is the most impactful single change to reduce API costs for a chatbot?**

<details>
<summary>Click to reveal answer</summary>

**Set appropriate `max_tokens`** to limit output length. Since output costs 5x more than input, reducing average output from 500 to 200 tokens saves 60% on output costs. Also consider:
1. Downgrading to Haiku for simple tasks
2. Implementing prompt caching for repeated system prompts
3. Caching responses for common queries
</details>

---

## Question 4
**A company uses Opus for email classification (10,000/day). How much would they save switching to Haiku?**

<details>
<summary>Click to reveal answer</summary>

Haiku costs $0.25/M input + $1.25/M output.
Opus costs $15/M input + $75/M output.

That's 60x cheaper for input and 60x cheaper for output.

If Opus costs $3,000/month, Haiku would cost ~$50/month.
**Monthly savings: ~$2,950 (98% reduction)**

Email classification is a simple task — Haiku is perfect for it.
</details>

---

## Question 5
**What is prompt caching and how does it reduce costs?**

<details>
<summary>Click to reveal answer</summary>

Prompt caching (Anthropic beta feature) caches frequently repeated content (like long system prompts or documents) so you only pay full price once. Subsequent calls using the cached content cost about 90% less for that cached portion.

Example: If your system prompt is 10,000 tokens and you make 1,000 calls/day, prompt caching could save ~$27/day on Sonnet (without caching: 10K × 1000 × $3/M = $30/day; with caching: ~$3/day).
</details>
