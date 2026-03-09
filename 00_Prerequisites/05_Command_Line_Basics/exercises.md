# 🏋️ Exercises — Command Line Basics

## Exercise 1: Navigation
Practice navigating the file system.

**Task:** Navigate to your home directory, create a project folder, and list its contents.

**Solution:**
```bash
cd ~
mkdir my-ai-workspace
cd my-ai-workspace
ls -la
pwd
```

---

## Exercise 2: Virtual Environment
Set up a virtual environment and install packages.

**Solution:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install anthropic python-dotenv
pip freeze > requirements.txt
cat requirements.txt
deactivate
```

---

## Exercise 3: Project Setup Script
Write a bash script that sets up a complete AI project.

**Solution:**
```bash
#!/bin/bash
PROJECT_NAME=${1:-my-ai-app}
mkdir -p $PROJECT_NAME/{src,tests,docs}
cd $PROJECT_NAME
python3 -m venv .venv
echo ".env" > .gitignore
echo "__pycache__/" >> .gitignore
echo ".venv/" >> .gitignore
echo "ANTHROPIC_API_KEY=your-key-here" > .env.example
echo "anthropic>=0.18.0" > requirements.txt
echo "# $PROJECT_NAME" > README.md
git init
git add .gitignore README.md requirements.txt .env.example
git commit -m "feat: initial project setup"
echo "Project $PROJECT_NAME created!"
```

---

## Exercise 4: File Search
Find all Python files in a directory.

**Solution:**
```python
import os

def find_python_files(directory="."):
    py_files = []
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if d not in {"__pycache__", ".venv", ".git"}]
        for f in files:
            if f.endswith(".py"):
                py_files.append(os.path.join(root, f))
    return py_files

for f in find_python_files("/tmp/my_claude_app"):
    print(f)
```

---

## Exercise 5: Environment Variable Manager
Create a tool to safely manage environment variables.

**Solution:**
```python
import os

def check_required_env_vars(required):
    """Check that all required environment variables are set."""
    missing = []
    for var in required:
        if not os.getenv(var):
            missing.append(var)
    if missing:
        print(f"Missing environment variables: {', '.join(missing)}")
        print("Create a .env file with these variables.")
        return False
    print("All required environment variables are set!")
    return True

check_required_env_vars(["ANTHROPIC_API_KEY", "HOME"])
```
