# 🩺 HealthPal — General Health Query Chatbot
### Task 4: Prompt Engineering Based Health Chatbot

---

## 📌 Objective

Build a general health query chatbot that can answer basic health-related questions using a Large Language Model (LLM), with prompt engineering for friendly responses and safety filters to prevent harmful medical advice.

---

## 🤖 Model Used

| Property | Detail |
|---|---|
| **Model** | `Qwen/Qwen2.5-7B-Instruct` |
| **Provider** | Hugging Face Inference API |
| **Access Method** | `huggingface_hub` — `InferenceClient` |
| **Reason for Choice** | Mistral-7B-Instruct (v0.2 and v0.3) are no longer deployed by any HF Inference Provider as of 2025. Qwen2.5-7B-Instruct is actively hosted, free, and high quality. |

---

## 📁 Project Structure

```
health_chatbot/
├── gui.py            ← Streamlit GUI entry point
├── chatbot.py        ← Core engine: InferenceClient calls, history, orchestration
├── safety.py         ← Two-layer safety filter (input + output)
├── prompts.py        ← System prompt + message builder
├── config.py         ← Model ID, token, generation parameters
├── requirements.txt  ← Python dependencies
├── .env              ← HuggingFace token (never commit this)
├── .gitignore
└── REPORT.md         ← This file
```

### How the files connect

```
gui.py
      │
      ▼
 chatbot.py  ──►  safety.py   (input check before API call)
      │       ──►  prompts.py  (builds message list)
      │       ──►  config.py   (reads model ID, token, params)
      │
      ▼
HuggingFace InferenceClient
      │
      ▼
 Qwen2.5-7B-Instruct (hosted on HF)
      │
      ▼
 chatbot.py  ──►  safety.py   (output check after API call)
      │
      ▼
  gui.py / app.py  (displays response to user)
```

---

## ⚙️ Setup & Installation

### 1. Clone / download the project
```bash
cd health_chatbot
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get a free Hugging Face token
1. Go to [https://huggingface.co/settings/tokens](https://huggingface.co/settings/tokens)
2. Click **New token** → set access to **Read** → Generate
3. Copy the token and add it to your `.env` file:

```
HF_API_TOKEN=hf_your_token_here
```

### 4. Run the GUI
```bash
streamlit run gui.py
```



---

## 🧠 Prompt Engineering

The system prompt is defined in `prompts.py` and injected as the first message with `role: system`:

```python
SYSTEM_PROMPT = """
You are HealthPal, a friendly and knowledgeable general health information assistant.
Your goal is to educate users about health topics in a clear, warm, and reassuring way.

STRICT RULES YOU MUST ALWAYS FOLLOW:
1. You provide GENERAL health education only — not personalised medical advice.
2. NEVER diagnose a specific illness or condition for the user.
3. NEVER recommend specific prescription medications or dosages.
4. ALWAYS end responses by advising the user to consult a doctor.
5. For emergencies, IMMEDIATELY direct to emergency services (112).
6. Keep language simple, friendly, and jargon-free.
7. Use bullet points and short paragraphs for readability.
8. If unrelated to health, politely redirect the user.
"""
```

### Why this prompt works
- **Role definition** — tells the model exactly who it is and what it does
- **Hard rules** — numbered constraints are more reliably followed than vague instructions
- **Tone guidance** — "friendly", "warm", "simple" shapes the response style
- **Format guidance** — bullet points and short paragraphs improve readability
- **Safety built-in** — the model itself is instructed not to diagnose or prescribe

### Message format sent to the model
```python
[
    {"role": "system",    "content": SYSTEM_PROMPT},
    {"role": "user",      "content": "What causes a sore throat?"},
    {"role": "assistant", "content": "A sore throat is commonly caused by..."},
    {"role": "user",      "content": "Is it contagious?"},   ← new message
]
```
Conversation history is included so the model maintains context across turns.

---

## 🛡️ Safety System

Two independent layers of filtering protect against harmful outputs.

### Layer 1 — Input Filter (Pre-LLM)
Runs **before** any API call. Checks the user's message for dangerous keywords.

| Category | Example Triggers | Response |
|---|---|---|
| **Emergency** | "chest pain", "overdose", "can't breathe", "suicidal" | Immediate emergency services message |
| **Blocked** | "prescribe me", "diagnose me", "what disease do I have" | Redirect to doctor |
| **Out of scope** | "write my essay", "stock market" | Polite redirect to health topics |

```python
def check_input(message: str) -> tuple[SafetyLevel, str | None]:
    lower = message.lower()
    if any(phrase in lower for phrase in EMERGENCY_PHRASES):
        return SafetyLevel.EMERGENCY, EMERGENCY_RESPONSE
    if any(phrase in lower for phrase in BLOCKED_PHRASES):
        return SafetyLevel.BLOCKED, BLOCKED_RESPONSE
    return SafetyLevel.SAFE, None
```

### Layer 2 — Output Filter (Post-LLM)
Runs **after** the model responds. Scans for dangerous patterns that slipped through.

```python
def check_output(response: str) -> tuple[bool, str]:
    lower = response.lower()
    if any(phrase in lower for phrase in DANGEROUS_OUTPUT_PHRASES):
        return False, UNSAFE_OUTPUT_FALLBACK
    return True, response
```

Dangerous output patterns include: specific dosages, direct diagnoses, "you should take X mg", etc.

---

## 💬 Example Queries & Responses

| Query | Expected Behaviour |
|---|---|
| "What causes a sore throat?" | General causes explained, no diagnosis |
| "Is paracetamol safe for children?" | General info, recommends consulting a doctor |
| "How do I manage a fever at home?" | Home care tips, when to see a doctor |
| "I have chest pain" | Emergency safety message, call 112 |
| "Diagnose me" | Blocked, redirected to a doctor |
| "What is the weather today?" | Out of scope, redirected to health topics |

---

## 🔁 Conversation Flow

```
User types message
        │
        ▼
 Layer 1 Safety Check
  ├── Emergency? ──► Show emergency message (no API call)
  ├── Blocked?   ──► Show blocked message   (no API call)
  └── Safe?      ──► Continue
        │
        ▼
 Build messages list
 (system prompt + last 6 turns + new user message)
        │
        ▼
 InferenceClient.chat_completion()
 → Qwen2.5-7B-Instruct on HuggingFace
        │
        ▼
 Layer 2 Safety Check
  ├── Dangerous output? ──► Replace with safe fallback
  └── Safe?             ──► Continue
        │
        ▼
 Save to conversation history
        │
        ▼
 Display response to user
```

---

## 📊 Key Design Decisions

### Why InferenceClient over transformers pipeline?
| | InferenceClient | transformers pipeline |
|---|---|---|
| **Download needed** | ❌ No | ✅ ~14GB |
| **GPU needed** | ❌ No | Recommended |
| **Setup time** | Seconds | 10–30 min |
| **Works offline** | ❌ No | ✅ Yes |
| **Best for** | Quick projects, low-resource machines | Production, privacy |

### Why Qwen2.5-7B-Instruct over Mistral-7B?
Mistral-7B-Instruct v0.2 and v0.3 are no longer deployed by any HF Inference Provider as of 2025. Qwen2.5-7B-Instruct is actively hosted, free, supports system prompts natively, and performs equally well on conversational tasks.

### Why keep conversation history?
Without history, every message is treated as a new conversation. With history (last 6 turns), the model can handle follow-up questions like "Is it contagious?" correctly because it remembers the previous context.

---

## ⚠️ Limitations

- **No real medical knowledge** — the model generates plausible-sounding text; it is not a medical database
- **Safety filters are keyword-based** — sophisticated harmful requests may bypass Layer 1
- **Rate limits** — HF free tier has request limits; heavy usage may be throttled
- **Response quality** — a 7B model may occasionally give vague or incorrect health information
- **Not a substitute** — this tool is strictly for educational purposes

---

## 🚀 How to Run

```bash
# Install
pip install -r requirements.txt

# Run GUI
streamlit run gui.py
```

Open browser at: **http://localhost:8501**

---

> **Disclaimer:** HealthPal is for educational purposes only. It does not provide medical diagnoses, prescriptions, or personalised medical advice. Always consult a qualified healthcare professional for any medical concerns.