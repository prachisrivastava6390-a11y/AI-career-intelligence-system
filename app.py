import streamlit as st
from rag import retrieve_context
from llm import generate_answer


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="AI Career Intelligence System",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 AI Career Intelligence System")
st.write("Welcome to your AI-powered career assistant!")

st.divider()

st.subheader("🎯 What can I help you with?")

option = st.selectbox(
    "Select an option:",
    [
        "Ask a Career Question",
        "Analyze My Resume",
        "Analyze a Job Description",
        "Get Career Recommendations",
        "Project Reviewer",
        "Hiring Decision Engine"
    ]
)

st.write("You selected:", option)

st.divider()


# ============================================================
# RESUME EXTRACTION FUNCTION
# ============================================================

def extract_resume_text(file):

    file_type = file.name.split(".")[-1].lower()

    if file_type == "pdf":

        from pypdf import PdfReader

        reader = PdfReader(file)

        text = ""

        for page in reader.pages:
            text += page.extract_text() or ""

        return text

    elif file_type == "docx":

        from docx import Document

        document = Document(file)

        text = ""

        for paragraph in document.paragraphs:
            text += paragraph.text + "\n"

        return text

    elif file_type == "txt":

        return file.read().decode("utf-8")

    return ""


# ============================================================
# MODULE 1
# ASK A CAREER QUESTION
# ============================================================

if option == "Ask a Career Question":

    st.subheader("💬 Ask Your Career Question")

    question = st.text_area(
        "Type your question:",
        placeholder="Example: What skills do I need to become an AI Engineer?"
    )

    if st.button("Ask Question"):

        if question.strip():

            context = retrieve_context(question)

            answer = generate_answer(
                context,
                question
            )

            st.write("Your question:", question)

            st.subheader("🤖 AI Answer")

            st.write(answer)

        else:

            st.warning("Please enter a question.")


# ============================================================
# MODULE 2
# ANALYZE MY RESUME
# ============================================================

elif option == "Analyze My Resume":

    st.subheader("📄 Upload Your Resume")

    resume = st.file_uploader(
        "Upload your resume",
        type=["pdf", "docx", "txt"]
    )

    if resume is not None:

        st.success(
            f"Resume uploaded successfully: {resume.name}"
        )

        resume_text = extract_resume_text(resume)

        if resume_text.strip():

            st.success("Resume text extracted successfully.")

            if st.button("Analyze Resume"):

                context = retrieve_context(
                    "skills required for AI ML and GenAI careers"
                )

                query = f"""
Analyze the following resume for an AI/ML/GenAI career.

Resume:

{resume_text}

Provide:

1. Overall resume assessment
2. Technical strengths
3. Missing or weak skills
4. Project assessment
5. Experience assessment
6. Recommended improvements
7. Overall suitability for AI/ML/GenAI roles
"""

                analysis = generate_answer(
                    context,
                    query
                )

                st.subheader("🤖 AI Resume Analysis")

                st.write(analysis)

        else:

            st.warning(
                "Could not extract readable text from the resume."
            )


# ============================================================
# MODULE 3
# ANALYZE A JOB DESCRIPTION
# ============================================================

elif option == "Analyze a Job Description":

    st.subheader("💼 Job Description Analyzer")

    job_description = st.text_area(
        "Paste the Job Description:",
        height=300,
        placeholder="""
Example:

We are looking for a Junior AI Engineer.

Requirements:
- Python
- Machine Learning
- SQL
- LangChain
- RAG
- LLM APIs
- Git
- Strong problem-solving skills
"""
    )

    st.subheader("📄 Optional: Upload Your Resume")

    resume = st.file_uploader(
        "Upload resume for job-resume matching",
        type=["pdf", "docx", "txt"],
        key="jd_resume"
    )

    if st.button("Analyze Job Description"):

        if not job_description.strip():

            st.warning(
                "Please paste a Job Description first."
            )

        else:

            resume_text = ""

            if resume is not None:

                resume_text = extract_resume_text(resume)

            context = retrieve_context(
                job_description
            )

            if resume_text.strip():

                query = f"""
Analyze this Job Description and compare it with the candidate's resume.

JOB DESCRIPTION:

{job_description}

CANDIDATE RESUME:

{resume_text}

Provide:

1. Job role summary
2. Required technical skills
3. Required soft skills
4. Important tools and technologies
5. Experience requirements
6. Resume-to-JD skill matches
7. Missing skills
8. Strongest matching areas
9. Recommended preparation areas
10. Overall job-fit assessment

Focus only on job-related qualifications.
"""

            else:

                query = f"""
Analyze the following Job Description for an AI/ML/GenAI candidate.

JOB DESCRIPTION:

{job_description}

Provide:

1. Job role summary
2. Required technical skills
3. Required soft skills
4. Tools and technologies
5. Experience requirements
6. Important responsibilities
7. Must-have skills
8. Nice-to-have skills
9. Suggested preparation areas
10. Recommended candidate profile

Focus only on job-related qualifications.
"""

            analysis = generate_answer(
                context,
                query
            )

            st.subheader("🤖 Job Description Analysis")

            st.write(analysis)


# ============================================================
# MODULE 4
# GET CAREER RECOMMENDATIONS
# ============================================================

elif option == "Get Career Recommendations":

    st.subheader("🚀 Career Recommendation Engine")

    target_role = st.text_input(
        "Target Career Role",
        placeholder="Example: GenAI Engineer"
    )

    current_skills = st.text_area(
        "Your Current Skills",
        placeholder="Example: Python, SQL, Machine Learning, Power BI, RAG"
    )

    experience = st.text_area(
        "Your Experience",
        placeholder="Describe your education, work experience, and projects."
    )

    career_goal = st.text_area(
        "Your Career Goal",
        placeholder="Example: I want to become a Junior GenAI Engineer."
    )

    if st.button("Generate Career Recommendations"):

        if not target_role.strip():

            st.warning(
                "Please enter your target career role."
            )

        elif not current_skills.strip():

            st.warning(
                "Please enter your current skills."
            )

        else:

            context = retrieve_context(
                f"career path skills roadmap for {target_role}"
            )

            query = f"""
Create a personalized career recommendation.

TARGET ROLE:
{target_role}

CURRENT SKILLS:
{current_skills}

EXPERIENCE:
{experience}

CAREER GOAL:
{career_goal}

Provide:

1. Current career position
2. Existing strengths
3. Skill gaps
4. Technical skills to learn
5. GenAI/AI concepts to learn
6. Projects to build
7. Recommended learning sequence
8. Interview preparation areas
9. Portfolio recommendations
10. Suggested next 30-day action plan
11. Long-term career roadmap

Make the recommendations practical and focused on the target role.
"""

            recommendations = generate_answer(
                context,
                query
            )

            st.subheader("🤖 Career Recommendations")

            st.write(recommendations)


# ============================================================
# MODULE 5
# PROJECT REVIEWER
# ============================================================

elif option == "Project Reviewer":

    st.subheader("🛠️ AI Project Reviewer")

    project_name = st.text_input(
        "Project Name",
        placeholder="Example: AI Resume Analyzer"
    )

    project_description = st.text_area(
        "Describe Your Project",
        height=250,
        placeholder="""
Explain what your project does,
what problem it solves,
and how users interact with it.
"""
    )

    technologies = st.text_input(
        "Technologies Used",
        placeholder="Example: Python, Streamlit, LangChain, FAISS, Groq"
    )

    project_features = st.text_area(
        "Main Features",
        placeholder="Example: Resume parsing, RAG, AI analysis, recommendations"
    )

    if st.button("Review Project"):

        if not project_name.strip():

            st.warning(
                "Please enter the project name."
            )

        elif not project_description.strip():

            st.warning(
                "Please describe your project."
            )

        else:

            context = retrieve_context(
                "AI ML GenAI project portfolio best practices"
            )

            query = f"""
Review the following AI/ML/GenAI project as a technical project reviewer.

PROJECT NAME:
{project_name}

PROJECT DESCRIPTION:
{project_description}

TECHNOLOGIES:
{technologies}

MAIN FEATURES:
{project_features}

Provide:

1. Project overview
2. Technical quality assessment
3. AI/ML/GenAI relevance
4. Architecture assessment
5. Strengths
6. Weaknesses
7. Missing features
8. Suggestions for improvement
9. Resume value
10. GitHub portfolio value
11. Interview discussion points
12. Overall project rating out of 10

Be constructive and technically specific.
"""

            review = generate_answer(
                context,
                query
            )

            st.subheader("🤖 Project Review")

            st.write(review)


# ============================================================
# MODULE 6
# HIRING DECISION ENGINE
# ============================================================

elif option == "Hiring Decision Engine":

    st.subheader("👔 Hiring Decision Support Engine")

    st.info(
        "This module provides job-related candidate evidence "
        "to support human review. Final hiring decisions should "
        "always be made by a qualified human reviewer."
    )

    job_description = st.text_area(
        "Paste Job Description",
        height=250,
        placeholder="Paste the complete job description here."
    )

    resume = st.file_uploader(
        "Upload Candidate Resume",
        type=["pdf", "docx", "txt"],
        key="hiring_resume"
    )

    if st.button("Evaluate Candidate-Job Fit"):

        if not job_description.strip():

            st.warning(
                "Please provide a Job Description."
            )

        elif resume is None:

            st.warning(
                "Please upload a candidate resume."
            )

        else:

            resume_text = extract_resume_text(resume)

            context = retrieve_context(
                job_description
            )

            query = f"""
Evaluate the candidate's job-related qualifications against
the provided Job Description.

JOB DESCRIPTION:

{job_description}

CANDIDATE RESUME:

{resume_text}

Provide a structured human-review assessment:

1. Required skills from the Job Description
2. Skills demonstrated by the candidate
3. Matching skills
4. Missing or unclear skills
5. Relevant experience
6. Relevant projects
7. Technical strengths
8. Technical gaps
9. Areas that should be verified during interview
10. Suggested interview questions
11. Overall job-related fit:
   - Strong Match
   - Partial Match
   - Weak Match

Do NOT use or infer protected or sensitive personal characteristics.
Do NOT make a final automated hiring decision.
Base the assessment only on job-related qualifications and
evidence provided in the resume.
"""

            evaluation = generate_answer(
                context,
                query
            )

            st.subheader(
                "🤖 Candidate-Job Fit Assessment"
            )

            st.write(evaluation)