#!/usr/bin/env python3
"""
API Keys And Setup — Secure Configuration Management
Best practices for storing and using Anthropic API keys.
"""

import os
import sys
import subprocess


# ─── Section 1: Key Validation ──────────────────────────────────────────────

def validate_api_key(key: str) -> dict:
    """
    Validate the format of an Anthropic API key.
    Does NOT make any API calls — purely format validation.
    
    Args:
        key: The API key string to validate
        
    Returns:
        Dictionary with validation result and details
    """
    if not key:
        return {"valid": False, "reason": "Key is empty"}
    
    if not key.startswith("sk-ant-"):
        return {"valid": False, "reason": "Key must start with sk-ant-"}
    
    if len(key) < 40:
        return {"valid": False, "reason": "Key too short — may be truncated"}
    
    if " " in key:
        return {"valid": False, "reason": "Key contains spaces — copy error?"}
    
    return {"valid": True, "reason": "Format looks correct", "prefix": key[:12] + "..."}


def load_api_key(env_var: str = "ANTHROPIC_API_KEY") -> str:
    """
    Load API key from environment variable with helpful error messages.
    
    Args:
        env_var: Environment variable name (default: ANTHROPIC_API_KEY)
        
    Returns:
        The API key string
        
    Raises:
        ValueError: If key is not set or invalid format
    """
    key = os.environ.get(env_var)
    
    if not key:
        raise ValueError(
            f"\n❌ Environment variable {env_var} is not set.\n"
            f"\nTo fix this, run one of:\n"
            f"  export {env_var}=sk-ant-your-key-here   (Linux/Mac)\n"
            f"  set {env_var}=sk-ant-your-key-here      (Windows CMD)\n"
            f"  $env:{env_var}=sk-ant-your-key-here     (PowerShell)\n"
            f"\nOr create a .env file with:\n"
            f"  {env_var}=sk-ant-your-key-here\n"
        )
    
    validation = validate_api_key(key)
    if not validation["valid"]:
        raise ValueError(f"\n❌ Invalid API key format: {validation['reason']}")
    
    return key


# ─── Section 2: Environment Setup Guide ─────────────────────────────────────

def generate_env_file(output_path: str = ".env.example") -> str:
    """
    Generate an example .env file template.
    
    Args:
        output_path: Where to write the file
        
    Returns:
        The file content
    """
    content = """# Anthropic API Configuration
# Copy this file to .env and fill in your actual values
# NEVER commit .env to git!

ANTHROPIC_API_KEY=sk-ant-your-key-here

# Optional: Override default model
ANTHROPIC_DEFAULT_MODEL=claude-3-5-sonnet-20241022

# Optional: Set max tokens default
ANTHROPIC_MAX_TOKENS=1024
"""
    with open(output_path, "w") as f:
        f.write(content)
    
    print(f"✅ Created {output_path}")
    return content


def generate_gitignore(output_path: str = ".gitignore") -> str:
    """
    Generate a .gitignore file that protects sensitive files.
    
    Args:
        output_path: Where to write the file
        
    Returns:
        The file content
    """
    content = """# Environment and secrets — NEVER commit these
.env
.env.local
.env.*.local
*.env

# API keys or credential files
credentials.json
secrets.json
*.pem
*.key

# Python
__pycache__/
*.py[cod]
*$py.class
*.egg-info/
dist/
build/
.venv/
venv/
env/

# IDE files
.vscode/settings.json
.idea/

# Test outputs
*.log
output/
"""
    with open(output_path, "w") as f:
        f.write(content)
    
    print(f"✅ Created {output_path}")
    return content


# ─── Section 3: Security Scanner ─────────────────────────────────────────────

def scan_for_hardcoded_keys(directory: str = ".") -> list:
    """
    Scan Python files for potentially hardcoded API keys.
    
    Args:
        directory: Directory to scan
        
    Returns:
        List of suspicious findings with file and line number
    """
    import re
    
    suspicious_patterns = [
        r'sk-ant-[A-Za-z0-9_-]{20,}',  # Anthropic key pattern
        r'api_key\s*=\s*["']sk-',       # Direct assignment
        r'ANTHROPIC_API_KEY\s*=\s*["']sk-',  # Hardcoded env override
    ]
    
    findings = []
    
    for root, dirs, files in os.walk(directory):
        # Skip hidden directories and venv
        dirs[:] = [d for d in dirs if not d.startswith(".") and d != "venv" and d != "__pycache__"]
        
        for filename in files:
            if not filename.endswith(".py"):
                continue
            
            filepath = os.path.join(root, filename)
            try:
                with open(filepath, "r", encoding="utf-8") as f:
                    for line_num, line in enumerate(f, 1):
                        for pattern in suspicious_patterns:
                            if re.search(pattern, line):
                                findings.append({
                                    "file": filepath,
                                    "line": line_num,
                                    "content": line.strip()[:80],
                                    "severity": "HIGH",
                                })
            except (UnicodeDecodeError, PermissionError):
                continue
    
    return findings


# ─── Section 4: Setup Verification ───────────────────────────────────────────

def verify_setup() -> dict:
    """
    Verify the complete development environment setup.
    
    Returns:
        Dictionary with status of each component
    """
    results = {}
    
    # Check Python version
    python_version = sys.version_info
    results["python"] = {
        "ok": python_version >= (3, 8),
        "version": f"{python_version.major}.{python_version.minor}.{python_version.micro}",
        "required": "3.8+",
    }
    
    # Check anthropic package
    try:
        import anthropic
        results["anthropic_package"] = {
            "ok": True,
            "version": anthropic.__version__,
        }
    except ImportError:
        results["anthropic_package"] = {
            "ok": False,
            "error": "Not installed. Run: pip install anthropic",
        }
    
    # Check python-dotenv
    try:
        import dotenv
        results["python_dotenv"] = {"ok": True}
    except ImportError:
        results["python_dotenv"] = {
            "ok": False,
            "error": "Not installed. Run: pip install python-dotenv",
        }
    
    # Check API key in environment
    api_key = os.environ.get("ANTHROPIC_API_KEY", "")
    if api_key:
        validation = validate_api_key(api_key)
        results["api_key"] = {
            "ok": validation["valid"],
            "message": validation["reason"],
        }
    else:
        results["api_key"] = {
            "ok": False,
            "message": "Not set — export ANTHROPIC_API_KEY=sk-ant-...",
        }
    
    # Check .gitignore
    gitignore_ok = os.path.exists(".gitignore")
    if gitignore_ok:
        with open(".gitignore") as f:
            content = f.read()
        gitignore_ok = ".env" in content
    
    results["gitignore"] = {
        "ok": gitignore_ok,
        "message": "✅ Protects .env" if gitignore_ok else "❌ .env not in .gitignore — add it!",
    }
    
    return results


def print_setup_report(results: dict):
    """Print a formatted setup verification report."""
    print("\n" + "=" * 60)
    print("SETUP VERIFICATION REPORT")
    print("=" * 60)
    
    all_ok = True
    for component, status in results.items():
        ok = status.get("ok", False)
        all_ok = all_ok and ok
        icon = "✅" if ok else "❌"
        name = component.replace("_", " ").title()
        
        detail = ""
        if "version" in status:
            detail = f" (v{status['version']})"
        elif "message" in status:
            detail = f" — {status['message']}"
        elif "error" in status:
            detail = f" — {status['error']}"
        
        print(f"  {icon} {name}{detail}")
    
    print("=" * 60)
    if all_ok:
        print("🎉 Setup complete! You are ready to use the Anthropic API.")
    else:
        print("⚠️  Fix the issues above before proceeding.")
    print()


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("🔑 API KEYS AND SETUP GUIDE")
    print("=" * 60)
    
    # Demo key validation
    print("\n📋 Key Format Validation:")
    test_keys = [
        "sk-ant-api03-valid-key-format-example-abc123def456",
        "sk-ant-short",
        "wrong-prefix-key",
        "",
        "sk-ant-has spaces in key",
    ]
    
    for key in test_keys:
        result = validate_api_key(key)
        display = key[:15] + "..." if len(key) > 15 else key or "(empty)"
        icon = "✅" if result["valid"] else "❌"
        print(f"  {icon} {display:<20} → {result['reason']}")
    
    # Generate setup files
    print("\n📁 Generating setup files...")
    generate_env_file(".env.example")
    generate_gitignore(".gitignore")
    
    # Security scan
    print("\n🔍 Security scan for hardcoded keys:")
    findings = scan_for_hardcoded_keys(".")
    if findings:
        print(f"  ⚠️  Found {len(findings)} potential issues:")
        for f in findings[:3]:
            print(f"    {f['file']}:{f['line']} — {f['content'][:50]}")
    else:
        print("  ✅ No hardcoded keys detected")
    
    # Verify setup
    print("\n🔧 Verifying development setup...")
    results = verify_setup()
    print_setup_report(results)


if __name__ == "__main__":
    main()
