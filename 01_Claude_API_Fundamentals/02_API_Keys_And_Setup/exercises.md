# 🏋️ Exercises — API Keys And Setup

## Exercise 1: Safe Key Loading
Write a function that loads an API key from environment with a helpful error message.

**Solution:**
```python
import os

def load_api_key(env_var="ANTHROPIC_API_KEY"):
    key = os.environ.get(env_var)
    if not key:
        raise EnvironmentError(
            f"Missing {env_var}. Set it with:\n"
            f"  export {env_var}=sk-ant-your-key"
        )
    if not key.startswith("sk-ant-"):
        raise ValueError(f"Invalid key format — should start with sk-ant-")
    return key

try:
    key = load_api_key()
    print(f"Key loaded: {key[:12]}...")
except EnvironmentError as e:
    print(f"Setup error: {e}")
```

---

## Exercise 2: Generate Project Setup Files
Create a function that generates .env.example and .gitignore for a new project.

**Solution:**
```python
import os

def setup_project(project_dir="."):
    # Create .gitignore
    gitignore = ".env\n.env.*\n__pycache__/\nvenv/\n*.pyc\n"
    with open(os.path.join(project_dir, ".gitignore"), "w") as f:
        f.write(gitignore)
    
    # Create .env.example (not .env — never commit actual keys)
    env_example = "ANTHROPIC_API_KEY=sk-ant-your-key-here\n"
    with open(os.path.join(project_dir, ".env.example"), "w") as f:
        f.write(env_example)
    
    print(f"Project setup complete in {project_dir}")
    print("Next: copy .env.example to .env and add your real key")

setup_project(".")
```

---

## Exercise 3: Key Security Scanner
Build a scanner that detects hardcoded API keys in Python files.

**Solution:**
```python
import os
import re

def scan_for_hardcoded_keys(directory="."):
    pattern = re.compile(r'sk-ant-[A-Za-z0-9_-]{10,}')
    issues = []
    
    for root, dirs, files in os.walk(directory):
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "venv"]
        for fname in files:
            if fname.endswith(".py"):
                path = os.path.join(root, fname)
                with open(path, encoding="utf-8", errors="ignore") as f:
                    for i, line in enumerate(f, 1):
                        if pattern.search(line):
                            issues.append(f"{path}:{i} — potential hardcoded key")
    
    if issues:
        print(f"⚠️ Found {len(issues)} potential issues:")
        for issue in issues:
            print(f"  {issue}")
    else:
        print("✅ No hardcoded keys detected")
    return issues

scan_for_hardcoded_keys(".")
```

---

## Exercise 4: Environment Variable Manager
Build a utility to read from .env file manually (without python-dotenv).

**Solution:**
```python
def load_dotenv_manual(filepath=".env"):
    """Load .env file into os.environ without external packages."""
    import os
    if not os.path.exists(filepath):
        print(f"No {filepath} file found")
        return {}
    
    loaded = {}
    with open(filepath, encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            # Skip comments and empty lines
            if not line or line.startswith("#"):
                continue
            if "=" in line:
                key, _, value = line.partition("=")
                key = key.strip()
                value = value.strip().strip('"').strip("'")
                os.environ[key] = value
                loaded[key] = f"{value[:5]}..." if len(value) > 5 else value
    
    print(f"Loaded {len(loaded)} environment variables from {filepath}")
    return loaded

loaded = load_dotenv_manual(".env.example")
for key, masked_val in loaded.items():
    print(f"  {key}={masked_val}")
```

---

## Exercise 5: Setup Verification Script
Write a complete setup checker that verifies all requirements are met.

**Solution:**
```python
import os, sys

def verify_setup():
    checks = {}
    
    # Python version check
    checks["Python 3.8+"] = sys.version_info >= (3, 8)
    
    # anthropic package
    try:
        import anthropic
        checks["anthropic package"] = True
    except ImportError:
        checks["anthropic package"] = False
    
    # API key in environment
    key = os.environ.get("ANTHROPIC_API_KEY", "")
    checks["API key set"] = bool(key and key.startswith("sk-ant-"))
    
    # .gitignore exists and covers .env
    if os.path.exists(".gitignore"):
        with open(".gitignore") as f:
            checks[".gitignore covers .env"] = ".env" in f.read()
    else:
        checks[".gitignore covers .env"] = False
    
    # Print report
    print("Setup Verification:")
    all_ok = True
    for check, ok in checks.items():
        icon = "✅" if ok else "❌"
        print(f"  {icon} {check}")
        all_ok = all_ok and ok
    
    if all_ok:
        print("\n🎉 Ready to go!")
    else:
        print("\n⚠️ Fix issues above before proceeding")
    
    return all_ok

verify_setup()
```
