from utils import safe_json_extract
from google.api_core.exceptions import ResourceExhausted
import time

def generate_university(model, profile, used_universities, target_country=None):
    used_text = ", ".join(used_universities) if used_universities else "None"

    country_instruction = (
        f"The university MUST be located in {target_country}."
        if target_country else
        f"The university MUST be located in one of these countries: {profile['countries']}."
    )

    prompt = f"""
You are an AI university counselor.

Rules you MUST follow:
- Do NOT recommend any of these universities: {used_text}
- {country_instruction}
- Recommend a DIFFERENT university than previous ones
- Return ONLY valid JSON
- Do NOT add explanations or extra text

Student Profile:
GPA: {profile['gpa']}
Grades: {profile['grades']}
SAT/ACT: {profile['test_score']}
English Test: {profile['english']}
Budget: {profile['budget']}

Return JSON exactly in this format:
{{
  "name": "",
  "country": "",
  "tuition_per_year": "",
  "max_scholarship": "",
  "acceptance_probability": "",
  "estimated_total_cost": "",
  "website": ""
}}
"""

    try:
        response = model.generate_content(prompt)
        return safe_json_extract(response.text)

    except ResourceExhausted:
        time.sleep(5)
        return None
