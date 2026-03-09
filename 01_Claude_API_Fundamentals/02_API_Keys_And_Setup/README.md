# 🔑 API Keys And Setup

## 🎯 What You Will Learn
- What an API key is and why it's like a password
- How to create an Anthropic account and get your API key
- How to store API keys safely using environment variables
- Why hardcoding keys is dangerous and how .gitignore protects you

## ⏱️ Time Required
25 minutes

## 📋 Prerequisites
- [What Is Claude](../01_What_Is_Claude/README.md)

---

## 🧠 The Concept (Plain English First)

An API key is your **personal password** to use Claude. When you make an API call, the key tells Anthropic: "This request belongs to the account of [your name], and they have agreed to pay for it."

**Analogy:** Think of an API key like a hotel room keycard. The hotel (Anthropic) gives you a card (API key) that unlocks the door (API access). If someone steals your keycard, they can use your room (and run up your bill). That's why you never share it publicly.

**The golden rule: Your API key NEVER goes in your code.** It lives in an environment variable.

---

## 🔍 How It Actually Works (Under the Hood)

1. You create an Anthropic account at console.anthropic.com
2. You generate an API key (it starts with `sk-ant-`)
3. Your Python code reads the key from the environment, NOT from code
4. Every API call includes the key in an HTTP header: `x-api-key: sk-ant-...`
5. Anthropic's servers validate the key and charge your account

---

## 💻 Your First Example

```python
import anthropic
import os

# ✅ CORRECT: Read key from environment variable
client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

# The client automatically reads ANTHROPIC_API_KEY if you set it
# So this also works:
client = anthropic.Anthropic()  # Reads from env automatically

message = client.messages.create(
    model="claude-3-5-sonnet-20241022",
    max_tokens=256,
    messages=[{"role": "user", "content": "Hello!"}]
)
print(message.content[0].text)
```

---

## 🏗️ Real-World Example: Secure Project Setup

```
project/
├── .env                 ← Your API key lives here (NEVER commit this)
├── .gitignore           ← Tells git to ignore .env
├── main.py              ← Your application code
└── requirements.txt     ← Dependencies
```

**.env file:**
```
ANTHROPIC_API_KEY=sk-ant-your-actual-key-here
```

**.gitignore file:**
```
.env
*.pyc
__pycache__/
```

**main.py:**
```python
from dotenv import load_dotenv
import anthropic
import os

load_dotenv()  # Loads .env file into environment

client = anthropic.Anthropic()  # Reads ANTHROPIC_API_KEY automatically
```

---

## ⚠️ Common Mistakes Beginners Make

**Mistake 1: Hardcoding the API key**
```python
# ❌ NEVER do this — key exposed in code history forever
client = anthropic.Anthropic(api_key="sk-ant-api03-abc123...")

# ✅ Always use environment variables
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
```

**Mistake 2: Committing .env to git**
```bash
# ❌ Dangerous — key now in git history
git add .env
git commit -m "add config"

# ✅ Add .env to .gitignore BEFORE creating it
echo ".env" >> .gitignore
git add .gitignore
```

**Mistake 3: Not handling missing keys gracefully**
```python
# ❌ Will crash with confusing error if key is missing
client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

# ✅ Provide clear error message
api_key = os.environ.get("ANTHROPIC_API_KEY")
if not api_key:
    raise ValueError("ANTHROPIC_API_KEY environment variable not set. "
                     "Run: export ANTHROPIC_API_KEY='your-key'")
client = anthropic.Anthropic(api_key=api_key)
```

---

## 🧪 Try It Yourself
1. Go to [console.anthropic.com](https://console.anthropic.com) → Sign up
2. Navigate to Settings → API Keys → Create Key
3. Copy the key (you only see it once!)
4. Create a `.env` file: `echo "ANTHROPIC_API_KEY=sk-ant-..." > .env`
5. Install dotenv: `pip install python-dotenv`
6. Test your setup with the example code above

---

## ✅ Key Takeaways
- API keys start with `sk-ant-` — never commit them to git
- Always use environment variables or `.env` files
- Add `.env` to `.gitignore` before creating it
- The Anthropic SDK reads `ANTHROPIC_API_KEY` automatically from environment
- If you accidentally commit a key, revoke it immediately and generate a new one

---

## ➡️ Next Steps
[03 — First API Call](../03_First_API_Call/README.md)
