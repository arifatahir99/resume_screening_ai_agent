import os
import streamlit as st

from utils.parser import extract_text
from utils.screening import (
    calculate_score,
    compare_skills
)

# -----------------------
# Page Config
# -----------------------

st.set_page_config(
    page_title="AI Resume Screening Agent",
    page_icon="🤖",
    layout="wide"
)

# -----------------------
# Custom CSS
# -----------------------

st.markdown("""
<style>

.stApp{
    background-color:#0E1117;
}

.main-title{
    text-align:center;
    font-size:50px;
    font-weight:bold;
    color:#00FFD1;
}

.sub-title{
    text-align:center;
    font-size:20px;
    color:#B0B0B0;
}

</style>
""", unsafe_allow_html=True)

# -----------------------
# Heading
# -----------------------

st.markdown(
    '<p class="main-title">🤖 AI Resume Screening Agent</p>',
    unsafe_allow_html=True
)

st.markdown(
    '<p class="sub-title">Embedding Based Resume Screening System</p>',
    unsafe_allow_html=True
)

st.divider()

# -----------------------
# Inputs
# -----------------------

job_description = st.text_area(
    "📋 Paste Job Description",
    height=250
)

uploaded_resumes = st.file_uploader(
    "📄 Upload Multiple Resumes",
    type=["pdf", "docx", "txt"],
    accept_multiple_files=True
)

# -----------------------
# Button
# -----------------------

if st.button("🚀 Start Screening"):

    if not job_description:
        st.error("Please enter Job Description.")
        st.stop()

    if not uploaded_resumes:
        st.error("Please upload resumes.")
        st.stop()

    os.makedirs("outputs", exist_ok=True)
    os.makedirs("temp", exist_ok=True)

    ranking = []
    results = []

    progress = st.progress(0)

    for idx, resume in enumerate(uploaded_resumes):

        temp_path = os.path.join(
            "temp",
            resume.name
        )

        with open(temp_path, "wb") as f:
            f.write(resume.getbuffer())

        resume_text = extract_text(temp_path)

        score = calculate_score(
            job_description,
            resume_text
        )

        matched, missing = compare_skills(
            job_description,
            resume_text
        )

        candidate_name = os.path.splitext(
            resume.name
        )[0]

        candidate_folder = os.path.join(
            "outputs",
            candidate_name
        )

        os.makedirs(
            candidate_folder,
            exist_ok=True
        )

        # --------------------
        # Save Files
        # --------------------

        matched_text = "\n".join(matched)

        if not matched_text:
            matched_text = "No matched skills found."

        missing_text = "\n".join(missing)

        if not missing_text:
            missing_text = "No missing skills."

        score_text = f"Resume Score: {score}%"

        with open(
            os.path.join(
                candidate_folder,
                "Matched_Skills.txt"
            ),
            "w",
            encoding="utf-8"
        ) as f:

            f.write(matched_text)

        with open(
            os.path.join(
                candidate_folder,
                "Missing_Skills.txt"
            ),
            "w",
            encoding="utf-8"
        ) as f:

            f.write(missing_text)

        with open(
            os.path.join(
                candidate_folder,
                "Score.txt"
            ),
            "w",
            encoding="utf-8"
        ) as f:

            f.write(score_text)

        ranking.append({
            "Candidate": candidate_name,
            "Score": score
        })

        results.append({
            "name": candidate_name,
            "matched": matched_text,
            "missing": missing_text,
            "score": score_text
        })

        progress.progress(
            (idx + 1) /
            len(uploaded_resumes)
        )

    ranking = sorted(
        ranking,
        key=lambda x: x["Score"],
        reverse=True
    )

    # --------------------
    # Output UI
    # --------------------

    st.success(
        "✅ Screening Completed Successfully!"
    )

    st.subheader(
        "🏆 Candidate Ranking"
    )

    st.dataframe(
        ranking,
        use_container_width=True
    )

    st.subheader(
        "📄 Detailed Resume Analysis"
    )

    for result in results:

        with st.expander(
            f"👤 {result['name']}",
            expanded=True
        ):

            st.success(
                "✅ Matched Skills"
            )

            st.text(
                result["matched"]
            )

            st.error(
                "❌ Missing Skills"
            )

            st.text(
                result["missing"]
            )

            st.info(
                result["score"]
            )

            # Download Buttons

            col1, col2, col3 = st.columns(3)

            with col1:

                st.download_button(
                    "⬇ Download Matched Skills",
                    result["matched"],
                    file_name=f"{result['name']}_Matched_Skills.txt"
                )

            with col2:

                st.download_button(
                    "⬇ Download Missing Skills",
                    result["missing"],
                    file_name=f"{result['name']}_Missing_Skills.txt"
                )

            with col3:

                st.download_button(
                    "⬇ Download Score",
                    result["score"],
                    file_name=f"{result['name']}_Score.txt"
                )