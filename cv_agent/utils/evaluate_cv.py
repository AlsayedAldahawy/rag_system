import json
from openai import OpenAI
import re

client = OpenAI()


def evaluate_cv(cv_text, job_title, job_requirements):
    prompt = f"""
    Job Title: {job_title}
    Requirements: {job_requirements}

    CV:
    {cv_text}

    TASK:
    - Score fit from 0 to 100
    - Give strengths relevant to the job
    - List missing skills
    - Provide a short suitability summary

    Respond strictly in JSON, no extra text.
    {{
        "score": number,
        "strengths": "...",
        "missing": "...",
        "summary": "..."
    }}
    """

    res = client.chat.completions.create(
        model="gpt-4o-mini", messages=[{"role": "user", "content": prompt}]
    )

    raw_content = res.choices[0].message.content

    # clean the response
    cleaned_content = raw_content.strip()
    cleaned_content = re.sub(r"^```json", "", cleaned_content, flags=re.IGNORECASE)
    cleaned_content = re.sub(r"^```", "", cleaned_content, flags=re.IGNORECASE)
    cleaned_content = re.sub(r"```$", "", cleaned_content, flags=re.IGNORECASE)
    cleaned_content = cleaned_content.strip()

    return json.loads(cleaned_content)
