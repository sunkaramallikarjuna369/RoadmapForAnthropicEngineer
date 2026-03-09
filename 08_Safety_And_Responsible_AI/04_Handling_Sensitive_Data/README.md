# Handling Sensitive Data

## What You Will Learn
- Core concepts of Handling Sensitive Data and why it matters
- Practical implementation with working Python code
- Real-world use cases and production patterns
- Common mistakes and how to avoid them

## Time Required
30 minutes

## Prerequisites
- Previous topics in this section

---

## The Concept (Plain English First)

Types of sensitive data: PII (names, emails, SSN), financial (credit cards, bank accounts), health (medical records). Always anonymize before sending to Claude, implement data retention policies, and comply with GDPR/CCPA.

**Analogy:** Handling sensitive data is like handling medical records: strict protocols, access controls, and audit trails.

---

## How It Actually Works

Understanding Handling Sensitive Data requires grasping these key ideas:

1. **Foundation**: The core mechanism that makes this work
2. **Implementation**: How to build it in Python with the Anthropic SDK
3. **Integration**: How it connects with other components in your AI system
4. **Production**: What changes when you go from prototype to production

---

## Code Example

```python
import anthropic
import os

client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY"))

def demonstrate_04_handling_sensitive_data():
    """Demonstrate Handling Sensitive Data concepts."""
    print("Handling Sensitive Data - Working Example")
    
    # Implementation details in example.py
    response = client.messages.create(
        model="claude-3-5-sonnet-20241022",
        max_tokens=1024,
        messages=[{"role": "user", "content": "Demonstrate Handling Sensitive Data"}]
    )
    print(response.content[0].text)

if __name__ == "__main__":
    demonstrate_04_handling_sensitive_data()
```

---

## Real-World Application

Types of sensitive data: PII (names, emails, SSN), financial (credit cards, bank accounts), health (medical records). Always anonymize before sending to Claude, implement data retention policies, and comply with GDPR/CCPA.

Production implementations typically include:
- Proper error handling with retry logic
- Monitoring and logging of all operations
- Cost tracking and budget management
- Security best practices
- Comprehensive testing

---

## Common Mistakes

**Mistake 1: Skipping error handling**
```python
# Wrong: no error handling
result = client.messages.create(...)

# Right: proper error handling
try:
    result = client.messages.create(...)
except anthropic.RateLimitError:
    time.sleep(2)
    result = client.messages.create(...)
except anthropic.APIError as e:
    logger.error(f"API error: {e}")
    raise
```

**Mistake 2: Not monitoring costs**
```python
# Wrong: no cost tracking
for item in items:
    client.messages.create(...)

# Right: track costs
total_cost = 0
for item in items:
    resp = client.messages.create(...)
    cost = resp.usage.input_tokens / 1e6 * 3 + resp.usage.output_tokens / 1e6 * 15
    total_cost += cost
    if total_cost > budget:
        break
```

**Mistake 3: Ignoring rate limits**
- Always implement exponential backoff
- Use queuing for high-volume applications
- Monitor API response headers for limit status

---

## Key Takeaways
- Handling Sensitive Data is essential for production Anthropic AI systems
- Always implement proper error handling and retry logic
- Monitor costs and set budget alerts
- Test thoroughly before deploying to production
- Combine with other techniques for comprehensive solutions

---

## Next Steps
[Continue to next topic](../05_Responsible_AI_Checklist/README.md)
