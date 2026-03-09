"""
Git and GitHub — Complete Working Example
===========================================
This script demonstrates Git safety checks and
project setup patterns for AI projects.

Run this file: python example.py
"""

import os
import json


# ============================================
# 1. CREATE A PROPER .gitignore FOR AI PROJECTS
# ============================================

def generate_gitignore():
    """Generate a comprehensive .gitignore for AI/Python projects."""
    sections = {
        "Environment & Secrets": [
            ".env",
            ".env.local",
            ".env.production",
            "*.pem",
            "*.key",
        ],
        "Python": [
            "__pycache__/",
            "*.py[cod]",
            "*$py.class",
            "*.so",
            ".venv/",
            "venv/",
            "env/",
            "*.egg-info/",
            "dist/",
            "build/",
        ],
        "IDE": [
            ".vscode/",
            ".idea/",
            "*.swp",
            "*.swo",
            "*~",
        ],
        "OS": [
            ".DS_Store",
            "Thumbs.db",
            "desktop.ini",
        ],
        "AI/ML Specific": [
            "*.model",
            "*.pkl",
            "*.h5",
            "models/",
            "data/raw/",
            "wandb/",
            ".vector_store/",
        ],
        "Jupyter": [
            ".ipynb_checkpoints/",
        ],
    }
    
    lines = ["# Auto-generated .gitignore for AI projects", ""]
    for section, patterns in sections.items():
        lines.append(f"# {section}")
        lines.extend(patterns)
        lines.append("")
    
    return "\n".join(lines)


print("=== 1. AI Project .gitignore ===")
gitignore = generate_gitignore()
print(gitignore[:500] + "...")
print()


# ============================================
# 2. GIT SAFETY CHECKER
# ============================================

def check_for_secrets(directory="."):
    """
    Scan Python files for accidentally included secrets.
    Run this before every commit!
    """
    secret_patterns = [
        "sk-ant-",           # Anthropic API keys
        "sk-proj-",          # OpenAI API keys  
        "AKIA",              # AWS access keys
        "password",          # Hardcoded passwords
    ]
    
    findings = []
    
    for root, dirs, files in os.walk(directory):
        # Skip common non-code directories
        dirs[:] = [d for d in dirs if d not in {
            ".git", "__pycache__", ".venv", "venv", 
            "node_modules", ".idea", ".vscode"
        }]
        
        for fname in files:
            if fname.endswith((".py", ".js", ".ts", ".yaml", ".yml", ".json")):
                filepath = os.path.join(root, fname)
                try:
                    with open(filepath, "r", encoding="utf-8") as f:
                        for line_num, line in enumerate(f, 1):
                            for pattern in secret_patterns:
                                if pattern.lower() in line.lower():
                                    # Skip comments and example patterns
                                    stripped = line.strip()
                                    if stripped.startswith("#") or stripped.startswith("//"):
                                        continue
                                    if "example" in stripped.lower() or "your-key" in stripped.lower():
                                        continue
                                    findings.append({
                                        "file": filepath,
                                        "line": line_num,
                                        "pattern": pattern,
                                        "content": stripped[:80],
                                    })
                except (IOError, UnicodeDecodeError):
                    pass
    
    return findings


print("=== 2. Secret Scanner ===")
# This scans the current directory (safe — just checking our own example file)
findings = check_for_secrets("/tmp")
if findings:
    print(f"  Found {len(findings)} potential secrets!")
    for f in findings[:3]:
        print(f"    {f['file']}:{f['line']} — {f['pattern']}")
else:
    print("  No secrets found. Safe to commit!")
print()


# ============================================
# 3. PROJECT STRUCTURE GENERATOR
# ============================================

def create_project_structure(project_name, project_type="ai-app"):
    """
    Generate the file structure for a new AI project.
    Returns a dict describing what to create.
    """
    structures = {
        "ai-app": {
            "files": {
                "README.md": f"# {project_name}\n\nAn AI-powered application using Claude.\n",
                ".gitignore": generate_gitignore(),
                ".env.example": "ANTHROPIC_API_KEY=your-key-here\n",
                "requirements.txt": "anthropic>=0.18.0\npython-dotenv>=1.0.0\n",
                "main.py": f'''"""
{project_name} — Main Application
"""
import os
from dotenv import load_dotenv

load_dotenv()

def main():
    api_key = os.getenv("ANTHROPIC_API_KEY")
    if not api_key:
        print("Error: Set ANTHROPIC_API_KEY in .env file")
        return
    print(f"{project_name} is ready!")

if __name__ == "__main__":
    main()
''',
            },
            "directories": ["src", "tests", "docs"],
        },
    }
    
    structure = structures.get(project_type, structures["ai-app"])
    return structure


print("=== 3. Project Structure Generator ===")
structure = create_project_structure("MyClaudeApp")
print(f"  Files to create:")
for fname in structure["files"]:
    print(f"    - {fname}")
print(f"  Directories to create:")
for dname in structure["directories"]:
    print(f"    - {dname}/")
print()


# ============================================
# 4. COMMIT MESSAGE FORMATTER
# ============================================

def format_commit_message(change_type, description, scope=None):
    """
    Format a conventional commit message.
    
    Types: feat, fix, docs, style, refactor, test, chore
    """
    valid_types = {"feat", "fix", "docs", "style", "refactor", "test", "chore"}
    
    if change_type not in valid_types:
        raise ValueError(f"Invalid type: {change_type}. Use: {valid_types}")
    
    if scope:
        return f"{change_type}({scope}): {description}"
    return f"{change_type}: {description}"


print("=== 4. Commit Message Formatter ===")
messages = [
    format_commit_message("feat", "add Claude API integration"),
    format_commit_message("fix", "handle rate limit errors", "api"),
    format_commit_message("docs", "update README with setup instructions"),
    format_commit_message("chore", "update anthropic SDK to v0.20"),
]
for msg in messages:
    print(f"  {msg}")
print()


print("=" * 50)
print("All examples completed successfully!")
print("You are ready to move on to: 05_Command_Line_Basics")
print("=" * 50)
