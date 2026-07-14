"""
config.py
Loads environment variables required by the assistant.
"""

import os
from dotenv import load_dotenv

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
GROQ_MODEL = os.getenv("GROQ_MODEL", "openai/gpt-oss-20b")
COMPANY_NAME = os.getenv("COMPANY_NAME", "BrightCart Electronics")

if not GROQ_API_KEY:
    raise EnvironmentError(
        "GROQ_API_KEY is missing. Check your .env file."
    )