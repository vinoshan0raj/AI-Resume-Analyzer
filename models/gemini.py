import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import errors

load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

def analyze_resume(resume_text, job_description):

    prompt = f"""
You are a Senior Technical Recruiter and ATS expert with over 15 years of experience hiring software engineers.

Your task is to compare the candidate's resume against the provided job description.

Evaluate:

1. ATS Score (0-100)
2. Match Percentage
3. Matching Technical Skills
4. Missing Technical Skills
5. Matching Keywords
6. Missing Keywords
7. Strengths
8. Weaknesses
9. Suggestions for Improvement
10. A short professional summary

Scoring Rules:

- ATS Score should reflect formatting, skills, experience, education and keyword relevance.
- Match Percentage should reflect how well the candidate fits the job description.
- Do not invent experience.
- Do not assume missing information.
- Base every judgement only on the supplied resume.

Return ONLY valid JSON.

JSON format:

{{
    "ats_score": 0,
    "match_percentage": 0,
    "matched_keywords": [],
    "missing_keywords": [],
    "matched_skills": [],
    "missing_skills": [],
    "strengths": [],
    "weaknesses": [],
    "suggestions": [],
    "summary": ""
}}

Resume:

{resume_text}

Job Description:

{job_description}
"""

    try:
        response = client.models.generate_content(
            model="gemini-flash-latest",
            contents=prompt
        )

    except errors.ServerError:
        return {
            "success": False,
            "error": "Gemini servers are currently busy. Please try again."
        }

    text = response.text.strip()

    # Remove markdown if Gemini wraps the JSON
    if text.startswith("```"):
        text = text.replace("```json", "").replace("```", "").strip()

    try:
        return json.loads(text)

    except json.JSONDecodeError:
        return {
            "success": False,
            "error": "AI returned an invalid JSON response."
        }