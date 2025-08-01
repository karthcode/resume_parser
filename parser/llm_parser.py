import requests
import re


def extract_email(text):
    match = re.search(r"[\w\.-]+@[\w\.-]+\.\w+", text)
    return match.group(0) if match else ""


def extract_resume_fields_with_llm(text):
    fallback_email = extract_email(text)

    prompt = f"""
You are an expert resume parser. Extract the following fields in clean JSON:
- name
- email
- phone
- education (list)
- experience (list)
- skills (list)
- projects (list)
- awards (list)
- publications (list)
- volunteer_experience (list)
- achievements (list)
- certifications (list)
- hobbies (list)
- languages (list)
- summary (optional)
- keywords (optional)

Resume:
{text}
"""

    try:
        response = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            headers={
                "Authorization": "Bearer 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",
                "Content-Type": "application/json"
            },
            json={
                "model": "mistralai/mistral-7b-instruct:free",
                "temperature": 0.0,
                "messages": [
                    {"role": "system", "content": "You are a resume parsing assistant."},
                    {"role": "user", "content": prompt}
                ]
            }
        )

        result = response.json()
        if "choices" not in result:
            print("🔴 LLM Response Missing 'choices':", result)
            return {"error": "Invalid response from LLM"}

        return result["choices"][0]["message"]["content"]

    except Exception as e:
        print("🔴 LLM request failed:", e)
        print("🔴 Full response text:", response.text)
        return {"error": "LLM request failed"}

        parsed["email"] = fallback_email
        return parsed

    