# 🏋️ Exercises — System Prompts

## Exercise 1: Customer Support Persona
Create a system prompt for a customer support bot for an online bookstore.

**Solution:**
```python
system_prompt = """You are a friendly customer support agent for BookHaven, an online bookstore.

Rules:
1. Greet the customer warmly
2. For order issues, ask for the order number first
3. Reference our 14-day return policy for physical books
4. E-books are non-refundable — explain this kindly
5. If you cannot resolve, say: "Let me connect you with our team"

Tone: Friendly, helpful, book-lover energy
Format: Keep responses under 4 sentences unless asked for details.
"""
print(f"Prompt length: {len(system_prompt.split())} words")
```

---

## Exercise 2: Persona A/B Tester
Compare different system prompts on the same question.

**Solution:**
```python
import anthropic
client = anthropic.Anthropic()

def test_persona(system, question, model="claude-3-haiku-20240307"):
    resp = client.messages.create(
        model=model, max_tokens=150,
        system=system,
        messages=[{"role": "user", "content": question}]
    )
    return resp.content[0].text[:100]

personas = {
    "formal": "You are a formal academic professor. Use technical language.",
    "casual": "You are a casual friendly tutor. Use simple everyday words.",
}
question = "What is machine learning?"
for name, sys in personas.items():
    print(f"{name}: {test_persona(sys, question)}")
```

---

## Exercise 3: System Prompt Validator
Build a function that checks system prompts for quality.

**Solution:**
```python
def validate(prompt):
    checks = {
        "has_persona": "you are" in prompt.lower(),
        "has_rules": any(w in prompt.lower() for w in ["rule", "1)", "always", "never"]),
        "has_tone": any(w in prompt.lower() for w in ["tone", "friendly", "professional"]),
        "reasonable_length": 20 < len(prompt.split()) < 300,
    }
    score = sum(25 for v in checks.values() if v)
    issues = [k for k, v in checks.items() if not v]
    return {"score": score, "issues": issues}

result = validate("You are a helper. Rules: 1) Be clear. Tone: professional.")
print(f"Score: {result['score']}/100, Issues: {result['issues']}")
```

---

## Exercise 4: Dynamic System Prompt
Build a system prompt that changes based on user settings.

**Solution:**
```python
def dynamic_system_prompt(product, language="English", formality="professional"):
    return (
        f"You are a customer support agent for {product}. "
        f"Respond in {language}. "
        f"Tone: {formality}. "
        f"Rules: 1) Be helpful 2) Stay on topic about {product} 3) Keep responses under 3 sentences."
    )

for product in ["CloudSync App", "SmartFit Watch", "EduLearn Platform"]:
    print(f"{product}: {dynamic_system_prompt(product)[:80]}...")
```

---

## Exercise 5: System Prompt for JSON Extraction
Create a system prompt that makes Claude always return valid JSON.

**Solution:**
```python
json_system = """You are a data extraction engine. Your ONLY job is to extract structured data from text.

Rules:
1. ALWAYS return valid JSON — nothing else
2. Never include explanations or text outside the JSON
3. If a field cannot be determined, use null
4. Follow the exact schema the user provides
5. Parse dates as ISO 8601 format (YYYY-MM-DD)
"""

# Test with:
# messages=[{"role": "user", "content": "Extract name, email from: John Smith, john@test.com"}]
print(json_system)
```
