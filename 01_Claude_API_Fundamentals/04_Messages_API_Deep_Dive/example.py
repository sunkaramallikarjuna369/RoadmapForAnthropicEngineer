#!/usr/bin/env python3
"""
Messages API Deep Dive — Conversation management and multi-turn chat.
"""
import os
import json
import time
from typing import Optional

try:
    import anthropic
    client = anthropic.Anthropic(api_key=os.environ.get("ANTHROPIC_API_KEY", "demo"))
    HAS_CLIENT = bool(os.environ.get("ANTHROPIC_API_KEY"))
except Exception:
    HAS_CLIENT = False


# ─── Section 1: Basic Conversation Manager ──────────────────────────────────

class ConversationManager:
    """Manage multi-turn conversations with Claude."""
    
    def __init__(self, system_prompt: str = "You are a helpful assistant.",
                 model: str = "claude-3-5-sonnet-20241022",
                 max_history_chars: int = 100_000):
        self.system = system_prompt
        self.model = model
        self.history = []
        self.max_history_chars = max_history_chars
        self.total_input_tokens = 0
        self.total_output_tokens = 0
    
    def chat(self, user_message: str, max_tokens: int = 512) -> str:
        """Send a message and get a response, maintaining history."""
        self.history.append({"role": "user", "content": user_message})
        self._trim_if_needed()
        
        if not HAS_CLIENT:
            demo_response = f"[DEMO] I understand you said: {user_message[:50]}. This is a demo response."
            self.history.append({"role": "assistant", "content": demo_response})
            return demo_response
        
        try:
            response = client.messages.create(
                model=self.model,
                max_tokens=max_tokens,
                system=self.system,
                messages=self.history
            )
            
            reply = response.content[0].text
            self.history.append({"role": "assistant", "content": reply})
            self.total_input_tokens += response.usage.input_tokens
            self.total_output_tokens += response.usage.output_tokens
            return reply
        except Exception as e:
            # Remove the user message on error (don't corrupt history)
            self.history.pop()
            raise RuntimeError(f"API call failed: {e}") from e
    
    def _trim_if_needed(self):
        """Remove oldest message pairs if history is too long."""
        while len(self.history) > 2:
            total = sum(len(m["content"]) for m in self.history)
            if total <= self.max_history_chars:
                break
            # Remove oldest user+assistant pair (keep at least last exchange)
            self.history = self.history[2:]
    
    def get_stats(self) -> dict:
        """Return conversation statistics."""
        return {
            "turns": len(self.history) // 2,
            "total_input_tokens": self.total_input_tokens,
            "total_output_tokens": self.total_output_tokens,
            "history_length": len(self.history),
            "estimated_chars": sum(len(m["content"]) for m in self.history),
        }
    
    def reset(self):
        """Clear conversation history (start fresh)."""
        self.history = []
    
    def export_history(self) -> str:
        """Export conversation as JSON string."""
        return json.dumps({"system": self.system, "messages": self.history}, indent=2)


# ─── Section 2: Role Validation ──────────────────────────────────────────────

def validate_messages(messages: list) -> tuple:
    """
    Validate message format and alternation.
    Returns (is_valid, error_message)
    """
    if not messages:
        return False, "Messages list cannot be empty"
    
    valid_roles = {"user", "assistant"}
    
    for i, msg in enumerate(messages):
        # Check structure
        if not isinstance(msg, dict):
            return False, f"Message {i} must be a dict"
        if "role" not in msg or "content" not in msg:
            return False, f"Message {i} missing required 'role' or 'content'"
        if msg["role"] not in valid_roles:
            return False, f"Message {i} has invalid role: {msg['role']!r}"
        if not msg["content"]:
            return False, f"Message {i} has empty content"
        
        # Check alternation (after first message)
        if i > 0:
            prev_role = messages[i - 1]["role"]
            curr_role = msg["role"]
            if prev_role == curr_role:
                return False, f"Messages {i-1} and {i} have same role '{curr_role}' — must alternate"
    
    # Must start with user
    if messages[0]["role"] != "user":
        return False, "First message must have role='user'"
    
    return True, "Valid"


# ─── Section 3: Token Estimation ─────────────────────────────────────────────

def estimate_tokens(messages: list, system: str = "") -> dict:
    """
    Estimate token count for a conversation.
    Rule of thumb: 1 token ≈ 4 characters.
    """
    system_chars = len(system)
    message_chars = sum(len(m["content"]) + 4 for m in messages)  # +4 for role overhead
    total_chars = system_chars + message_chars
    
    estimated_tokens = total_chars // 4
    
    return {
        "system_tokens": system_chars // 4,
        "message_tokens": message_chars // 4,
        "total_estimated": estimated_tokens,
        "context_usage_pct": round(estimated_tokens / 200_000 * 100, 1),
        "fits_in_context": estimated_tokens < 180_000,
    }


# ─── Section 4: Streaming Demo ───────────────────────────────────────────────

def demonstrate_streaming(prompt: str = "Count from 1 to 5 slowly."):
    """Show streaming vs regular API call."""
    print("\n📡 Streaming Response (words appear as generated):")
    print("-" * 50)
    
    if not HAS_CLIENT:
        demo = "Streaming lets you display text as Claude generates it — 1, 2, 3, 4, 5!"
        for char in demo:
            print(char, end="", flush=True)
            time.sleep(0.02)
        print()
        return
    
    try:
        with client.messages.stream(
            model="claude-3-5-sonnet-20241022",
            max_tokens=100,
            messages=[{"role": "user", "content": prompt}]
        ) as stream:
            for text in stream.text_stream:
                print(text, end="", flush=True)
        print()
    except Exception as e:
        print(f"Error: {e}")


# ─── Main ─────────────────────────────────────────────────────────────────────

def main():
    print("💬 MESSAGES API DEEP DIVE")
    print("=" * 60)
    
    # Validate messages
    print("\n📋 Message Validation Examples:")
    test_cases = [
        ([{"role": "user", "content": "Hello"}], "Valid single message"),
        ([{"role": "user", "content": "Hi"}, {"role": "user", "content": "Hello"}], "Two user messages (error)"),
        ([{"role": "assistant", "content": "Hi"}], "Starts with assistant (error)"),
        ([{"role": "user", "content": "Hi"}, {"role": "assistant", "content": "Hello"}, {"role": "user", "content": "Thanks"}], "Valid 3-turn"),
    ]
    
    for messages, description in test_cases:
        valid, msg = validate_messages(messages)
        icon = "✅" if valid else "❌"
        print(f"  {icon} {description}: {msg}")
    
    # Token estimation
    print("\n📊 Token Estimation:")
    system = "You are a helpful assistant that explains Python concepts."
    messages = [
        {"role": "user", "content": "What is a Python decorator?"},
        {"role": "assistant", "content": "A decorator is a function that wraps another function to add behavior."},
        {"role": "user", "content": "Can you give me an example?"},
    ]
    
    estimate = estimate_tokens(messages, system)
    for key, val in estimate.items():
        print(f"  {key}: {val}")
    
    # ConversationManager demo
    print("\n🤖 Conversation Manager Demo:")
    conv = ConversationManager(
        system_prompt="You are a Python tutor. Give brief answers.",
        model="claude-3-haiku-20240307"
    )
    
    questions = [
        "What is a Python list in one sentence?",
        "How do I add to it?",
        "And remove from it?",
    ]
    
    for q in questions:
        print(f"\n  User: {q}")
        answer = conv.chat(q, max_tokens=80)
        print(f"  Claude: {answer[:100]}...")
    
    stats = conv.get_stats()
    print(f"\n  📊 Stats: {stats['turns']} turns, {stats['total_input_tokens']} input tokens")
    
    # Streaming
    demonstrate_streaming("List 3 Python tips, briefly.")
    
    print("\n✅ Messages API deep dive complete!")


if __name__ == "__main__":
    main()
