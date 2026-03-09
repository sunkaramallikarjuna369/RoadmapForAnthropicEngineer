# 🧪 Quiz — API Keys And Setup

## Question 1
**Why should you never hardcode an API key in your Python source code?**

<details>
<summary>Click to reveal answer</summary>

If you hardcode a key in your code and push to GitHub (even a private repo), the key becomes part of git history forever. Even if you delete the line later, the key is still visible in `git log`. Bots continuously scan GitHub for exposed API keys and can steal them within minutes. Always use environment variables.
</details>

---

## Question 2
**What is the purpose of `.gitignore` in an AI project?**

<details>
<summary>Click to reveal answer</summary>

`.gitignore` tells git which files to ignore and never commit. Most importantly, you add `.env` (where your API key is stored) to `.gitignore`. This prevents accidentally committing your API keys when you run `git add .`. Add `.gitignore` BEFORE creating your `.env` file.
</details>

---

## Question 3
**What does this code do, and is it safe?**
```python
client = anthropic.Anthropic()
```

<details>
<summary>Click to reveal answer</summary>

This is **safe and correct**. When no `api_key` argument is passed, the Anthropic SDK automatically reads the `ANTHROPIC_API_KEY` environment variable. This is the recommended way to initialize the client — it keeps your key out of the code entirely.
</details>

---

## Question 4
**What should you do immediately if you accidentally commit an API key to a public GitHub repository?**

<details>
<summary>Click to reveal answer</summary>

1. **Immediately revoke the key** at console.anthropic.com → API Keys → Delete
2. Generate a new key
3. Update your .env file with the new key
4. Add .env to .gitignore if you haven't already

Do NOT waste time trying to scrub git history — assume the key is compromised the moment it's public. Bots scan GitHub constantly.
</details>

---

## Question 5
**What is the correct way to load a .env file in Python?**

<details>
<summary>Click to reveal answer</summary>

```python
from dotenv import load_dotenv
import os

load_dotenv()  # Reads .env file and loads into os.environ

api_key = os.environ["ANTHROPIC_API_KEY"]  # Now safely accessible
```

Install: `pip install python-dotenv`

The `.env` file should be in the same directory as your Python script and contain:
```
ANTHROPIC_API_KEY=sk-ant-your-key-here
```
</details>
