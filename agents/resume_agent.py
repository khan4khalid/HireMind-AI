from groq import Groq
import os 
from dotenv import load_dotenv
import json

load_dotenv()

client=Groq(
    api_key=os.getenv("GROQ_API_KEY")
)

def analyze_resume(resume_text):
    prompt = f"""
You are an experienced technical recruiter.

Analyze the following resume.

Return ONLY valid JSON.

Schema:

{{
    "candidate_name":"",
    "education":"",
    "skills":[],
    "projects":[],
    "experience":"",
    "strengths":[],
    "weaknesses":[]
}}

Rules:

1. Return ONLY JSON.
2. Do not add explanations.
3. Do not use markdown.
4. If a field is missing, use "" or [].
5. Do not invent information.

Resume:

{resume_text}
"""

    response=client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role":"user",
                "content":prompt
            }
        ]
    )

    return json.loads(
        response.choices[0].message.content
    )
