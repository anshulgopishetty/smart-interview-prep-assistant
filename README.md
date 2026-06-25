# 🎯 Smart Interview Prep Assistant

A fully offline, AI-powered interview preparation web application built with Python and Streamlit. Upload your resume, select a target role, and practice with personalised interview questions — with real-time scoring and feedback.

> **No OpenAI. No API keys. No internet required after installation.**

---

## 📸 Screenshots

### Resume Upload
Upload your resume in PDF or TXT format. The application automatically extracts your technical skills and personalizes the interview experience.

![Resume Upload](screenshots/upload_resume.png)

### Interview Setup
Select your target job role, interview difficulty, interview type, and number of questions before starting the mock interview.

![Interview Setup](screenshots/setup_interview-1.png)

### Interview Configuration
Review and customize your interview settings before beginning the interview session.

![Interview Configuration](screenshots/setup_interview-2.png)

### Ready to Begin
Confirm your interview settings and launch the mock interview.

![Interview Ready](screenshots/setup_interview-3.png)

### Mock Interview
Answer role-specific interview questions one at a time and receive instant evaluation with personalized feedback.

![Mock Interview](screenshots/mock_interview.png)

### Performance Dashboard
Track your interview readiness score, category-wise performance, strengths, weaknesses, and personalized improvement suggestions through an interactive dashboard.

![Performance Dashboard](screenshots/dashboard.png)

### Download Report
Export your complete interview performance report as a professional PDF or TXT document.

![Download Report](screenshots/download_report.png)

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 📄 Resume Upload | Upload PDF or TXT resumes for skill extraction |
| 🧠 Resume Parsing | Automatically detect technical skills from resumes |
| 💼 Role-Based Interviews | Generate interview questions for multiple job roles |
| 🎯 Difficulty Levels | Beginner, Intermediate, and Advanced interview modes |
| 🎤 Mock Interview | Practice answering one question at a time |
| 📊 Answer Evaluation | Score answers using rule-based evaluation |
| 📈 Performance Dashboard | Interactive analytics and interview readiness score |
| 💡 Personalized Feedback | Receive improvement suggestions after every interview |
| 📋 Interview Reports | Download detailed PDF and TXT interview reports |
| 🌙 Modern UI | Responsive Streamlit interface with interactive dashboards |

---

## 🚀 Getting Started

### 1. Clone or download the project

```bash
git clone https://github.com/yourusername/ai-interview-prep-assistant.git
cd ai-interview-prep-assistant
```

### 2. Create a virtual environment (recommended)

```bash
python -m venv venv

# Windows
venv\Scripts\activate

# macOS / Linux
source venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the app

```bash
streamlit run app.py
```

The app will open automatically at `http://localhost:8501`

---

## 📁 Project Structure

```
ai-interview-prep-assistant/
│
├── app.py                        ← Streamlit entry point, page routing
│
├── components/
│   ├── resume_upload.py          ← Upload UI + skill display
│   ├── question_generator.py     ← Role/difficulty selector + question preview
│   ├── mock_interview.py         ← One-at-a-time Q&A with word counter
│   ├── dashboard.py              ← Plotly charts + readiness summary
│   └── report.py                 ← TXT and PDF report generation
│
├── core/
│   ├── resume_parser.py          ← PDF/TXT text extraction (pdfplumber)
│   ├── skill_extractor.py        ← Keyword skill detection
│   ├── question_bank.py          ← 64 categorised interview questions
│   ├── answer_evaluator.py       ← 4-signal scoring engine
│   └── feedback_engine.py        ← Improvement suggestion templates
│
├── utils/
│   ├── constants.py              ← All app-wide constants (roles, weights, etc.)
│   └── helpers.py                ← Reusable utility functions
│
├── assets/
│   └── style.css                 ← Custom Streamlit CSS
│
├── sample_data/
│   ├── sample_resume.txt         ← Demo resume for testing
│   └── sample_questions.json     ← Exported question bank reference
│
├── screenshots/                  ← Add your screenshots here
├── requirements.txt
└── README.md
```

---

## 🎓 How the Scoring Works

Each answer is scored on **4 signals** totalling 100 points:

| Signal | Points | How it's measured |
|--------|--------|-------------------|
| **Keyword Coverage** | 40 | % of expected question keywords found in answer |
| **Answer Length** | 20 | Word count bands (10→0, 30→8, 60→14, 120→18, 120+→20) |
| **Role Relevance** | 25 | Role-specific terms matched (capped at 5 unique terms) |
| **Clarity & Structure** | 15 | Structure words + example phrases + tool mentions (5 pts each) |

**Score bands:**

| Score | Label |
|-------|-------|
| 0–40 | Needs Work |
| 41–60 | Developing |
| 61–80 | Good |
| 81–100 | Excellent |

---

## 🧠 How Question Generation Works

1. User selects a **role** → role-specific category weights are loaded from `constants.py`
2. User selects **difficulty** (Beginner / Intermediate / Advanced) → filters the question bank
3. User's **resume skills** are detected → questions matching those skills are prioritised
4. Questions are sampled per category according to weights, shuffled, and limited to 10

**Example weights for Python Developer:**

| Category | Questions |
|----------|-----------|
| Python | 4 |
| SQL | 1 |
| ML | 1 |
| Projects | 3 |
| Behavioral | 1 |

---

## 🎯 Supported Roles

| Role | Focus Areas |
|------|-------------|
| Python Developer | Python, Projects, SQL |
| Data Analyst | SQL, Projects, Python |
| Machine Learning Engineer | ML, Python, Projects |
| Software Developer | Projects, Python, SQL |
| SQL Developer | SQL, Projects, Behavioral |

---

## 📦 Dependencies

| Package | Version | Purpose |
|---------|---------|---------|
| streamlit | ≥1.32.0 | Web UI framework |
| pandas | ≥2.0.0 | Data handling |
| plotly | ≥5.18.0 | Interactive charts |
| pdfplumber | ≥0.10.0 | PDF text extraction |
| fpdf2 | ≥2.7.0 | PDF report generation |

---

## 📸 Suggested Screenshots to Capture

Take these screenshots after running the app for your GitHub portfolio:

1. **Resume Upload** — Upload the sample resume and take a screenshot showing detected skills
2. **Role Selection** — Show the role dropdown and question distribution expander
3. **Mock Interview** — Show a question card with a typed answer and word counter
4. **Dashboard** — Show all 3 charts (bar, radar, stacked bar) and the feedback section
5. **Report Preview** — Show the report download page with a generated TXT preview

---

## 🔧 Troubleshooting

**PDF shows no extracted text?**
- If your PDF is scanned/image-based, text extraction won't work.
- Solution: copy-paste your resume into a `.txt` file and upload that instead.

**fpdf2 not found when generating PDF?**
```bash
pip install fpdf2
```

**App crashes on startup?**
- Make sure you're running from the project root: `streamlit run app.py`
- Check all packages are installed: `pip install -r requirements.txt`

**Module not found errors?**
- You must run `streamlit run app.py` from inside the `ai-interview-prep-assistant/` folder.

---

## 🤝 Contributing

This is a portfolio project. To extend it:

- Add more questions to `core/question_bank.py` — just follow the existing dict format
- Add new roles in `utils/constants.py` under `ROLES` and `ROLE_QUESTION_WEIGHTS`
- Improve the scoring logic in `core/answer_evaluator.py`
- Add new feedback templates in `core/feedback_engine.py`

---

## 📄 License

MIT License — free to use, modify, and distribute.

---

## 👩‍💻 Built With

- **Python 3.10+**
- **Streamlit** — UI framework
- **Plotly** — Data visualisation
- **Pandas** — Data handling
- **pdfplumber** — PDF parsing
- **fpdf2** — PDF generation
- **Rule-based AI** — No external APIs, no OpenAI, fully offline

---

*Built as a portfolio project to demonstrate Python, Streamlit, and software architecture skills.*
