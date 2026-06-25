# utils/constants.py
# Central place for all constants used across the app.
# If you want to add a new role or change scoring bands, edit this file.

# ─── Roles ───────────────────────────────────────────────────────────────────

ROLES = [
    "Python Developer",
    "Data Analyst",
    "Machine Learning Engineer",
    "Software Developer",
    "SQL Developer",
]

# ─── Difficulty levels ────────────────────────────────────────────────────────

DIFFICULTY_LEVELS = ["Beginner", "Intermediate", "Advanced"]

# ─── Question categories ──────────────────────────────────────────────────────

CATEGORIES = ["python", "sql", "ml", "projects", "behavioral"]

CATEGORY_LABELS = {
    "python":     "Python",
    "sql":        "SQL",
    "ml":         "Machine Learning",
    "projects":   "Project-Based",
    "behavioral": "Behavioral",
}

# ─── Role → category weight profiles ─────────────────────────────────────────
# Each value is the number of questions pulled from that category.
# Total always sums to 10 questions per session.

ROLE_QUESTION_WEIGHTS = {
    "Python Developer": {
        "python": 4, "sql": 1, "ml": 1, "projects": 3, "behavioral": 1,
    },
    "Data Analyst": {
        "python": 1, "sql": 4, "ml": 1, "projects": 3, "behavioral": 1,
    },
    "Machine Learning Engineer": {
        "python": 2, "sql": 1, "ml": 4, "projects": 2, "behavioral": 1,
    },
    "Software Developer": {
        "python": 3, "sql": 1, "ml": 1, "projects": 4, "behavioral": 1,
    },
    "SQL Developer": {
        "python": 1, "sql": 5, "ml": 1, "projects": 2, "behavioral": 1,
    },
}

# ─── Role-specific relevance terms (used in Signal 3 scoring) ─────────────────
# These are terms the evaluator looks for to decide if an answer is relevant
# to the user's target role.

ROLE_RELEVANCE_TERMS = {
    "Python Developer": [
        "function", "class", "module", "exception", "decorator", "list",
        "dict", "tuple", "set", "loop", "import", "library", "pip",
        "virtual environment", "pep8", "pytest", "debugging",
    ],
    "Data Analyst": [
        "data", "analysis", "visualization", "dashboard", "report",
        "excel", "sql", "query", "pandas", "chart", "insight",
        "trend", "metric", "kpi", "filter", "pivot", "aggregate",
    ],
    "Machine Learning Engineer": [
        "model", "training", "accuracy", "dataset", "feature", "label",
        "algorithm", "neural network", "overfitting", "validation",
        "prediction", "classification", "regression", "clustering",
        "loss", "gradient", "epoch", "hyperparameter",
    ],
    "Software Developer": [
        "function", "algorithm", "data structure", "api", "rest",
        "database", "git", "version control", "testing", "debugging",
        "design pattern", "object oriented", "scalability", "deployment",
        "code review", "documentation", "refactoring",
    ],
    "SQL Developer": [
        "query", "join", "table", "index", "view", "stored procedure",
        "primary key", "foreign key", "aggregate", "group by", "where",
        "subquery", "cte", "transaction", "normalization", "schema",
        "constraint", "trigger",
    ],
}

# ─── Scoring configuration ────────────────────────────────────────────────────

SCORE_WEIGHTS = {
    "keyword_coverage": 40,   # Signal 1 – how many question keywords appear
    "answer_length":    20,   # Signal 2 – word count bands
    "relevance":        25,   # Signal 3 – role-specific term matches
    "clarity":          15,   # Signal 4 – structural language indicators
}

# Word count → length score mapping
LENGTH_SCORE_BANDS = [
    (0,   10,  0),   # (min_words, max_words, points)
    (11,  30,  8),
    (31,  60,  14),
    (61,  120, 18),
    (121, 9999, 20),
]

# Clarity indicator phrases → points each
CLARITY_INDICATORS = {
    "example_phrases": {
        "patterns": ["for example", "for instance", "such as", "e.g.", "like when"],
        "points": 5,
    },
    "structure_phrases": {
        "patterns": ["first", "second", "third", "finally", "then", "next",
                     "step 1", "step 2", "1.", "2.", "3."],
        "points": 5,
    },
    "tool_mentions": {
        # If any of these appear it means they named a real tool
        "patterns": [
            "python", "pandas", "numpy", "matplotlib", "seaborn", "plotly",
            "sklearn", "scikit-learn", "tensorflow", "pytorch", "keras",
            "sql", "mysql", "postgresql", "sqlite", "mongodb",
            "git", "github", "docker", "aws", "azure", "gcp",
            "flask", "django", "fastapi", "streamlit",
            "jupyter", "vs code", "pycharm",
        ],
        "points": 5,
    },
}

# Score band labels
SCORE_BANDS = [
    (0,  40,  "Needs Work",  "#E24B4A"),
    (41, 60,  "Developing",  "#EF9F27"),
    (61, 80,  "Good",        "#1D9E75"),
    (81, 100, "Excellent",   "#534AB7"),
]

# ─── Skill keywords for resume extraction ─────────────────────────────────────
# The skill extractor scans the resume for these terms.

SKILL_KEYWORDS = {
    "python_skills": [
        "python", "pandas", "numpy", "matplotlib", "seaborn", "plotly",
        "flask", "django", "fastapi", "streamlit", "pytest", "pydantic",
        "asyncio", "multiprocessing", "celery", "sqlalchemy",
    ],
    "sql_skills": [
        "sql", "mysql", "postgresql", "sqlite", "oracle", "mssql",
        "sql server", "nosql", "mongodb", "redis", "cassandra",
        "stored procedure", "query optimization", "indexing",
    ],
    "ml_skills": [
        "machine learning", "deep learning", "neural network",
        "scikit-learn", "sklearn", "tensorflow", "pytorch", "keras",
        "nlp", "computer vision", "classification", "regression",
        "clustering", "random forest", "xgboost", "gradient boosting",
        "feature engineering", "model deployment", "mlflow",
    ],
    "data_skills": [
        "data analysis", "data visualization", "data cleaning",
        "etl", "data pipeline", "tableau", "power bi", "excel",
        "spark", "hadoop", "airflow", "dbt", "looker",
    ],
    "dev_skills": [
        "git", "github", "docker", "kubernetes", "aws", "azure", "gcp",
        "linux", "bash", "rest api", "graphql", "microservices",
        "ci/cd", "agile", "scrum", "jira", "unit testing",
    ],
    "general_skills": [
        "object oriented", "oop", "functional programming",
        "data structures", "algorithms", "design patterns",
        "problem solving", "debugging", "code review",
    ],
}

# ─── Feedback template keys ───────────────────────────────────────────────────

FEEDBACK_TYPES = [
    "add_examples",
    "explain_concepts",
    "mention_tools",
    "structured_answer",
    "technical_keywords",
    "more_detail",
    "good_answer",
    "excellent_answer",
]

# ─── App display settings ─────────────────────────────────────────────────────

APP_NAME = "Smart Interview Prep Assistant"
APP_ICON = "🎯"
APP_VERSION = "1.0.0"

DEFAULT_NUM_QUESTIONS = 10
MAX_QUESTIONS = 15
