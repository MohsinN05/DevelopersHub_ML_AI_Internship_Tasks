"""
chatbot.py
----------
Core chatbot engine.

Follows the exact pattern from the working notebook:

    hf_client = InferenceClient(
        model="mistralai/Mistral-7B-Instruct-v0.2",
        token=HF_TOKEN,
    )
    hf_client.chat_completion(messages=messages, max_tokens=300, temperature=0.5)

Note: The notebook had a bug — it defined hf_client but called client.chat_completion().
That bug is fixed here.
"""

from huggingface_hub import InferenceClient
from config import HF_API_TOKEN, MODEL_ID, GENERATION_CONFIG, MAX_HISTORY_TURNS
from prompts import build_messages
from safety import check_input, check_output, SafetyLevel


class HealthChatbot:
    """
    Main chatbot class. Instantiate once and call .chat(user_message) in a loop.
    """

    def __init__(self):
        self.history = []

        # Exact pattern from the working notebook
        self.hf_client = InferenceClient(
            model=MODEL_ID,
            token=HF_API_TOKEN,
        )
        self._validate_token()

    # ── Public ────────────────────────────────────────────────────────────────

    def chat(self, user_message: str) -> str:
        """
        Process a user message and return the chatbot response.
        """
        user_message = user_message.strip()
        if not user_message:
            return "Please type a health question and I'll do my best to help!"

        # Step 1: Input Safety
        level, canned = check_input(user_message)
        if level != SafetyLevel.SAFE:
            return canned

        # Step 2: Build messages (system + history + current message)
        recent_history = self.history[-(MAX_HISTORY_TURNS * 2):]
        messages = build_messages(user_message, recent_history)

        # Step 3: Call API — exact method from the notebook
        raw_response = self._call_api(messages)
        if raw_response is None:
            return (
                "I'm having trouble reaching the model right now. "
                "Please check your HF_API_TOKEN and internet connection, then try again."
            )

        # Step 4: Output Safety
        is_safe, final_response = check_output(raw_response)
        if not is_safe:
            return final_response

        # Step 5: Save to history
        self.history.append({"role": "user",      "content": user_message})
        self.history.append({"role": "assistant", "content": final_response})

        return final_response

    def reset(self):
        """Clear conversation history."""
        self.history = []

    # ── Private ───────────────────────────────────────────────────────────────

    def _call_api(self, messages: list) -> str | None:
        """
        Calls hf_client.chat_completion() exactly as in the notebook.
        The notebook used response.choices[0].message["content"] — we do the same.
        """
        try:
            response = self.hf_client.chat_completion(
                messages=messages,
                max_tokens=GENERATION_CONFIG["max_new_tokens"],
                temperature=GENERATION_CONFIG["temperature"],
                top_p=GENERATION_CONFIG["top_p"],
            )

            # notebook used message["content"] (dict access)
            # huggingface_hub also supports message.content (attribute access)
            # we try both for compatibility across library versions
            message = response.choices[0].message
            if hasattr(message, "content"):
                content = message.content
            else:
                content = message["content"]

            return content.strip() if content else None

        except Exception as e:
            error_msg = str(e)
            if "401" in error_msg:
                print("\n[401] Invalid HF_API_TOKEN — check your .env file.")
            elif "403" in error_msg:
                print("\n[403] Access denied — accept the model license on HuggingFace.")
            elif "404" in error_msg:
                print(f"\n[404] Model not found or not hosted: {MODEL_ID}")
            elif "503" in error_msg:
                print("\n[503] Provider busy. Wait a moment and retry.")
            elif "429" in error_msg:
                print("\n[429] Rate limit hit. Wait a few minutes.")
            else:
                print(f"\n[Error] {error_msg}")
            return None

    def _validate_token(self):
        """Warn early if no token is configured."""
        if not HF_API_TOKEN or "xxx" in HF_API_TOKEN:
            print(
                "\nWARNING: HF_API_TOKEN not set.\n"
                "  Get a free token at https://huggingface.co/settings/tokens\n"
                "  Then add it to your .env file: HF_API_TOKEN=hf_...\n"
            )