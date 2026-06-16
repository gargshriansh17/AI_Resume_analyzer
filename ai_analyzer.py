import os
from dotenv import load_dotenv
from groq import Groq

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))


def ai_resume_review(resume_text, job_description):

    resume_text = resume_text[:8000]
    job_description = job_description[:4000]

    prompt = f"""
    Analyze this resume against the job description.

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Provide:
    1. Match Score (out of 100)
    2. Matching Skills
    3. Missing Skills
    4. Strengths
    5. Suggestions for Improvement
    """

    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {"role": "user", "content": prompt}
        ]
    )

    return response.choices[0].message.content