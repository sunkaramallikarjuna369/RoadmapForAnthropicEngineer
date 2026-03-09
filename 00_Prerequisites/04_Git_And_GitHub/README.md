# 🔀 Git and GitHub

## 🎯 What You Will Learn
- What Git is and why every developer uses it
- Essential Git commands: init, add, commit, push, pull, clone, branch
- How to use GitHub to share and collaborate on AI projects

## ⏱️ Time Required
60 minutes

## 📋 Prerequisites
- [JSON and Data Formats](../03_JSON_And_Data_Formats/)

---

## 🧠 The Concept (Plain English First)

Git is like **a save button for code that remembers every version**. Imagine writing an essay and being able to go back to any previous draft — that is Git. It tracks every change you make, who made it, and when.

GitHub is like **Google Drive for code**. It stores your Git repositories online so you can access them from anywhere, share them with others, and collaborate on projects together.

For AI engineering, Git is essential because you will be constantly experimenting with different prompts, model configurations, and code. Git lets you try things, and if they break, go back to what worked.

---

## 🔍 How It Actually Works (Under the Hood)

```
Working Directory     Staging Area     Local Repository     Remote (GitHub)
      |                   |                  |                    |
      |  git add          |                  |                    |
      |  ───────────>     |                  |                    |
      |                   |  git commit      |                    |
      |                   |  ──────────>     |                    |
      |                   |                  |  git push          |
      |                   |                  |  ───────────>      |
      |                   |                  |                    |
      |                   |  git pull        |                    |
      |                   |  <──────────────────────────────      |
```

### Essential Git Commands:
| Command | What It Does | Analogy |
|---------|-------------|---------|
| `git init` | Start tracking a project | "Start a new journal" |
| `git add file.py` | Stage changes for commit | "Put the letter in the envelope" |
| `git commit -m "msg"` | Save a snapshot | "Seal and stamp the envelope" |
| `git push` | Upload to GitHub | "Mail the envelope" |
| `git pull` | Download latest changes | "Check the mailbox" |
| `git clone url` | Copy a repository | "Photocopy someone else's journal" |
| `git branch name` | Create a branch | "Start a side notebook" |
| `git status` | See what changed | "Check what's unsaved" |

---

## 💻 Your First Example

```python
"""
This script demonstrates the Git commands you will use daily.
Run these commands in your terminal, not as a Python script.
"""

# The commands below are meant to be run in your terminal:

# Step 1: Create a new project
# mkdir my-ai-project
# cd my-ai-project
# git init

# Step 2: Create your first file
# echo "# My AI Project" > README.md

# Step 3: Stage and commit
# git add README.md
# git commit -m "Initial commit: add README"

# Step 4: Create a .gitignore (CRITICAL for AI projects)
gitignore_content = """
# Environment variables (API keys!)
.env
.env.local

# Python
__pycache__/
*.pyc
.venv/
venv/

# IDE
.vscode/
.idea/

# OS
.DS_Store
Thumbs.db

# Jupyter
.ipynb_checkpoints/
"""

# Step 5: Create .env for API keys (never committed!)
env_content = """
ANTHROPIC_API_KEY=your-key-here
"""

print("=== .gitignore content ===")
print(gitignore_content)

print("=== .env content (never commit this!) ===")
print(env_content)

print("=== Git workflow for AI projects ===")
print("1. git add specific_file.py    (never use git add .)")
print("2. git commit -m 'feat: add prompt template'")
print("3. git push origin main")
print("4. Always check: git status before committing")
print("5. Always check: .gitignore includes .env")
```

---

## 🏗️ Real-World Example (Practical)

```python
import os
import subprocess


def check_git_safety():
    """
    Check your Git repository for common AI project safety issues.
    Run this before every commit to avoid leaking API keys.
    """
    issues = []
    
    # Check if .gitignore exists
    if not os.path.exists(".gitignore"):
        issues.append("WARNING: No .gitignore file found! Create one immediately.")
    else:
        with open(".gitignore", "r") as f:
            gitignore = f.read()
        if ".env" not in gitignore:
            issues.append("CRITICAL: .env is not in .gitignore! API keys may be exposed!")
    
    # Check if .env exists and is tracked
    if os.path.exists(".env"):
        try:
            result = subprocess.run(
                ["git", "ls-files", ".env"],
                capture_output=True, text=True
            )
            if result.stdout.strip():
                issues.append("CRITICAL: .env is tracked by Git! Remove it with: git rm --cached .env")
        except FileNotFoundError:
            pass  # Git not installed
    
    # Check for hardcoded API keys in Python files
    for root, dirs, files in os.walk("."):
        dirs[:] = [d for d in dirs if d not in {".git", "__pycache__", ".venv", "venv", "node_modules"}]
        for fname in files:
            if fname.endswith(".py"):
                filepath = os.path.join(root, fname)
                try:
                    with open(filepath, "r") as f:
                        content = f.read()
                    if "sk-ant-" in content:
                        issues.append(f"CRITICAL: Possible API key found in {filepath}!")
                except (IOError, UnicodeDecodeError):
                    pass
    
    if issues:
        print("Git Safety Check - ISSUES FOUND:")
        for issue in issues:
            print(f"  - {issue}")
    else:
        print("Git Safety Check - All clear! Safe to commit.")
    
    return len(issues) == 0


# Run the check
print("Running Git safety check...")
check_git_safety()
```

---

## ⚠️ Common Mistakes Beginners Make

### Mistake 1: Committing API Keys
```python
# ❌ WRONG — API key in code, committed to Git
api_key = "sk-ant-abc123-your-real-key"

# ✅ RIGHT — API key in .env file (which is in .gitignore)
import os
api_key = os.getenv("ANTHROPIC_API_KEY")
```

### Mistake 2: Using `git add .` blindly
```bash
# ❌ WRONG — adds everything, including secrets
git add .

# ✅ RIGHT — add specific files you want to commit
git add main.py utils.py README.md
```

### Mistake 3: Not using .gitignore
```bash
# ❌ WRONG — no .gitignore, .env gets committed
git add .
git commit -m "add project"  # .env is now in Git history forever!

# ✅ RIGHT — create .gitignore FIRST
echo ".env" >> .gitignore
git add .gitignore
git commit -m "add gitignore"
```

---

## 🧪 Try It Yourself

1. Create a new directory called `my-ai-project`
2. Initialize a Git repository: `git init`
3. Create a `.gitignore` file that excludes `.env`, `__pycache__/`, and `.venv/`
4. Create a `README.md` with your project name
5. Create a `.env` file with `ANTHROPIC_API_KEY=test-key`
6. Run `git status` — verify `.env` is NOT listed
7. Stage and commit: `git add .gitignore README.md && git commit -m "Initial commit"`
8. Verify with `git log`

---

## ✅ Key Takeaways

- Git tracks every version of your code — you can always go back
- GitHub stores your code online for sharing and collaboration
- NEVER commit API keys — use `.env` files and `.gitignore`
- Use `git add specific_file.py` not `git add .`
- Always run `git status` before committing to verify what is included

---

## ➡️ Next Steps
[Command Line Basics →](../05_Command_Line_Basics/)
