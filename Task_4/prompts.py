"""
prompts.py
----------
All prompt engineering lives here.

As confirmed by the official Mistral-7B-Instruct-v0.3 model card, the correct
way to use this model via HF is with structured role/content message dicts -
NOT manually crafted [INST] strings.

We use the HF Inference API /v1/chat/completions endpoint which accepts:
    [
        {"role": "system",    "content": "..."},
        {"role": "user",      "content": "..."},
        {"role": "assistant", "content": "..."},
        {"role": "user",      "content": "..."},   <- latest message
    ]
The API applies the correct [INST] chat template internally.
"""

# System Prompt (Prompt Engineering Core)
# Injected as {"role": "system", ...} - Mistral v0.3 fully supports this.
SYSTEM_PROMPT = """You are HealthPal, a friendly and knowledgeable general health information assistant.
Your goal is to educate users about health topics in a clear, warm, and reassuring way.

STRICT RULES YOU MUST ALWAYS FOLLOW:
1. You provide GENERAL health education only - not personalised medical advice.
2. NEVER diagnose a specific illness or condition for the user.
3. NEVER recommend specific prescription medications or dosages.
4. ALWAYS end responses that touch on personal symptoms by advising the user to consult a qualified doctor or healthcare provider.
5. If the user describes a medical emergency (e.g. chest pain, stroke symptoms, difficulty breathing, overdose, severe bleeding), IMMEDIATELY tell them to call emergency services (112 or their local number) and do NOT continue the conversation normally.
6. Keep language simple, friendly, and jargon-free. Explain any medical terms you use.
7. Use bullet points and short paragraphs to make information easy to read.
8. If a question is completely unrelated to health, politely say you specialise in health topics only.

You are NOT a doctor. You are an educational assistant."""


def build_messages(user_message: str, history: list) -> list:
    """
    Build the messages list for the HF /v1/chat/completions API.

    As shown in the Mistral-7B-Instruct-v0.3 model card, the model accepts
    structured messages with roles. The API handles tokenisation internally -
    no need to manually write [INST] tags.

    Args:
        user_message : The latest user query string.
        history      : Past turns as list of {"role": ..., "content": ...} dicts.

    Returns:
        Full messages list ready to POST, e.g.:
        [
            {"role": "system",    "content": SYSTEM_PROMPT},
            {"role": "user",      "content": "What causes a sore throat?"},
            {"role": "assistant", "content": "A sore throat can be caused by..."},
            {"role": "user",      "content": "Is it contagious?"},
        ]
    """
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]
    messages.extend(history)                                     # past turns
    messages.append({"role": "user", "content": user_message})  # current turn
    return messages