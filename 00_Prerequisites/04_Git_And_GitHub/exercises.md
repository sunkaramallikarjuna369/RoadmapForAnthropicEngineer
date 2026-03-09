# 🏋️ Exercises — Git and GitHub

## Exercise 1: Initialize a Repository
Set up a new Git repository with proper AI project structure.

**Task:** Create a new directory, initialize git, create .gitignore and README.md, make first commit.

**Solution:**
```bash
mkdir my-ai-project
cd my-ai-project
git init
echo ".env\n__pycache__/\n.venv/" > .gitignore
echo "# My AI Project" > README.md
git add .gitignore README.md
git commit -m "feat: initial project setup"
```

---

## Exercise 2: Create a Safety Checker
Write a Python script that checks if .env is in .gitignore.

**Solution:**
```python
import os

def check_env_safety():
    if not os.path.exists(".gitignore"):
        return "DANGER: No .gitignore file!"
    with open(".gitignore") as f:
        if ".env" in f.read():
            return "SAFE: .env is in .gitignore"
    return "DANGER: .env not in .gitignore!"

print(check_env_safety())
```

---

## Exercise 3: Branch Workflow
Practice creating and merging branches.

**Solution:**
```bash
# Create a feature branch
git checkout -b feature/add-prompts

# Make changes
echo "prompts = [\"Hello\"]" > prompts.py
git add prompts.py
git commit -m "feat: add prompt templates"

# Switch back to main and merge
git checkout main
git merge feature/add-prompts
```

---

## Exercise 4: Commit Message Generator
Write a function that generates conventional commit messages.

**Solution:**
```python
def commit_msg(type_name, description, scope=None):
    valid = {"feat", "fix", "docs", "refactor", "test", "chore"}
    if type_name not in valid:
        raise ValueError(f"Use one of: {valid}")
    if scope:
        return f"{type_name}({scope}): {description}"
    return f"{type_name}: {description}"

print(commit_msg("feat", "add Claude integration"))
print(commit_msg("fix", "handle 429 errors", "api"))
```

---

## Exercise 5: .gitignore Generator
Create a function that generates a .gitignore for AI projects.

**Solution:**
```python
def generate_gitignore(extras=None):
    patterns = [".env", ".env.local", "__pycache__/", "*.pyc",
                ".venv/", "venv/", ".DS_Store", "*.model",
                ".ipynb_checkpoints/", ".vscode/", ".idea/"]
    if extras:
        patterns.extend(extras)
    return "\n".join(sorted(set(patterns)))

print(generate_gitignore(["data/raw/", "*.pkl"]))
```
