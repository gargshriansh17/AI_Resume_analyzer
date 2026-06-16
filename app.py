import streamlit as st
import sys
import os

# Add backend folder to path
sys.path.append(os.path.join(os.path.dirname(__file__), "..", "backend"))

from ai_analyzer import ai_resume_review

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("📄 AI Resume Analyzer")
st.write("Upload your resume and compare it with a job description.")

# Resume Upload
uploaded_file = st.file_uploader(
    "Upload Resume",
    type=["pdf"]
)

# Job Description
job_description = st.text_area(
    "Paste Job Description",
    height=250
)

if st.button("Analyze Resume"):

    if uploaded_file is None:
        st.warning("Please upload a resume.")
        st.stop()

    if not job_description:
        st.warning("Please enter a job description.")
        st.stop()

    from PyPDF2 import PdfReader

    reader = PdfReader(uploaded_file)

    resume_text = ""

    for page in reader.pages:
        text = page.extract_text()

        if text:
            resume_text += text

    with st.spinner("Analyzing Resume..."):

        try:
            result = ai_resume_review(
                resume_text,
                job_description
            )

            st.success("Analysis Complete")

            st.subheader("Analysis Report")
            st.write(result)

        except Exception as e:
            st.error(f"Error: {e}")