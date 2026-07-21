"""
llm_client.py — thin wrapper around the Gemini API directly (no litellm).
Keeping this as the one file that knows about "Gemini" specifically means
if you ever add a second provider, this is the only file that changes.
"""

import os
from google import genai

MODEL_NAME = "gemini-3.5-flash"

client = genai.Client()

def call_llm(prompt: str) -> str:
    interaction = client.interactions.create(
        model=MODEL_NAME, input=prompt
    )
    return interaction.output_text
