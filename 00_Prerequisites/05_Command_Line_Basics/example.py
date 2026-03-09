"""
Command Line Basics — Complete Working Example
================================================
Demonstrates terminal operations using Python.

Run this file: python example.py
"""

import os
import sys
import subprocess


# ============================================
# 1. SYSTEM INFORMATION
# ============================================

print("=== 1. System Information ===")
print(f"  Python: {sys.version.split()[0]}")
print(f"  Platform: {sys.platform}")
print(f"  Current dir: {os.getcwd()}")
print(f"  Home: {os.path.expanduser('~')}")
print()


# ============================================
# 2. DIRECTORY OPERATIONS
# ============================================

print("=== 2. Directory Operations ===")
test_dir = "/tmp/cli_demo_project"

# mkdir equivalent
os.makedirs(f"{test_dir}/src", exist_ok=True)
os.makedirs(f"{test_dir}/tests", exist_ok=True)
print(f"  Created: {test_dir}/src/ and tests/")

# touch equivalent — create files
for fname in ["main.py", "README.md", ".gitignore"]:
    filepath = os.path.join(test_dir, fname)
    with open(filepath, "w") as f:
        f.write(f"# {fname}\n")
    print(f"  Created: {fname}")

# ls equivalent
print(f"\n  Contents of {test_dir}:")
for entry in sorted(os.listdir(test_dir)):
    full = os.path.join(test_dir, entry)
    kind = "DIR " if os.path.isdir(full) else "FILE"
    print(f"    [{kind}] {entry}")
print()


# ============================================
# 3. VIRTUAL ENVIRONMENT GUIDE
# ============================================

print("=== 3. Virtual Environment Setup ===")
print("  Step-by-step commands:")
print("    python -m venv .venv")
print("    source .venv/bin/activate    # Mac/Linux")
print("    .venv\\Scripts\\activate       # Windows")
print("    pip install anthropic")
print("    pip freeze > requirements.txt")
print("    deactivate                   # When done")
print()


# ============================================
# 4. TOOL AVAILABILITY CHECK
# ============================================

print("=== 4. AI Development Tools ===")
tools = ["python3", "pip3", "git", "node", "npm"]

for tool in tools:
    try:
        result = subprocess.run(
            [tool, "--version"],
            capture_output=True, text=True, timeout=5
        )
        version = result.stdout.strip().split("\n")[0] if result.stdout else result.stderr.strip().split("\n")[0]
        status = "INSTALLED"
    except (FileNotFoundError, subprocess.TimeoutExpired):
        version = "not found"
        status = "MISSING"
    print(f"  [{status}] {tool}: {version}")
print()


# ============================================
# 5. PROJECT SETUP AUTOMATION
# ============================================

print("=== 5. Automated Project Setup ===")

def setup_project(name, path="/tmp"):
    """Create a complete AI project structure."""
    project_path = os.path.join(path, name)
    
    structure = {
        "": [".gitignore", ".env.example", "requirements.txt", "README.md", "main.py"],
        "src": ["__init__.py", "client.py"],
        "tests": ["__init__.py", "test_client.py"],
    }
    
    file_contents = {
        ".gitignore": ".env\n__pycache__/\n.venv/\n",
        ".env.example": "ANTHROPIC_API_KEY=your-key-here\n",
        "requirements.txt": "anthropic>=0.18.0\npython-dotenv>=1.0.0\n",
        "README.md": f"# {name}\n\nAI application powered by Claude.\n",
        "main.py": "from dotenv import load_dotenv\nload_dotenv()\nprint('Ready!')\n",
        "__init__.py": "",
        "client.py": "# Claude API client\n",
        "test_client.py": "# Tests for Claude API client\n",
    }
    
    for subdir, files in structure.items():
        dir_path = os.path.join(project_path, subdir) if subdir else project_path
        os.makedirs(dir_path, exist_ok=True)
        for fname in files:
            fpath = os.path.join(dir_path, fname)
            with open(fpath, "w") as f:
                f.write(file_contents.get(fname, ""))
    
    return project_path

project = setup_project("my_claude_app")
print(f"  Created project at: {project}")

# Show tree
for root, dirs, files in os.walk(project):
    level = root.replace(project, "").count(os.sep)
    indent = "  " * (level + 1)
    print(f"{indent}{os.path.basename(root)}/")
    for f in files:
        print(f"{indent}  {f}")
print()

print("=" * 50)
print("All examples completed successfully!")
print("You are ready for: 01_Claude_API_Fundamentals!")
print("=" * 50)
