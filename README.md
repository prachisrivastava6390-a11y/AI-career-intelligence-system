# 🚀 AI Career Intelligence System

A multi-module Generative AI web application built with **Streamlit**, **Groq API**, and **LLaMA 3** — designed to provide intelligent career guidance, hiring analysis, project reviews, and personalized recommendations.

---

## 🧩 Modules

### 1. 🧭 Career Copilot
Enter your career goal and get a structured AI-generated plan including:
- Career Summary
- Required Skills
- 30-Day Learning Plan
- Project Suggestions
- Job Role Suggestions
- Final Advice

### 2. 💼 Hiring Decision Engine
Paste a resume and job description — get instant AI recruiter analysis:
- Candidate Summary & Key Skills
- Missing Skills
- Job Match Score (out of 100)
- Strengths & Weaknesses
- Hiring Decision: Shortlist / Maybe / Reject
- Resume Improvement Suggestions

### 3. 🧪 Project Reviewer
Paste your project details or GitHub README and get:
- Project Summary & Score (out of 100)
- Strengths & Weaknesses
- Technical Improvement Suggestions
- Ready-to-use Resume Bullet Points
- Interview Explanation Guide

### 4. 🎯 Recommendation Engine
Paste your profile, skills, or interests and receive:
- Best Learning Resources
- Project Ideas tailored to you
- Best Job Roles to target
- Skills to Improve
- Personalized Action Plan

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Frontend | Streamlit |
| LLM | LLaMA 3.1 8B Instant (via Groq API) |
| Language | Python |
| Prompt Design | Structured multi-turn prompt engineering |
| Deployment | Streamlit Cloud |

---

## ⚙️ How to Run Locally

### 1. Clone the repo
```bash
git clone https://github.com/prachisrivastava6390-a11y/ai-career-intelligence-system.git
cd ai-career-intelligence-system
```

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Add your Groq API key
Create a `.streamlit/secrets.toml` file:
```toml
GROQ_API_KEY = "your_groq_api_key_here"
```

### 4. Run the app
```bash
streamlit run app.py
```

---

## 📦 Requirements

```
streamlit
groq
```

---

## 👩‍💻 Built By

**Prachi Srivastava** — Generative AI Engineer  
📧 prachisrivastava6390@gmail.com  
🔗 [LinkedIn](https://linkedin.com/in/prachi-srivastava-71b742269)  
🐙 [GitHub](https://github.com/prachisrivastava6390-a11y)

---

## 📄 License
MIT License
