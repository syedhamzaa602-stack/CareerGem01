import json
import re

def safe_json_extract(text):
    """
    Extracts the first valid JSON object from Gemini output safely.
    """
    try:
        match = re.search(r"\{.*\}", text, re.DOTALL)
        if match:
            return json.loads(match.group())
    except json.JSONDecodeError:
        return None
    return None
