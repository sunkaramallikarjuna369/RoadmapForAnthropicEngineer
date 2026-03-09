# 🏋️ Exercises — What Is A Prompt?

## Exercise 1: Score Your Prompts
Take 3 prompts you've used before and score them using the 5 building blocks.

**Solution:**
```python
def score_prompt(prompt):
    checks = {
        "role": any(w in prompt.lower() for w in ["you are", "act as"]),
        "task": any(w in prompt.lower() for w in ["write", "explain", "create", "analyze"]),
        "context": any(w in prompt.lower() for w in ["context", "background", "given"]),
        "format": any(w in prompt.lower() for w in ["format", "list", "table", "json"]),
        "constraints": any(w in prompt.lower() for w in ["keep", "limit", "avoid", "do not"]),
    }
    score = sum(20 for v in checks.values() if v)
    missing = [k for k, v in checks.items() if not v]
    return {"score": score, "missing": missing}

test = "Explain Python decorators"
result = score_prompt(test)
print(f"Score: {result['score']}/100, Missing: {result['missing']}")
```

---

## Exercise 2: Prompt Template Library
Build a reusable prompt template system.

**Solution:**
```python
class PromptLibrary:
    def __init__(self):
        self.templates = {}
    
    def add(self, name, role, task, output_format="", constraints=""):
        self.templates[name] = {
            "role": role, "task": task,
            "format": output_format, "constraints": constraints
        }
    
    def build(self, name, **kwargs):
        t = self.templates[name]
        parts = [f"You are {t['role']}.", f"Task: {t['task']}"]
        if t["format"]:
            parts.append(f"Format: {t['format']}")
        if t["constraints"]:
            parts.append(f"Constraints: {t['constraints']}")
        prompt = "\n\n".join(parts)
        for k, v in kwargs.items():
            prompt = prompt.replace(f"{{{k}}}", v)
        return prompt

lib = PromptLibrary()
lib.add("reviewer", "a senior {lang} developer", "Review this code for bugs",
        "Numbered list of issues", "Focus on security")
print(lib.build("reviewer", lang="Python"))
```

---

## Exercise 3: Bad-to-Good Converter
Write a function that suggests improvements for vague prompts.

**Solution:**
```python
def improve_prompt(bad_prompt: str) -> str:
    suggestions = []
    lower = bad_prompt.lower()
    
    if not any(w in lower for w in ["you are", "act as"]):
        suggestions.append("Add a role: 'You are a [specific expert].'")
    if len(bad_prompt.split()) < 10:
        suggestions.append("Add more context about your specific situation.")
    if not any(w in lower for w in ["format", "list", "table"]):
        suggestions.append("Specify output format: list, table, JSON, etc.")
    if not any(w in lower for w in ["limit", "under", "concise"]):
        suggestions.append("Add constraints: word limit, tone, what to avoid.")
    
    return "\n".join(f"  {i+1}. {s}" for i, s in enumerate(suggestions))

print("Improvements for 'Tell me about Python':")
print(improve_prompt("Tell me about Python"))
```

---

## Exercise 4: A/B Prompt Tester
Build a tool that sends two versions of a prompt and lets you compare.

**Solution:**
```python
import anthropic
client = anthropic.Anthropic()

def ab_test(prompt_a, prompt_b, model="claude-3-haiku-20240307"):
    results = {}
    for name, prompt in [("A", prompt_a), ("B", prompt_b)]:
        resp = client.messages.create(
            model=model, max_tokens=200,
            messages=[{"role": "user", "content": prompt}]
        )
        results[name] = {
            "response": resp.content[0].text[:150],
            "tokens": resp.usage.output_tokens,
        }
    return results

results = ab_test(
    "Explain Python lists",
    "You are a Python tutor. Explain lists to a beginner in 3 bullet points. No jargon."
)
for name, data in results.items():
    print(f"\nPrompt {name}: {data['response'][:80]}... ({data['tokens']} tokens)")
```

---

## Exercise 5: Prompt Chaining
Break a complex task into a chain of simpler prompts.

**Solution:**
```python
def chain_prompts(steps: list, initial_input: str) -> list:
    results = [initial_input]
    for i, step in enumerate(steps):
        combined = f"{step}\n\nInput:\n{results[-1]}"
        print(f"Step {i+1}: {step[:50]}...")
        results.append(f"[Result of step {i+1}]")  # Replace with actual API call
    return results

steps = [
    "Extract the 3 main topics from this text.",
    "For each topic, write a one-sentence summary.",
    "Combine the summaries into a single paragraph.",
]
chain_prompts(steps, "Python is a versatile language used in web, AI, and automation...")
```
