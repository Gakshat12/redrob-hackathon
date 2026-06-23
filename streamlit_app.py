import streamlit as st
import pandas as pd
import json
import matplotlib.pyplot as plt

from docx import Document

from src.parser.jd_parser import extract_jd_features
from src.parser.jd_intent import extract_jd_intent
from src.output.submission_generator import generate_submission

# ==========================================
# PAGE CONFIG
# ==========================================

st.set_page_config(
    page_title="Intelligent Candidate Discovery",
    page_icon="🤖",
    layout="wide"
)

# ==========================================
# SIDEBAR
# ==========================================

with st.sidebar:

    st.title("⚙️ System Architecture")

    st.markdown("""
    **Job Description**
    
    ↓

    **Intent Extraction**

    ↓

    **Candidate Feature Engine**
    
    - Credibility
    - Experience Fit
    - Behavioral Signals
    - Evidence Alignment

    ↓

    **Intent Matching**

    ↓

    **Explainable Ranking**

    ↓

    **Top Candidates**
    """)

    st.markdown("---")

    st.info(
        "Built for Redrob AI Candidate Discovery Challenge"
    )

# ==========================================
# HEADER
# ==========================================

st.markdown(
"""
# 🤖 Intelligent Candidate Discovery

### AI-Powered Talent Intelligence Platform

Find candidates using:

✅ Intent Understanding

✅ Evidence Alignment

✅ Credibility Analysis

✅ Behavioral Signals

instead of simple keyword matching.
"""
)

# ==========================================
# LOAD CANDIDATES
# ==========================================

@st.cache_data
def load_candidates():

    candidates = []

    with open(
        "data/candidates.jsonl",
        "r",
        encoding="utf-8"
    ) as f:

        for line in f:
            candidates.append(
                json.loads(line)
            )

    return candidates

# ==========================================
# FILE UPLOAD
# ==========================================

uploaded_file = st.file_uploader(
    "📄 Upload Job Description (.docx)",
    type=["docx"]
)

# ==========================================
# MAIN APP
# ==========================================

if uploaded_file:

    doc = Document(uploaded_file)

    jd_text = "\n".join(
        p.text
        for p in doc.paragraphs
    )

    st.subheader("📄 Job Description")

    st.text_area(
        "JD Preview",
        jd_text,
        height=250
    )

    if st.button("🚀 Find Best Candidates"):

        with st.spinner("Ranking candidates..."):

            candidates = load_candidates()

            jd_features = extract_jd_features(
                jd_text
            )

            jd_intent = extract_jd_intent(
                jd_text
            )

            submission_df = generate_submission(
                candidates,
                jd_features,
                jd_intent,
                top_k=100
            )

        st.success("Ranking Complete!")

        st.subheader("🧠 JD Intelligence")

        col1, col2 = st.columns(2)

        with col1:

            st.markdown("### Extracted Concepts")

            concepts = jd_features.get(
                "concepts",
                []
            )

            if concepts:

                for concept in concepts:
                    st.success(concept)

        with col2:

            st.markdown("### Intent Signals")

            for key, value in jd_intent.items():

                if value:
                    st.info(key)

        st.markdown("---")
        

        # ==================================
        # METRICS
        # ==================================

                
        # Dashboard Metrics

        st.subheader("📊 Dashboard")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Candidates Scanned",
            f"{len(candidates):,}"
        )

        col2.metric(
            "Top Matches",
            len(submission_df)
        )

        col3.metric(
            "Best Score",
            round(
                submission_df["score"].max(),
                2
            )
        )

        col4.metric(
            "Avg Top100 Score",
            round(
                submission_df["score"].mean(),
                2
            )
        )

        # =====================================
        # BEST MATCH
        # =====================================
        best = submission_df.iloc[0]

        st.subheader("🥇 Best Candidate")

        st.success(
            f"""
        ### {best['title']}

        **Candidate ID:** {best['candidate_id']}

        **Experience:** {best['experience']} years

        **Country:** {best['country']}

        **Match Score:** {best['score']}
        """
        )

        # =====================================
        # TOP TABLE
        # =====================================

        st.subheader("🏆 Top Ranked Candidates")

        st.dataframe(
            submission_df[
                [
                    "rank",
                    "title",
                    "experience",
                    "score"
                ]
            ],
            use_container_width=True
        )

        # =====================================
        # SCORE CHART
        # =====================================

        st.subheader("📈 Top Candidate Scores")

        st.bar_chart(
            submission_df.head(20)
            .set_index("candidate_id")["score"]
        )

        # =====================================
        # CANDIDATE PROFILES
        # =====================================

        st.subheader("🔍 Top Candidate Profiles")

        for _, row in submission_df.head(10).iterrows():

            with st.expander(
                f"🏆 Rank #{row['rank']} | {row['title']} | Score {row['score']}"
            ):

                c1, c2, c3 = st.columns(3)

                with c1:
                    st.metric(
                        "Match Score",
                        row["score"]
                    )

                with c2:
                    st.metric(
                        "Experience",
                        row["experience"]
                    )

                with c3:
                    st.metric(
                        "Country",
                        row["country"]
                    )

                st.write(
                    f"**Candidate ID:** {row['candidate_id']}"
                )

                st.write(
                    f"**Current Title:** {row['title']}"
                )

                st.write("### Why Selected")

                st.success(
                    row["reason"]
                )

        # =====================================
        # DOWNLOAD
        # =====================================

        csv = submission_df.to_csv(
            index=False
        )

        st.download_button(
            label="⬇ Download Ranked Candidates",
            data=csv,
            file_name="top_candidates.csv",
            mime="text/csv"
        )


        st.subheader("⚙️ Ranking Logic")

        st.code(
        """
        Final Score =

        JD Match
        + Intent Match
        + Evidence Alignment
        + Credibility
        + Hireability
        + Experience Fit
        - Penalties
        """
        )
        # =====================================
        # FOOTER
        # =====================================

        st.markdown("---")

        st.markdown(
        """
        ### 🚀 Ranking Pipeline

        JD Understanding
        → Intent Extraction
        → Evidence Alignment
        → Behavioral Signals
        → Hireability
        → Final Ranking

        Built for the Redrob AI Candidate Discovery Challenge.
        """
        )

