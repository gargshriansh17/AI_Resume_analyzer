import google.generativeai as genai

genai.configure(api_key="YOUR_API_KEY")

model = genai.GenerativeModel("gemini-1.5-flash")

def ai_resume_review(resume_text, job_description):

    prompt = f"""
    Analyze this resume.

    Resume:
    {resume_text}

    Job Description:
    {job_description}

    Give:
    1. Match Score
    2. Missing Skills
    3. Suggestions
    """

    response = model.generate_content(prompt)

    return response.text