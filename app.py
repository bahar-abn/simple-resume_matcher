import streamlit as st
import os
import pandas as pd
import plotly.express as px
from src.pipeline import match_resumes
from src.skill_extractor import load_skills, extract_skills
from src.file_loader import extract_text_from_pdf

st.set_page_config(layout="wide", page_title="Intelligent Resume Matching System")
st.title("🚀 Intelligent Resume Matching System")

# -------------------------
# Step 1: Job Description
# -------------------------
job_desc = st.text_area("Paste Job Description")

# -------------------------
# Step 2: Upload Resumes
# -------------------------
uploaded_files = st.file_uploader(
    "Upload Resume Files (TXT, PDF)",
    type=["txt", "pdf"],
    accept_multiple_files=True
)

# -------------------------
# Step 3: Run Matching
# -------------------------
if st.button("Run Matching"):
    if job_desc and uploaded_files:

        # Temporary folder to save files
        os.makedirs("temp", exist_ok=True)
        for file in uploaded_files:
            path = os.path.join("temp", file.name)
            with open(path, "wb") as f:
                f.write(file.getbuffer())

        # Run pipeline
        df_results = match_resumes(job_desc, "temp")

        # -------------------------
        # Step 3.1: Extract Top Skills
        # -------------------------
        processed_resumes = df_results['Resume'].tolist()
        top_skills = []
        skills_list = load_skills()

        for resume_name in processed_resumes:
            path = os.path.join("temp", resume_name)
            text = ""
            if path.endswith(".txt"):
                with open(path, "r", encoding="utf-8") as f:
                    text = f.read()
            elif path.endswith(".pdf"):
                text = extract_text_from_pdf(path)

            resume_skills = extract_skills(text, skills_list)
            top_skills.append(", ".join(list(resume_skills)))

        df_results["Top Skills"] = top_skills

        # -------------------------
        # Step 3.2: Display Table
        # -------------------------
        st.subheader("✅ Resume Ranking Table")
        st.dataframe(df_results)

        # -------------------------
        # Step 3.3: Bar Chart - Final Score
        # -------------------------
        st.subheader("📊 Resume Final Scores")
        fig_bar = px.bar(
            df_results,
            x="Resume",
            y="Final Score",
            color="Final Score",
            text="Final Score",
            color_continuous_scale="Viridis"
        )
        st.plotly_chart(fig_bar, use_container_width=True)

        # -------------------------
        # Step 3.4: Stacked Bar - Section Contribution
        # -------------------------
        if {"TF-IDF", "SBERT", "Skills", "Experience"}.issubset(df_results.columns):
            st.subheader("📊 Contribution by Section")
            fig_stack = px.bar(
                df_results,
                x="Resume",
                y=["TF-IDF", "SBERT", "Skills", "Experience"],
                text_auto=True
            )
            st.plotly_chart(fig_stack, use_container_width=True)

        # -------------------------
        # Step 3.5: Pie Chart - Weight Distribution
        # -------------------------
        st.subheader("📊 Weight Distribution of Final Score Components")
        weights = {"TF-IDF": 0.3, "SBERT": 0.5, "Skills": 0.15, "Experience": 0.05}
        fig_pie = px.pie(
            names=list(weights.keys()),
            values=list(weights.values()),
            title="Hybrid Scoring Weights"
        )
        st.plotly_chart(fig_pie, use_container_width=True)

        # -------------------------
        # Step 3.6: Download CSV
        # -------------------------
        csv = df_results.to_csv(index=False).encode("utf-8")
        st.download_button(
            "📥 Download Ranking CSV",
            csv,
            "resume_ranking.csv",
            "text/csv"
        )

        # -------------------------
        # Step 3.7: Show unprocessed files
        # -------------------------
        uploaded_names = [file.name for file in uploaded_files]
        unprocessed = set(uploaded_names) - set(processed_resumes)
        if unprocessed:
            st.warning(f"These resumes could not be processed: {', '.join(unprocessed)}")

    else:
        st.warning("Please provide both Job Description and Resume files.")