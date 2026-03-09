# 💻 Command Line Basics

## 🎯 What You Will Learn
- How to navigate the terminal like a pro
- Essential commands every AI engineer uses daily
- How to set up Python virtual environments

## ⏱️ Time Required
45 minutes

## 📋 Prerequisites
- [Git and GitHub](../04_Git_And_GitHub/)

---

## 🧠 The Concept (Plain English First)

The command line (terminal) is like **a direct line to your computer's brain**. While clicking through folders in Finder or File Explorer is like giving directions by pointing, the terminal lets you type exact instructions. It is faster, more powerful, and essential for AI development.

Every AI tool — Claude Code, pip, git, docker — runs in the terminal. Getting comfortable here is like learning to drive on a highway: scary at first, but essential for getting anywhere efficiently.

Think of GUI (graphical interface) as talking to someone through an interpreter, and the terminal as speaking to them directly. Faster, more precise, and more powerful.

---

## 🔍 How It Actually Works (Under the Hood)

```
You type a command
       ↓
Terminal (Shell) interprets it
       ↓
Operating System executes it
       ↓
Result displayed in terminal
```

### Essential Commands:
| Command | What It Does | Example |
|---------|-------------|---------|
| `cd` | Change directory | `cd my-project` |
| `ls` / `dir` | List files | `ls -la` |
| `mkdir` | Create directory | `mkdir my-app` |
| `cat` | View file contents | `cat README.md` |
| `touch` | Create empty file | `touch main.py` |
| `rm` | Delete file | `rm old_file.py` |
| `pip install` | Install Python package | `pip install anthropic` |
| `python` | Run Python | `python main.py` |

---

## 💻 Your First Example

```python
"""
Command Line Basics — Demonstration Script
This shows the Python equivalents of common terminal commands.

Run this file: python example.py
"""

import os
import sys
import subprocess


def show_system_info():
    """Display system information (like running multiple terminal commands)."""
    print("=== System Information ===")
    print(f"  Python version: {sys.version.split()[0]}")
    print(f"  Current directory: {os.getcwd()}")
    print(f"  Home directory: {os.path.expanduser('~')}")
    print(f"  OS: {sys.platform}")
    print()


def list_directory(path="."):
    """List files in a directory (like running ls or dir)."""
    print(f"=== Files in {os.path.abspath(path)} ===")
    try:
        entries = sorted(os.listdir(path))
        for entry in entries:
            full_path = os.path.join(path, entry)
            if os.path.isdir(full_path):
                print(f"  📁 {entry}/")
            else:
                size = os.path.getsize(full_path)
                print(f"  📄 {entry} ({size} bytes)")
    except PermissionError:
        print("  Permission denied")
    print()


def setup_virtual_environment(project_dir="/tmp/test_ai_project"):
    """
    Demonstrate virtual environment setup.
    Virtual environments are like clean rooms for each project —
    packages installed in one do not affect others.
    """
    print("=== Virtual Environment Setup Guide ===")
    print(f"  Project: {project_dir}")
    print()
    print("  Commands to run in your terminal:")
    print(f"    1. mkdir -p {project_dir}")
    print(f"    2. cd {project_dir}")
    print(f"    3. python -m venv .venv")
    print(f"    4. source .venv/bin/activate  (Mac/Linux)")
    print(f"       .venv\\Scripts\\activate   (Windows)")
    print(f"    5. pip install anthropic python-dotenv")
    print(f"    6. pip freeze > requirements.txt")
    print()
    print("  To deactivate: type 'deactivate'")
    print()


def check_ai_tools():
    """Check which AI development tools are installed."""
    print("=== AI Development Tools Check ===")
    tools = {
        "python3": "Python interpreter",
        "pip3": "Python package manager",
        "git": "Version control",
        "node": "Node.js (for Claude Code)",
        "npm": "Node package manager",
    }
    
    for tool, description in tools.items():
        try:
            result = subprocess.run(
                [tool, "--version"],
                capture_output=True, text=True, timeout=5
            )
            version = result.stdout.strip().split("\n")[0] if result.stdout else "found"
            print(f"  ✓ {tool}: {version} — {description}")
        except (FileNotFoundError, subprocess.TimeoutExpired):
            print(f"  ✗ {tool}: NOT FOUND — {description}")
    print()


# Run all demonstrations
show_system_info()
list_directory(".")
setup_virtual_environment()
check_ai_tools()

print("=" * 50)
print("All examples completed successfully!")
print("You are ready to move on to: 01_Claude_API_Fundamentals")
print("=" * 50)
```

---

## 🏗️ Real-World Example (Practical)

```python
import os
import subprocess


def create_ai_project(project_name):
    """
    Set up a complete AI project from scratch using Python.
    This mimics what you would type in the terminal.
    """
    base_dir = f"/tmp/{project_name}"
    
    # Create project structure
    dirs = [base_dir, f"{base_dir}/src", f"{base_dir}/tests", f"{base_dir}/docs"]
    for d in dirs:
        os.makedirs(d, exist_ok=True)
    
    # Create .gitignore
    with open(f"{base_dir}/.gitignore", "w") as f:
        f.write(".env\n__pycache__/\n.venv/\n*.pyc\n")
    
    # Create .env.example
    with open(f"{base_dir}/.env.example", "w") as f:
        f.write("ANTHROPIC_API_KEY=your-key-here\n")
    
    # Create requirements.txt
    with open(f"{base_dir}/requirements.txt", "w") as f:
        f.write("anthropic>=0.18.0\npython-dotenv>=1.0.0\n")
    
    # Create main.py
    with open(f"{base_dir}/main.py", "w") as f:
        f.write('''"""Main application entry point."""
import os
from dotenv import load_dotenv

load_dotenv()

def main():
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("Set ANTHROPIC_API_KEY in .env")
        return
    print("Ready to use Claude!")

if __name__ == "__main__":
    main()
''')
    
    # Create README
    with open(f"{base_dir}/README.md", "w") as f:
        f.write(f"# {project_name}\n\nAI project powered by Claude.\n")
    
    print(f"Project created at: {base_dir}")
    print("Files created:")
    for root, dirs_list, files in os.walk(base_dir):
        level = root.replace(base_dir, "").count(os.sep)
        indent = "  " * level
        print(f"  {indent}{os.path.basename(root)}/")
        for file in files:
            print(f"  {indent}  {file}")
    
    return base_dir


# Create the project
project_path = create_ai_project("my_claude_app")
```

---

## ⚠️ Common Mistakes Beginners Make

### Mistake 1: Installing Packages Globally
```bash
# ❌ WRONG — installs for entire system, causes conflicts
pip install anthropic

# ✅ RIGHT — use a virtual environment
python -m venv .venv
source .venv/bin/activate
pip install anthropic
```

### Mistake 2: Not Knowing Your Current Directory
```bash
# ❌ WRONG — running commands in wrong directory
python main.py  # "File not found" error

# ✅ RIGHT — always check where you are
pwd           # Print current directory
cd my-project # Navigate to correct directory
python main.py
```

### Mistake 3: Forgetting to Activate Virtual Environment
```bash
# ❌ WRONG — packages install globally
pip install anthropic

# ✅ RIGHT — activate venv first
source .venv/bin/activate  # You should see (.venv) in your prompt
pip install anthropic
```

---

## 🧪 Try It Yourself

1. Open your terminal
2. Create a new project: `mkdir ai-test && cd ai-test`
3. Set up a virtual environment: `python -m venv .venv && source .venv/bin/activate`
4. Install the Anthropic SDK: `pip install anthropic`
5. Verify: `python -c "import anthropic; print(anthropic.__version__)"`
6. Save dependencies: `pip freeze > requirements.txt`
7. Deactivate: `deactivate`

---

## ✅ Key Takeaways

- The terminal is your primary tool as an AI engineer
- Always use virtual environments for Python projects
- `cd`, `ls`, `mkdir`, `pip install`, `python` are your daily commands
- Check `pwd` to know where you are before running commands
- `pip freeze > requirements.txt` saves your dependencies for others

---

## ➡️ Next Steps
[What Is Claude →](../../01_Claude_API_Fundamentals/01_What_Is_Claude/)
