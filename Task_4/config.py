"""
config.py
---------
Matches the model used in the working notebook exactly.
"""

import os
from dotenv import load_dotenv

load_dotenv()

HF_API_TOKEN = os.getenv("HF_API_TOKEN", "")

# Exact model from the working notebook
MODEL_ID = "Qwen/Qwen2.5-7B-Instruct"

GENERATION_CONFIG = {
    "max_new_tokens":     300,    # same as notebook
    "temperature":        0.5,    # same as notebook
    "top_p":              0.9,
    "repetition_penalty": 1.15,
    "do_sample":          True,
    "return_full_text":   False,
}

MAX_HISTORY_TURNS = 6
APP_NAME          = "HealthPal"
APP_VERSION       = "6.0.0"