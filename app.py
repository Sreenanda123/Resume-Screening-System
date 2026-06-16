import streamlit as st

from pdf_reader import extract_text
from matcher import match_resume

# ==========================
# PAGE TITLE
# ==========================
st.title("📄 Resume Screening System")

# ==========================
# SIDEBAR
# ==========================
st.sidebar.title("📋 About Project")

st.sidebar.info(
    """
    Resume Screening System

    Features:
    ✅ Resume Upload
    ✅ Skill Detection
    ✅ ATS Score
    ✅ Resume Matching
    ✅ Interview Recommendation

    Technology:
    - Python
    - Streamlit
    - Scikit-Learn
    - NLP
    """
)

# ==========================
# RESUME UPLOAD
# ==========================
st.header("📂 Upload Resume")

resume = st.file_uploader(
    "Upload Resume PDF",
    type=["pdf"]
)

# ==========================
# JOB DESCRIPTION
# ==========================
st.header("📝 Job Description")

job_description = st.text_area(
    "Enter Job Description"
)

# ==========================
# PROCESS RESUME
# ==========================
if resume and job_description:

    # Extract text from PDF
    resume_text = extract_text(resume)

    # Extract candidate name
    lines = resume_text.split("\n")

    if len(lines) > 0:
        candidate_name = lines[0]
    else:
        candidate_name = "Unknown"

    # Candidate Info
    st.header("👤 Candidate Information")
    st.write("Name:", candidate_name)

    # Match Score
    score = match_resume(
        resume_text,
        job_description
    )

    # Skills List
    skills = [
        "Python",
        "SQL",
        "Machine Learning",
        "Data Analysis",
        "Pandas",
        "NumPy",
        "Scikit-Learn",
        "HTML",
        "CSS",
        "Java",
        "C++",
        "Git",
        "GitHub"
    ]

    # Detect Skills
    found_skills = []

    for skill in skills:
        if skill.lower() in resume_text.lower():
            found_skills.append(skill)

    # Skills Section
    st.header("🛠 Detected Skills")

    st.write(
        f"Total Skills Found: {len(found_skills)}"
    )

    if found_skills:
        for skill in found_skills:
            st.write(f"✅ {skill}")
    else:
        st.write("No skills detected")

    # ATS Score
    ats_score = int(score)

    st.header("📊 ATS Score")

    st.metric(
        label="ATS Score",
        value=f"{ats_score}/100"
    )

    # Match Score
    st.header("📈 Resume Match Score")

    st.progress(score / 100)

    st.success(
        f"{score}% Match"
    )

    # Recommendation
    st.header("🎯 Recommendation")

    if score >= 80:
        st.success(
            "Excellent Match - Recommended for Interview"
        )

    elif score >= 60:
        st.warning(
            "Good Candidate"
        )

    else:
        st.error(
            "Needs Improvement"
        )