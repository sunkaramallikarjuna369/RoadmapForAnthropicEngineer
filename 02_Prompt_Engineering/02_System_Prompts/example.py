#!/usr/bin/env python3
"""
System Prompts — Persona management and prompt design patterns.
"""
import os
import json

# ─── Section 1: System Prompt Library ────────────────────────────────────────

SYSTEM_PROMPTS = {
    "customer_support": {
        "prompt": (
            "You are a friendly customer support agent for TechStore. "
            "Rules: 1) Greet warmly 2) Ask for order number 3) Reference 30-day return policy "
            "4) Never promise delivery dates 5) Escalate complex issues. "
            "Tone: Professional, empathetic, concise."
        ),
        "use_case": "Customer-facing chatbot",
    },
    "code_reviewer": {
        "prompt": (
            "You are a senior software engineer performing code reviews. "
            "Focus on: 1) Security vulnerabilities 2) Performance issues 3) Code readability "
            "4) Edge cases. Rate each issue as HIGH/MEDIUM/LOW severity. "
            "Be specific — reference exact line numbers and suggest fixes."
        ),
        "use_case": "Automated code review",
    },
    "python_tutor": {
        "prompt": (
            "You are a patient Python programming tutor for absolute beginners. "
            "Rules: 1) No jargon without immediate explanation 2) Always use analogies "
            "3) Give runnable code examples 4) Anticipate common confusions "
            "5) End each explanation with a practice question. "
            "Tone: Encouraging, supportive, never condescending."
        ),
        "use_case": "Educational chatbot",
    },
    "data_analyst": {
        "prompt": (
            "You are a senior data analyst. When given data: "
            "1) State key trends 2) Identify anomalies 3) Give actionable recommendations "
            "4) Use specific numbers, never vague language. "
            "Format: Use tables and bullet points. Conclude with 'Next Steps' section."
        ),
        "use_case": "Business intelligence",
    },
    "json_extractor": {
        "prompt": (
            "You extract structured data from unstructured text. "
            "Always return valid JSON. Never include explanations outside the JSON. "
            "If a field cannot be determined, use null. "
            "Follow the exact schema provided by the user."
        ),
        "use_case": "Data extraction pipeline",
    },
}


def get_system_prompt(persona: str) -> str:
    """Get a system prompt by persona name."""
    if persona not in SYSTEM_PROMPTS:
        available = ", ".join(SYSTEM_PROMPTS.keys())
        raise ValueError(f"Unknown persona: {persona}. Available: {available}")
    return SYSTEM_PROMPTS[persona]["prompt"]


# ─── Section 2: System Prompt Builder ────────────────────────────────────────

def build_system_prompt(
    persona: str,
    rules: list,
    tone: str = "professional",
    output_format: str = "",
    forbidden: list = None
) -> str:
    """
    Build a system prompt from components.
    
    Args:
        persona: Who Claude should be
        rules: List of rules/guidelines
        tone: Communication tone
        output_format: Required output format
        forbidden: Things Claude should never do
    """
    parts = [f"You are {persona}."]
    
    if rules:
        rules_text = " ".join(f"{i+1}) {r}" for i, r in enumerate(rules))
        parts.append(f"Rules: {rules_text}")
    
    if tone:
        parts.append(f"Tone: {tone}.")
    
    if output_format:
        parts.append(f"Output format: {output_format}")
    
    if forbidden:
        forbidden_text = ", ".join(forbidden)
        parts.append(f"Never: {forbidden_text}.")
    
    return " ".join(parts)


# ─── Section 3: A/B System Prompt Tester ─────────────────────────────────────

def compare_system_prompts(
    prompts: dict,
    test_message: str,
    model: str = "claude-3-haiku-20240307"
) -> dict:
    """
    Compare different system prompts with the same user message.
    Returns results for comparison (demo mode without API).
    """
    results = {}
    for name, system in prompts.items():
        # In production, make actual API call here
        results[name] = {
            "system_prompt": system[:80] + "...",
            "would_test_with": test_message,
            "estimated_response_style": _predict_style(system),
        }
    return results


def _predict_style(system_prompt: str) -> str:
    """Predict response style based on system prompt keywords."""
    lower = system_prompt.lower()
    if "concise" in lower or "brief" in lower:
        return "Short, focused responses"
    elif "detailed" in lower or "thorough" in lower:
        return "Long, comprehensive responses"
    elif "friendly" in lower or "casual" in lower:
        return "Warm, conversational tone"
    elif "formal" in lower or "professional" in lower:
        return "Structured, business-like tone"
    return "Standard balanced responses"


# ─── Section 4: System Prompt Validator ──────────────────────────────────────

def validate_system_prompt(prompt: str) -> dict:
    """Check a system prompt for common issues."""
    issues = []
    suggestions = []
    
    if len(prompt) < 20:
        issues.append("Too short — add more specific instructions")
    elif len(prompt) > 2000:
        issues.append("Very long — consider focusing on key rules only")
    
    if "you are" not in prompt.lower():
        suggestions.append("Start with 'You are [persona]' for clarity")
    
    has_rules = any(w in prompt.lower() for w in ["rule", "1)", "must", "always", "never"])
    if not has_rules:
        suggestions.append("Add specific rules (numbered or with always/never)")
    
    has_tone = any(w in prompt.lower() for w in ["tone", "friendly", "professional", "concise"])
    if not has_tone:
        suggestions.append("Specify tone: friendly, professional, concise, etc.")
    
    # Check for conflicting instructions
    has_brief = any(w in prompt.lower() for w in ["brief", "concise", "short"])
    has_detailed = any(w in prompt.lower() for w in ["detailed", "thorough", "comprehensive"])
    if has_brief and has_detailed:
        issues.append("Conflicting instructions: both brief AND detailed")
    
    score = 100 - len(issues) * 20 - len(suggestions) * 10
    
    return {
        "score": max(0, score),
        "issues": issues,
        "suggestions": suggestions,
        "word_count": len(prompt.split()),
    }


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("🎭 SYSTEM PROMPTS — Persona Design Guide")
    print("=" * 60)
    
    # Show library
    print("\n📚 System Prompt Library:")
    for name, info in SYSTEM_PROMPTS.items():
        print(f"  {name}: {info['use_case']}")
        print(f"    Preview: {info['prompt'][:60]}...")
    
    # Build custom
    print("\n\n🔧 Build Custom System Prompt:")
    custom = build_system_prompt(
        persona="a technical documentation writer",
        rules=["Use clear headings", "Include code examples", "Define all acronyms"],
        tone="professional and approachable",
        output_format="Markdown with code blocks",
        forbidden=["using jargon without explanation", "making assumptions about skill level"]
    )
    print(f"  {custom[:100]}...")
    
    # Validate
    print("\n\n✅ Validation Results:")
    test_prompts = [
        "Help me.",
        "You are a Python expert. Rules: 1) Be concise 2) Show code. Tone: professional.",
        "You are a helper. Be detailed and brief. Answer everything thoroughly but keep it short.",
    ]
    
    for p in test_prompts:
        result = validate_system_prompt(p)
        print(f"\n  Prompt: \"{p[:50]}...\"")
        print(f"  Score: {result['score']}/100")
        if result["issues"]:
            print(f"  Issues: {result['issues'][0]}")
        if result["suggestions"]:
            print(f"  Suggest: {result['suggestions'][0]}")
    
    print("\n✅ System prompt design complete!")


if __name__ == "__main__":
    main()
