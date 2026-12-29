
import streamlit as st
import tempfile
import os

from analyzer import (
    extract_text_from_pdf,
    extract_skills,
    compare_skills,
    calculate_match_percentage,
    generate_suggestions
)

from report_generator import create_pdf_report


# PAGE CONFIGURATION
st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="centered"
)


# WEBSITE DESIGN
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #101827, #202d45);
}

h1 {
    color: #60A5FA;
    text-align: center;
}

.stButton button {
    background-color: #2563EB;
    color: white;
    border-radius: 10px;
    border: none;
    padding: 10px 20px;
}

.stButton button:hover {
    background-color: #1D4ED8;
    color: white;
}
</style>
""", unsafe_allow_html=True)


# SESSION STATE
if "analysis_done" not in st.session_state:
    st.session_state.analysis_done = False

if "results" not in st.session_state:
    st.session_state.results = None


# WEBSITE HEADING
st.title("AI Resume Analyzer")

st.write(
    "Upload your resume and compare it with a job description."
)


# INPUT SECTION
if not st.session_state.analysis_done:

    uploaded_file = st.file_uploader(
        "Upload your PDF Resume",
        type=["pdf"]
    )

    st.subheader("Additional Skills")

    additional_skills_text = st.text_input(
        "Enter additional skills separated by commas",
        placeholder="C, Java, OpenCV, NumPy, Git"
    )

    job_description = st.text_area(
        "Paste your Job Description Here",
        height=200
    )


    # ANALYZE BUTTON
    if st.button("Analyze Resume"):

        if uploaded_file is None:
            st.warning("Please upload your resume.")

        elif not job_description.strip():
            st.warning("Please enter a job description.")

        else:

            temp_path = None

            try:

                with tempfile.NamedTemporaryFile(
                    delete=False,
                    suffix=".pdf"
                ) as temp_file:

                    temp_file.write(
                        uploaded_file.getbuffer()
                    )

                    temp_path = temp_file.name


                # EXTRACT RESUME TEXT
                resume_text = extract_text_from_pdf(
                    temp_path
                )


                # EXTRACT SKILLS
                skills = extract_skills(resume_text)


                # ADDITIONAL SKILLS
                additional_skills = [
                    skill.strip()
                    for skill in additional_skills_text.split(",")
                    if skill.strip()
                ]


                # COMBINE SKILLS
                all_skills = list(dict.fromkeys(
                    skills + additional_skills
                ))


                # SKILL CATEGORIES
                skill_categories = {
                    "Programming Languages": [
                        "Python", "C", "C++",
                        "Java", "JavaScript"
                    ],

                    "Web Development": [
                        "HTML", "CSS", "React",
                        "Node.js", "Web Development",
                        "Flask", "Django"
                    ],

                    "Databases": [
                        "SQL"
                    ],

                    "AI & Machine Learning": [
                        "Machine Learning",
                        "Deep Learning",
                        "Data Science",
                        "Computer Vision",
                        "Image Processing"
                    ],

                    "Tools & Libraries": [
                        "OpenCV", "NumPy",
                        "Pandas", "Matplotlib",
                        "Git", "GitHub",
                        "Streamlit", "OOP"
                    ]
                }


                # COMPARE SKILLS
                matching, missing = compare_skills(
                    all_skills,
                    job_description
                )


                # MATCH SCORE
                score = calculate_match_percentage(
                    matching,
                    missing
                )


                # SUGGESTIONS
                suggestions = generate_suggestions(
                    missing
                )


                # GENERATE PDF REPORT
                pdf_report = create_pdf_report(
                    score,
                    matching,
                    missing,
                    suggestions
                )


                # SAVE RESULTS
                st.session_state.results = {
                    "skills": all_skills,
                    "categories": skill_categories,
                    "score": score,
                    "matching": matching,
                    "missing": missing,
                    "suggestions": suggestions,
                    "pdf": pdf_report
                }

                st.session_state.analysis_done = True

                st.rerun()


            except Exception as error:

                st.error(
                    "Something went wrong: " + str(error)
                )

            finally:

                if temp_path and os.path.exists(temp_path):
                    os.remove(temp_path)

# RESULTS PAGE
if st.session_state.analysis_done:

    results = st.session_state.results

    if results is not None:

        st.success("Resume Analysis Completed Successfully!")

        st.divider()

        # ALL SKILLS
        st.subheader("All Skills Found in Your Resume")

        if results["skills"]:
            for skill in results["skills"]:
                st.write("✓", skill)
        else:
            st.warning("No skills were detected.")

        st.divider()

        # SKILL CATEGORIES
        st.subheader("Skills by Category")

        for category, skills in results["categories"].items():
            with st.expander(category, expanded=True):
                st.write(", ".join(skills))

        st.divider()

        # MATCH SCORE
        st.subheader("Resume Match Score")

        score = results["score"]

        st.metric("Job Description Skill Match", str(score) + "%")
        st.progress(score / 100)

        if score >= 80:
            st.success("Excellent Match! Your skills strongly match the job requirements.")
        elif score >= 60:
            st.info("Good Match! You have many of the required skills.")
        elif score >= 40:
            st.warning("Moderate Match! You need to improve some technical skills.")
        else:
            st.error("Needs Improvement! Focus on learning the missing skills.")

        st.caption(
            "This score measures job-description skills found in your resume "
            "and additional skills you entered. It is not a complete ATS score."
        )

        st.divider()

        # MATCHING SKILLS
        st.subheader("Matching Skills")

        if results["matching"]:
            for skill in results["matching"]:
                st.write("✅", skill)
        else:
            st.write("No matching skills found.")

        st.divider()

        # MISSING SKILLS
        st.subheader("Missing Skills")

        if results["missing"]:
            for skill in results["missing"]:
                st.write("❌", skill)
        else:
            st.success("You have all the skills listed in this job description!")

        st.divider()

        # SUGGESTIONS
        st.subheader("Improvement Suggestions")

        if results["suggestions"]:
            for suggestion in results["suggestions"]:
                st.write("💡", suggestion)
        else:
            st.success("Great! No additional skill suggestions.")

        st.divider()

        # DOWNLOAD REPORT
        st.subheader("Download Your Report")

        st.download_button(
            label="Download PDF Report",
            data=results["pdf"],
            file_name="AI_Resume_Analysis_Report.pdf",
            mime="application/pdf"
        )

        # ANALYZE ANOTHER RESUME
        if st.button("Analyze Another Resume"):

            st.session_state.analysis_done = False
            st.session_state.results = None

            st.rerun()