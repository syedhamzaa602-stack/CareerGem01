import google.generativeai as genai
import os

def init_gemini():
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        raise ValueError(
            "GEMINI_API_KEY not found. "
            "Set it using environment variables before running the app."
        )

    genai.configure(api_key=api_key)

    # Correct model for your API
    return genai.GenerativeModel("models/gemini-3-flash-preview")
