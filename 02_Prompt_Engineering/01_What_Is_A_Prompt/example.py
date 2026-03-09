#!/usr/bin/env python3
"""
What Is A Prompt — Prompt anatomy and template building.
"""
import os

# ─── Section 1: Prompt Builder ───────────────────────────────────────────────

def build_prompt(role: str, task: str, context: str = "",
                 output_format: str = "", constraints: str = "") -> str:
    """
    Build a structured prompt from components.
    
    Args:
        role: Who Claude should be
        task: What to do
        context: Background information
        output_format: How to structure the output
        constraints: Rules and limitations
    
    Returns:
        Formatted prompt string
    """
    parts = []
    if role:
        parts.append(f"You are {role}.")
    if context:
        parts.append(f"Context: {context}")
    parts.append(f"Task: {task}")
    if output_format:
        parts.append(f"Output format: {output_format}")
    if constraints:
        parts.append(f"Constraints: {constraints}")
    return "\n\n".join(parts)


# ─── Section 2: Prompt Quality Scorer ────────────────────────────────────────

def score_prompt(prompt: str) -> dict:
    """
    Score a prompt's quality based on the 5 building blocks.
    Returns a score out of 100 with specific feedback.
    """
    scores = {}
    feedback = []
    
    # Check for role
    role_keywords = ["you are", "act as", "as a", "your role"]
    has_role = any(kw in prompt.lower() for kw in role_keywords)
    scores["role"] = 20 if has_role else 0
    if not has_role:
        feedback.append("Add a role: 'You are a [role].'")
    
    # Check for specific task
    task_keywords = ["task:", "please", "write", "create", "explain", "analyze",
                     "summarize", "review", "generate", "list", "compare"]
    has_task = any(kw in prompt.lower() for kw in task_keywords)
    scores["task"] = 20 if has_task else 5  # Base 5 because something is asked
    if not has_task:
        feedback.append("Make the task explicit: 'Task: [what to do]'")
    
    # Check for context
    context_keywords = ["context:", "background:", "given that", "based on",
                        "the following", "here is", "considering"]
    has_context = any(kw in prompt.lower() for kw in context_keywords)
    scores["context"] = 20 if has_context else 0
    if not has_context:
        feedback.append("Add context: 'Context: [background info]'")
    
    # Check for output format
    format_keywords = ["format:", "output:", "return as", "structure:",
                       "in a table", "as a list", "in json", "numbered"]
    has_format = any(kw in prompt.lower() for kw in format_keywords)
    scores["format"] = 20 if has_format else 0
    if not has_format:
        feedback.append("Specify format: 'Format: [how to structure output]'")
    
    # Check for constraints
    constraint_keywords = ["constraint", "limit", "maximum", "do not", "avoid",
                          "keep it", "under", "no more than", "must", "should not"]
    has_constraints = any(kw in prompt.lower() for kw in constraint_keywords)
    scores["constraints"] = 20 if has_constraints else 0
    if not has_constraints:
        feedback.append("Add constraints: 'Keep it under X words' or 'Do not use jargon'")
    
    total = sum(scores.values())
    
    if total >= 80:
        grade = "A — Excellent prompt!"
    elif total >= 60:
        grade = "B — Good, but can improve"
    elif total >= 40:
        grade = "C — Missing key components"
    else:
        grade = "D — Too vague, needs more detail"
    
    return {
        "total_score": total,
        "grade": grade,
        "component_scores": scores,
        "feedback": feedback,
    }


# ─── Section 3: Prompt Templates ────────────────────────────────────────────

TEMPLATES = {
    "code_review": {
        "role": "a senior {language} developer with security expertise",
        "task": "Review the following code and identify bugs, security issues, and improvements",
        "format": "Numbered list. Each issue: severity (high/medium/low), line number, description, fix",
        "constraints": "Focus on security issues first. Be specific. Show corrected code.",
    },
    "summarizer": {
        "role": "a professional technical writer",
        "task": "Summarize the following text",
        "format": "3-5 bullet points, each under 20 words",
        "constraints": "Use simple language. No acronyms without definitions.",
    },
    "teacher": {
        "role": "a patient {subject} teacher for beginners",
        "task": "Explain {concept} step by step",
        "format": "1) Simple definition 2) Real-world analogy 3) Code example 4) Common gotcha",
        "constraints": "No jargon. Assume zero prior knowledge.",
    },
    "debugger": {
        "role": "an expert debugger",
        "task": "Find and fix the bug in this code",
        "format": "1) Bug description 2) Root cause 3) Fixed code 4) How to prevent this",
        "constraints": "Show the exact line with the bug. Explain why it causes the issue.",
    },
}


def get_template(template_name: str, **kwargs) -> str:
    """
    Get a prompt template with variable substitution.
    
    Args:
        template_name: Name of the template
        **kwargs: Variables to substitute (e.g., language="Python")
    """
    if template_name not in TEMPLATES:
        available = ", ".join(TEMPLATES.keys())
        raise ValueError(f"Unknown template: {template_name}. Available: {available}")
    
    template = TEMPLATES[template_name]
    parts = []
    
    for key in ["role", "task", "format", "constraints"]:
        if key in template:
            value = template[key]
            # Substitute variables
            for var_name, var_value in kwargs.items():
                value = value.replace(f"{{{var_name}}}", str(var_value))
            
            if key == "role":
                parts.append(f"You are {value}.")
            else:
                parts.append(f"{key.capitalize()}: {value}")
    
    return "\n\n".join(parts)


# ─── Section 4: Bad vs Good Prompt Comparison ────────────────────────────────

COMPARISONS = [
    {
        "task": "Code explanation",
        "bad": "Explain this code.",
        "good": (
            "You are a Python instructor for beginners.\n\n"
            "Explain what this Python function does, line by line.\n\n"
            "Context: The student knows variables and loops but not list comprehensions.\n\n"
            "Format: For each line, write: Line X: [what it does in plain English]\n\n"
            "Constraints: No jargon. If you must use a technical term, define it immediately."
        ),
        "why": "The good prompt sets a role, gives context about the student, specifies format, and adds constraints.",
    },
    {
        "task": "Data analysis",
        "bad": "Analyze this data.",
        "good": (
            "You are a data analyst at a SaaS startup.\n\n"
            "Analyze this monthly revenue data and identify trends.\n\n"
            "Context: We launched 6 months ago and need to report to investors.\n\n"
            "Format: 1) Key trends 2) Anomalies 3) Projections 4) Recommended actions\n\n"
            "Constraints: Use specific numbers. Flag any data quality issues."
        ),
        "why": "The good prompt provides business context, specific output format, and actionable constraints.",
    },
]


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("📝 WHAT IS A PROMPT — Prompt Engineering Fundamentals")
    print("=" * 65)
    
    # Build prompt demo
    print("\n1️⃣  Build a structured prompt:")
    prompt = build_prompt(
        role="a senior Python developer",
        task="Review this function for bugs and performance issues",
        context="This is a high-traffic Flask API endpoint",
        output_format="Table with columns: Issue, Severity, Fix",
        constraints="Focus on performance. Keep feedback actionable."
    )
    print(prompt)
    
    # Score prompts
    print("\n\n2️⃣  Prompt Quality Scoring:")
    test_prompts = [
        "Tell me about Python",
        "You are a Python expert. Explain decorators to a beginner. Format: definition + example. Keep it under 100 words.",
        "Summarize this",
    ]
    
    for p in test_prompts:
        result = score_prompt(p)
        print(f"\n  Prompt: \"{p[:50]}...\"")
        print(f"  Score: {result['total_score']}/100 ({result['grade']})")
        if result["feedback"]:
            print(f"  Improve: {result['feedback'][0]}")
    
    # Templates
    print("\n\n3️⃣  Prompt Templates:")
    for name in TEMPLATES:
        print(f"\n  Template: {name}")
        try:
            t = get_template(name, language="Python", subject="Python", concept="decorators")
            print(f"  Preview: {t[:80]}...")
        except Exception as e:
            print(f"  Error: {e}")
    
    # Bad vs Good comparison
    print("\n\n4️⃣  Bad vs Good Prompt Comparison:")
    for comp in COMPARISONS:
        print(f"\n  Task: {comp['task']}")
        print(f"  ❌ Bad: \"{comp['bad']}\"")
        print(f"  ✅ Good: \"{comp['good'][:60]}...\"")
        print(f"  Why: {comp['why']}")
    
    print("\n✅ Key lesson: Specific prompts → specific results!")


if __name__ == "__main__":
    main()
