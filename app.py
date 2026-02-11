import streamlit as st
from resume_parser import extract_text
from nlp_utils import clean_text, extract_skills
from recommender import recommend
from scorer import resume_score

st.set_page_config(page_title="Resume Analyzer", layout="wide")

st.title("AI Resume Analyzer & Job Recommendation System")

uploaded_file = st.file_uploader("Upload Resume (PDF or DOCX)", type=['pdf','docx'])

if uploaded_file:
    raw_text = extract_text(uploaded_file)
    cleaned_text = clean_text(raw_text)

    skills = extract_skills(cleaned_text)
    score = resume_score(skills)
    jobs = recommend(cleaned_text)

    st.subheader("📌 Extracted Skills")
    st.write(skills)

    st.subheader("📊 Resume Score")
    st.progress(score / 100)
    st.write(f"Score: {score}/100")

    st.subheader("💼 Recommended Jobs")
    st.dataframe(jobs[['job_title','match_score']])
