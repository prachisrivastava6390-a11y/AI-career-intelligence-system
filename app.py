import os
import streamlit as st
from groq import Groq

st.markdown("""
<style>

/* Fix background */
.stApp {
    background-color: #0E1117;
}

/* Fix all text */
.stApp, .stApp p, .stApp label {
    color: white;
}

/* Fix headings */
h1, h2, h3 {
    color: #00FFAA !important;
}

/* Fix textarea */
.stTextArea textarea {
    background-color: #262730;
    color: white !important;
    border-radius: 10px;
}

/* Fix placeholder text */
.stTextArea textarea::placeholder {
    color: #aaaaaa !important;
}

/* Fix button */
.stButton>button {
    background-color: #00FFAA;
    color: black;
    border-radius: 10px;
    height: 3em;
    width: 100%;
    font-size: 18px;
    font-weight: bold;
}

</style>
""", unsafe_allow_html=True)

client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

st.set_page_config(page_title="AI Career Intelligence System", layout="wide")

st.title("🚀 AI Career Intelligence System")
st.write("A multi-module AI system for career guidance, hiring analysis, project review, and recommendations.")

tab1, tab2, tab3, tab4 = st.tabs([
    "Career Copilot",
    "Hiring Decision Engine",
    "Project Reviewer",
    "Recommendation Engine"
])


def ask_ai(prompt):
    response = client.chat.completions.create(
        model="llama-3.1-8b-instant",
        messages=[
            {
                "role": "user",
                "content": prompt
            }
        ]
    )
    return response.choices[0].message.content


with tab1:
    st.header("🧭 AI Career Copilot")

    career_goal = st.text_area(
        "Describe your career goal",
        placeholder="Example: I want to become an AI Engineer at Google in 1 year."
    )

    if st.button("Generate Career Plan"):

        if career_goal.strip() == "":
            st.warning("Please enter your career goal")

        else:

            prompt = f"""
You are an AI career mentor.

User career goal:
{career_goal}

Give:
1. Career Summary
2. Required Skills
3. 30-Day Learning Plan
4. Project Suggestions
5. Job Role Suggestions
6. Final Advice
"""

            with st.spinner("Generating AI roadmap..."):
                result = ask_ai(prompt)

            st.subheader("📌 AI Career Roadmap")

            st.write(result)


with tab2:
    st.header("💼 AI Hiring Decision Engine")

    resume_text = st.text_area("Paste Resume")
    job_description = st.text_area("Paste Job Description")

    if st.button("Analyze Candidate Fit"):
        if resume_text.strip() == "" or job_description.strip() == "":
            st.warning("Please paste both Resume and Job Description")
        else:
            prompt = f"""
You are an AI recruiter.

Compare the candidate resume with the job description.

Resume:
{resume_text}

Job Description:
{job_description}

Give:
1. Candidate Summary
2. Key Skills Found
3. Missing Skills
4. Job Match Score out of 100
5. Strengths
6. Weaknesses
7. Final Hiring Decision: Shortlist / Maybe / Reject
8. Resume Improvement Suggestions
"""
            result = ask_ai(prompt)
            st.write(result)


with tab3:
    st.header("🧪 AI Project Reviewer")

    project_details = st.text_area("Paste your project details or GitHub README")

    if st.button("Review Project"):
        if project_details.strip() == "":
            st.warning("Please paste project details")
        else:
            prompt = f"""
You are a senior AI/ML project reviewer.

Review this project:

{project_details}

Give:
1. Project Summary
2. Strengths
3. Weaknesses
4. Technical Improvements
5. Resume Bullet Points
6. Interview Explanation
7. Project Score out of 100
"""
            result = ask_ai(prompt)
            st.write(result)


with tab4:
    st.header("🎯 AI Recommendation Intelligence Platform")

    user_profile = st.text_area("Paste user profile, interests, skills, or preferences")

    if st.button("Generate Recommendations"):
        if user_profile.strip() == "":
            st.warning("Please paste user profile")
        else:
            prompt = f"""
You are an AI recommendation system.

Based on this user profile:

{user_profile}

Recommend:
1. Best Learning Resources
2. Best Project Ideas
3. Best Job Roles
4. Best Skills to Improve
5. Personalized Action Plan
6. Final Recommendation
"""
            result = ask_ai(prompt)
            st.write(result)