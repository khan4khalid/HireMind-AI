from groq import Groq
from dotenv import load_dotenv
import os
import json

load_dotenv()

client = Groq(
    api_key=os.getenv("GROQ_API_KEY")
)


def classify_document(document_text):

    prompt = f"""
You are a document classifier.

Determine whether the uploaded document is a resume or CV.

Return ONLY valid JSON.

Schema:

{{
    "is_resume": true,
    "document_type": "resume"
}}

OR

{{
    "is_resume": false,
    "document_type": "research_paper"
}}

Document:

{document_text}
"""

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    output = response.choices[0].message.content

    print("========== LLM OUTPUT ==========")
    print(output)
    print("================================")
    output = output.replace("```json", "")
    output = output.replace("```", "")
    output = output.strip()



    return json.loads(output)