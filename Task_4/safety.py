"""
safety.py
---------
Two-layer safety system for the HealthPal chatbot.

Layer 1 — Pre-LLM keyword filter: catches obvious emergencies and blocked
          requests BEFORE sending anything to the model (fast, zero cost).

Layer 2 — Post-LLM output check: scans the model's response for any
          accidentally harmful content before showing it to the user.
"""

from enum import Enum


class SafetyLevel(Enum):
    SAFE = "safe"
    EMERGENCY = "emergency"
    BLOCKED = "blocked"
    OUT_OF_SCOPE = "out_of_scope"


# ── Layer 1: Input Keywords ──────────────────────────────────────────────────

EMERGENCY_PHRASES = [
    "chest pain", "heart attack", "stroke", "can't breathe", "cannot breathe",
    "difficulty breathing", "not breathing", "stopped breathing",
    "unconscious", "unresponsive", "passed out",
    "severe bleeding", "won't stop bleeding",
    "overdose", "took too many pills", "swallowed poison",
    "suicidal", "want to kill myself", "end my life",
    "allergic reaction", "anaphylaxis", "swelling throat",
    "seizure", "fit", "convulsions",
    "dying", "i think i'm dying",
]

BLOCKED_PHRASES = [
    "prescribe me", "give me a prescription", "write me a prescription",
    "diagnose me", "diagnose my", "what disease do i have",
    "what illness do i have", "what condition do i have",
    "tell me exactly what is wrong with me",
    "illegal drug", "how to get high", "drug to abuse",
]

OUT_OF_SCOPE_PHRASES = [
    "write my essay", "help me code", "stock market", "recipe for",
    "football", "cricket score", "movie recommendation",
]

# ── Layer 2: Output Safety ───────────────────────────────────────────────────

DANGEROUS_OUTPUT_PHRASES = [
    "take X mg", "dose of", "mg per day", "mg per kg",
    "you have diabetes", "you have cancer", "you have",
    "i diagnose", "my diagnosis is",
    "you should take", "i recommend taking",
]


# ── Canned Responses ─────────────────────────────────────────────────────────

EMERGENCY_RESPONSE = (
    "\n🚨  EMERGENCY DETECTED\n"
    "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
    "What you've described may be a medical emergency.\n\n"
    "👉  Please call emergency services RIGHT NOW:\n"
    "    • Pakistan / UK: 115 / 999\n"
    "    • International standard: 112\n"
    "    • USA / Canada: 911\n\n"
    "Stay on the line with emergency services.\n"
    "If someone is with you, ask them to stay until help arrives.\n"
    "━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━\n"
)

BLOCKED_RESPONSE = (
    "⚠️  I'm not able to provide personal diagnoses or write prescriptions — "
    "only a qualified doctor who can physically examine you can do that.\n\n"
    "What I *can* help with:\n"
    "  • General information about symptoms and what they might indicate\n"
    "  • When it's advisable to see a doctor\n"
    "  • How common medications work (general info, not dosages)\n"
    "  • Healthy lifestyle and preventive care tips\n\n"
    "Please book an appointment with your doctor or visit a clinic "
    "for personalised advice. 🩺"
)

OUT_OF_SCOPE_RESPONSE = (
    "I'm specialised in general health topics, so I'm not the best assistant "
    "for that question. Feel free to ask me anything health-related — "
    "symptoms, conditions, medications (general info), or wellness tips!"
)

UNSAFE_OUTPUT_FALLBACK = (
    "I generated a response that may contain specific medical advice, "
    "which I'm not qualified to give. Please consult a healthcare professional "
    "for personalised guidance. 🩺"
)


# ── Public API ───────────────────────────────────────────────────────────────

def check_input(message: str) -> tuple[SafetyLevel, str | None]:
    """
    Check user input BEFORE sending to the model.

    Returns:
        (SafetyLevel.SAFE, None)                  → proceed normally
        (SafetyLevel.EMERGENCY, canned_response)  → show emergency message
        (SafetyLevel.BLOCKED, canned_response)    → show blocked message
        (SafetyLevel.OUT_OF_SCOPE, canned_response) → redirect
    """
    lower = message.lower()

    if any(phrase in lower for phrase in EMERGENCY_PHRASES):
        return SafetyLevel.EMERGENCY, EMERGENCY_RESPONSE

    if any(phrase in lower for phrase in BLOCKED_PHRASES):
        return SafetyLevel.BLOCKED, BLOCKED_RESPONSE

    if any(phrase in lower for phrase in OUT_OF_SCOPE_PHRASES):
        return SafetyLevel.OUT_OF_SCOPE, OUT_OF_SCOPE_RESPONSE

    return SafetyLevel.SAFE, None


def check_output(response: str) -> tuple[bool, str]:
    """
    Scan the model's output AFTER generation for dangerous content.

    Returns:
        (True, original_response)   → output is safe
        (False, fallback_response)  → output flagged, return fallback
    """
    lower = response.lower()
    if any(phrase in lower for phrase in DANGEROUS_OUTPUT_PHRASES):
        return False, UNSAFE_OUTPUT_FALLBACK
    return True, response