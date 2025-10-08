# app.py

import streamlit as st
import matplotlib.pyplot as plt
from modules.resume_parser import extract_resume_text
from modules.jd_parser import extract_jd_keywords
from modules.matcher import match_resume_to_jd

# ----------------------
# Page Title
# ----------------------
st.title("📄 AI Resume Analyzer & Job Match System")

# ----------------------
# Upload Resume
# ----------------------
resume_file = st.file_uploader("Upload Resume (PDF)", type=["pdf"])

# ----------------------
# Paste Job Description
# ----------------------
jd_text = st.text_area("Paste Job Description here")

# ----------------------
# Analyze Button
# ----------------------
if st.button("Analyze") and resume_file and jd_text:
    # Extract resume text
    resume_text = extract_resume_text(resume_file)

    # Extract JD keywords
    jd_keywords = extract_jd_keywords(jd_text)

    # Match resume to JD
    score, matched, missing = match_resume_to_jd(resume_text, jd_keywords)

    # ----------------------
    # Display Results
    # ----------------------
    st.success(f"✅ Match Score: {score}%")
    st.write("**Matched Skills:**", ", ".join(matched) if matched else "None")
    st.write("**Missing Skills:**", ", ".join(missing) if missing else "None")

    # ----------------------
    # Pie Chart for Visualization
    # ----------------------
    labels = ['Matched', 'Missing']
    sizes = [len(matched), len(missing)]
    colors = ['#4CAF50', '#FF5252']  # green for matched, red for missing

    fig, ax = plt.subplots()
    ax.pie(sizes, labels=labels, colors=colors, autopct='%1.1f%%', startangle=90)
    ax.axis('equal')  # Keep pie chart circular
    ax.set_title("Resume Match Overview")

    st.pyplot(fig)

