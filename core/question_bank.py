# core/question_bank.py
# The full question bank for the Smart Interview Prep Assistant.
# Each question is a dict with these keys:
#   - question:   the interview question string
#   - difficulty: "beginner" | "intermediate" | "advanced"
#   - category:   "python" | "sql" | "ml" | "projects" | "behavioral"
#   - keywords:   list of expected answer keywords (used by the evaluator)
#   - roles:      list of roles this question is particularly relevant for


QUESTION_BANK = {

    # ─────────────────────────────────────────────────────────────────────────
    # PYTHON QUESTIONS
    # ─────────────────────────────────────────────────────────────────────────
    "python": [
        # ── Beginner ──────────────────────────────────────────────────────────
        {
            "question": "What are the main differences between a list and a tuple in Python?",
            "difficulty": "beginner",
            "category": "python",
            "keywords": ["mutable", "immutable", "list", "tuple", "brackets", "parentheses",
                         "change", "modify", "faster", "hashable"],
            "roles": ["Python Developer", "Software Developer", "Data Analyst"],
        },
        {
            "question": "What is a Python dictionary and how do you access values from it?",
            "difficulty": "beginner",
            "category": "python",
            "keywords": ["dictionary", "key", "value", "dict", "access", "bracket",
                         "get", "key-value", "pair"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "Explain the difference between '==' and 'is' in Python.",
            "difficulty": "beginner",
            "category": "python",
            "keywords": ["equality", "identity", "value", "object", "memory",
                         "reference", "same", "compare"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "What are Python's built-in data types? Give examples of each.",
            "difficulty": "beginner",
            "category": "python",
            "keywords": ["int", "float", "string", "list", "tuple", "dict", "set",
                         "bool", "bytes", "type"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "How do you handle errors in Python? What is a try-except block?",
            "difficulty": "beginner",
            "category": "python",
            "keywords": ["try", "except", "exception", "error", "finally", "raise",
                         "handle", "catch", "block"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "What is the difference between a function and a method in Python?",
            "difficulty": "beginner",
            "category": "python",
            "keywords": ["function", "method", "class", "object", "self", "def",
                         "instance", "call", "bound"],
            "roles": ["Python Developer", "Software Developer"],
        },
        # ── Intermediate ──────────────────────────────────────────────────────
        {
            "question": "What is a Python decorator and how do you write one?",
            "difficulty": "intermediate",
            "category": "python",
            "keywords": ["decorator", "wrapper", "function", "@", "higher-order",
                         "modify", "behaviour", "functools", "wraps"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "Explain list comprehensions in Python. When would you use them?",
            "difficulty": "intermediate",
            "category": "python",
            "keywords": ["list comprehension", "concise", "loop", "filter",
                         "readable", "expression", "bracket", "condition"],
            "roles": ["Python Developer", "Data Analyst", "Software Developer"],
        },
        {
            "question": "What is a generator in Python and how does it differ from a list?",
            "difficulty": "intermediate",
            "category": "python",
            "keywords": ["generator", "yield", "lazy", "memory", "iterator",
                         "next", "efficient", "stream"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "What are *args and **kwargs in Python functions?",
            "difficulty": "intermediate",
            "category": "python",
            "keywords": ["args", "kwargs", "variable", "arguments", "positional",
                         "keyword", "tuple", "dictionary", "unpack"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "How does Python manage memory? Explain garbage collection.",
            "difficulty": "intermediate",
            "category": "python",
            "keywords": ["memory", "garbage collection", "reference counting",
                         "gc", "heap", "object", "deallocate", "cycle"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "What are Python modules and packages? How do you import them?",
            "difficulty": "intermediate",
            "category": "python",
            "keywords": ["module", "package", "import", "from", "as", "__init__",
                         "namespace", "pip", "library"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "Explain object-oriented programming concepts in Python with examples.",
            "difficulty": "intermediate",
            "category": "python",
            "keywords": ["class", "object", "inheritance", "encapsulation",
                         "polymorphism", "method", "self", "__init__", "attribute"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "What is the difference between shallow copy and deep copy in Python?",
            "difficulty": "intermediate",
            "category": "python",
            "keywords": ["shallow", "deep", "copy", "nested", "reference",
                         "independent", "object", "mutable", "copy module"],
            "roles": ["Python Developer", "Software Developer"],
        },
        # ── Advanced ──────────────────────────────────────────────────────────
        {
            "question": "What are metaclasses in Python and when would you use them?",
            "difficulty": "advanced",
            "category": "python",
            "keywords": ["metaclass", "type", "class creation", "customize",
                         "__new__", "__init__", "instance", "framework", "ORM"],
            "roles": ["Python Developer"],
        },
        {
            "question": "Explain Python's GIL (Global Interpreter Lock) and its implications.",
            "difficulty": "advanced",
            "category": "python",
            "keywords": ["GIL", "global interpreter lock", "thread", "concurrency",
                         "multiprocessing", "CPU-bound", "IO-bound", "performance"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "How do you write unit tests in Python? Describe your testing approach.",
            "difficulty": "advanced",
            "category": "python",
            "keywords": ["unit test", "pytest", "unittest", "mock", "assert",
                         "fixture", "test case", "coverage", "TDD"],
            "roles": ["Python Developer", "Software Developer"],
        },
    ],

    # ─────────────────────────────────────────────────────────────────────────
    # SQL QUESTIONS
    # ─────────────────────────────────────────────────────────────────────────
    "sql": [
        # ── Beginner ──────────────────────────────────────────────────────────
        {
            "question": "What is the difference between WHERE and HAVING in SQL?",
            "difficulty": "beginner",
            "category": "sql",
            "keywords": ["where", "having", "filter", "aggregate", "group by",
                         "rows", "condition", "before", "after"],
            "roles": ["SQL Developer", "Data Analyst", "Python Developer"],
        },
        {
            "question": "Explain the different types of JOINs in SQL with examples.",
            "difficulty": "beginner",
            "category": "sql",
            "keywords": ["inner join", "left join", "right join", "full join",
                         "outer", "match", "null", "combine", "table"],
            "roles": ["SQL Developer", "Data Analyst", "Python Developer"],
        },
        {
            "question": "What is a primary key and a foreign key? How are they related?",
            "difficulty": "beginner",
            "category": "sql",
            "keywords": ["primary key", "foreign key", "unique", "reference",
                         "constraint", "relationship", "table", "integrity"],
            "roles": ["SQL Developer", "Data Analyst"],
        },
        {
            "question": "What are aggregate functions in SQL? Give examples.",
            "difficulty": "beginner",
            "category": "sql",
            "keywords": ["count", "sum", "avg", "min", "max", "aggregate",
                         "group by", "function", "column"],
            "roles": ["SQL Developer", "Data Analyst"],
        },
        {
            "question": "What is the difference between DELETE, TRUNCATE, and DROP in SQL?",
            "difficulty": "beginner",
            "category": "sql",
            "keywords": ["delete", "truncate", "drop", "rows", "table",
                         "rollback", "structure", "data", "permanent"],
            "roles": ["SQL Developer", "Data Analyst"],
        },
        {
            "question": "How do you sort query results in SQL? Explain ORDER BY.",
            "difficulty": "beginner",
            "category": "sql",
            "keywords": ["order by", "asc", "desc", "ascending", "descending",
                         "sort", "column", "result", "output"],
            "roles": ["SQL Developer", "Data Analyst"],
        },
        # ── Intermediate ──────────────────────────────────────────────────────
        {
            "question": "What is a subquery in SQL? When would you use one instead of a JOIN?",
            "difficulty": "intermediate",
            "category": "sql",
            "keywords": ["subquery", "nested", "inner query", "select", "where",
                         "correlated", "exists", "join", "readable"],
            "roles": ["SQL Developer", "Data Analyst"],
        },
        {
            "question": "Explain what a CTE (Common Table Expression) is and its advantages.",
            "difficulty": "intermediate",
            "category": "sql",
            "keywords": ["cte", "common table expression", "with", "readable",
                         "recursive", "temporary", "reuse", "query", "modular"],
            "roles": ["SQL Developer", "Data Analyst"],
        },
        {
            "question": "What are window functions in SQL? Give an example using ROW_NUMBER or RANK.",
            "difficulty": "intermediate",
            "category": "sql",
            "keywords": ["window function", "over", "partition by", "row_number",
                         "rank", "lag", "lead", "running total", "analytic"],
            "roles": ["SQL Developer", "Data Analyst"],
        },
        {
            "question": "What is database normalization? Explain 1NF, 2NF, and 3NF.",
            "difficulty": "intermediate",
            "category": "sql",
            "keywords": ["normalization", "1nf", "2nf", "3nf", "redundancy",
                         "dependency", "atomic", "primary key", "table design"],
            "roles": ["SQL Developer"],
        },
        {
            "question": "What is an index in SQL and how does it improve query performance?",
            "difficulty": "intermediate",
            "category": "sql",
            "keywords": ["index", "performance", "search", "b-tree", "lookup",
                         "scan", "slow", "faster", "column", "composite"],
            "roles": ["SQL Developer", "Data Analyst"],
        },
        {
            "question": "How would you find duplicate records in a SQL table?",
            "difficulty": "intermediate",
            "category": "sql",
            "keywords": ["duplicate", "group by", "having", "count", "distinct",
                         "cte", "row_number", "partition", "identify"],
            "roles": ["SQL Developer", "Data Analyst"],
        },
        # ── Advanced ──────────────────────────────────────────────────────────
        {
            "question": "What is query optimization? How would you optimize a slow SQL query?",
            "difficulty": "advanced",
            "category": "sql",
            "keywords": ["explain", "execution plan", "index", "avoid select star",
                         "join order", "statistics", "cache", "partition", "optimize"],
            "roles": ["SQL Developer"],
        },
        {
            "question": "Explain ACID properties in a database transaction.",
            "difficulty": "advanced",
            "category": "sql",
            "keywords": ["acid", "atomicity", "consistency", "isolation",
                         "durability", "transaction", "commit", "rollback", "integrity"],
            "roles": ["SQL Developer"],
        },
        {
            "question": "What is the difference between a stored procedure and a function in SQL?",
            "difficulty": "advanced",
            "category": "sql",
            "keywords": ["stored procedure", "function", "return", "call",
                         "side effect", "select", "execute", "parameter", "reuse"],
            "roles": ["SQL Developer"],
        },
    ],

    # ─────────────────────────────────────────────────────────────────────────
    # MACHINE LEARNING QUESTIONS
    # ─────────────────────────────────────────────────────────────────────────
    "ml": [
        # ── Beginner ──────────────────────────────────────────────────────────
        {
            "question": "What is the difference between supervised and unsupervised learning?",
            "difficulty": "beginner",
            "category": "ml",
            "keywords": ["supervised", "unsupervised", "label", "target",
                         "classification", "regression", "clustering", "data", "train"],
            "roles": ["Machine Learning Engineer", "Data Analyst"],
        },
        {
            "question": "What is overfitting and how do you prevent it?",
            "difficulty": "beginner",
            "category": "ml",
            "keywords": ["overfitting", "training", "test", "regularization",
                         "dropout", "cross-validation", "generalize", "noise", "bias"],
            "roles": ["Machine Learning Engineer"],
        },
        {
            "question": "What is a train-test split and why do we use it?",
            "difficulty": "beginner",
            "category": "ml",
            "keywords": ["train", "test", "split", "evaluate", "generalize",
                         "performance", "unseen", "validation", "ratio"],
            "roles": ["Machine Learning Engineer", "Data Analyst"],
        },
        {
            "question": "What are features and labels in machine learning?",
            "difficulty": "beginner",
            "category": "ml",
            "keywords": ["feature", "label", "input", "output", "target",
                         "column", "predict", "variable", "dataset"],
            "roles": ["Machine Learning Engineer", "Data Analyst"],
        },
        {
            "question": "What is the difference between classification and regression?",
            "difficulty": "beginner",
            "category": "ml",
            "keywords": ["classification", "regression", "discrete", "continuous",
                         "category", "value", "predict", "output", "label"],
            "roles": ["Machine Learning Engineer", "Data Analyst"],
        },
        # ── Intermediate ──────────────────────────────────────────────────────
        {
            "question": "Explain the bias-variance tradeoff in machine learning models.",
            "difficulty": "intermediate",
            "category": "ml",
            "keywords": ["bias", "variance", "tradeoff", "underfitting",
                         "overfitting", "error", "complexity", "balance", "model"],
            "roles": ["Machine Learning Engineer"],
        },
        {
            "question": "What is cross-validation and why is it important?",
            "difficulty": "intermediate",
            "category": "ml",
            "keywords": ["cross-validation", "k-fold", "fold", "evaluate",
                         "generalize", "split", "training", "validation", "reliable"],
            "roles": ["Machine Learning Engineer"],
        },
        {
            "question": "How does a Random Forest algorithm work?",
            "difficulty": "intermediate",
            "category": "ml",
            "keywords": ["random forest", "decision tree", "ensemble", "bagging",
                         "bootstrap", "majority vote", "feature", "split", "forest"],
            "roles": ["Machine Learning Engineer"],
        },
        {
            "question": "What is feature engineering? Give examples of techniques you have used.",
            "difficulty": "intermediate",
            "category": "ml",
            "keywords": ["feature engineering", "encoding", "normalization",
                         "scaling", "imputation", "one-hot", "binning", "transform"],
            "roles": ["Machine Learning Engineer", "Data Analyst"],
        },
        {
            "question": "How do you evaluate a classification model? Name at least 3 metrics.",
            "difficulty": "intermediate",
            "category": "ml",
            "keywords": ["accuracy", "precision", "recall", "f1", "roc", "auc",
                         "confusion matrix", "metric", "evaluate"],
            "roles": ["Machine Learning Engineer", "Data Analyst"],
        },
        {
            "question": "What is gradient descent and how does it work?",
            "difficulty": "intermediate",
            "category": "ml",
            "keywords": ["gradient descent", "loss", "minimize", "learning rate",
                         "iteration", "slope", "weight", "update", "converge"],
            "roles": ["Machine Learning Engineer"],
        },
        # ── Advanced ──────────────────────────────────────────────────────────
        {
            "question": "Explain how a neural network learns during training.",
            "difficulty": "advanced",
            "category": "ml",
            "keywords": ["neural network", "backpropagation", "loss", "weight",
                         "activation", "gradient", "epoch", "layer", "update"],
            "roles": ["Machine Learning Engineer"],
        },
        {
            "question": "What are the common techniques to handle imbalanced datasets?",
            "difficulty": "advanced",
            "category": "ml",
            "keywords": ["imbalanced", "smote", "oversampling", "undersampling",
                         "class weight", "resampling", "minority", "f1", "stratify"],
            "roles": ["Machine Learning Engineer"],
        },
        {
            "question": "How do you deploy a machine learning model to production?",
            "difficulty": "advanced",
            "category": "ml",
            "keywords": ["deploy", "api", "flask", "fastapi", "docker", "pickle",
                         "serialization", "endpoint", "serving", "monitoring"],
            "roles": ["Machine Learning Engineer"],
        },
        {
            "question": "What is regularization? Explain L1 vs L2 regularization.",
            "difficulty": "advanced",
            "category": "ml",
            "keywords": ["regularization", "l1", "l2", "lasso", "ridge",
                         "penalty", "overfit", "coefficient", "sparse"],
            "roles": ["Machine Learning Engineer"],
        },
    ],

    # ─────────────────────────────────────────────────────────────────────────
    # PROJECT-BASED QUESTIONS
    # ─────────────────────────────────────────────────────────────────────────
    "projects": [
        {
            "question": "Describe a technical project you built from scratch. What was your role?",
            "difficulty": "beginner",
            "category": "projects",
            "keywords": ["project", "built", "developed", "role", "technology",
                         "challenge", "solution", "team", "result"],
            "roles": ["Python Developer", "Data Analyst", "Machine Learning Engineer",
                      "Software Developer", "SQL Developer"],
        },
        {
            "question": "What tools and technologies did you use in your most recent project?",
            "difficulty": "beginner",
            "category": "projects",
            "keywords": ["tools", "technology", "stack", "library", "framework",
                         "database", "language", "used", "built"],
            "roles": ["Python Developer", "Data Analyst", "Software Developer"],
        },
        {
            "question": "Describe a time you had to clean and preprocess messy data. How did you approach it?",
            "difficulty": "intermediate",
            "category": "projects",
            "keywords": ["clean", "preprocess", "missing", "null", "duplicate",
                         "transform", "pandas", "data quality", "handle"],
            "roles": ["Data Analyst", "Machine Learning Engineer", "Python Developer"],
        },
        {
            "question": "Have you worked on a data visualization project? What did you build and why?",
            "difficulty": "beginner",
            "category": "projects",
            "keywords": ["visualization", "chart", "dashboard", "plotly",
                         "matplotlib", "insight", "audience", "interactive"],
            "roles": ["Data Analyst", "Python Developer"],
        },
        {
            "question": "Tell me about a project where you optimized performance or reduced runtime.",
            "difficulty": "intermediate",
            "category": "projects",
            "keywords": ["optimize", "performance", "speed", "runtime", "bottleneck",
                         "profiling", "refactor", "efficient", "reduce"],
            "roles": ["Python Developer", "Software Developer", "SQL Developer"],
        },
        {
            "question": "How did you handle version control and collaboration on a team project?",
            "difficulty": "beginner",
            "category": "projects",
            "keywords": ["git", "github", "branch", "merge", "pull request",
                         "commit", "collaborate", "review", "conflict"],
            "roles": ["Python Developer", "Software Developer", "Machine Learning Engineer"],
        },
        {
            "question": "Describe a project where you built or consumed a REST API.",
            "difficulty": "intermediate",
            "category": "projects",
            "keywords": ["api", "rest", "endpoint", "request", "response",
                         "json", "get", "post", "authentication", "flask", "fastapi"],
            "roles": ["Python Developer", "Software Developer"],
        },
        {
            "question": "Have you worked with a database in any of your projects? Describe how.",
            "difficulty": "intermediate",
            "category": "projects",
            "keywords": ["database", "sql", "query", "table", "schema",
                         "connection", "insert", "select", "storage"],
            "roles": ["SQL Developer", "Python Developer", "Data Analyst"],
        },
        {
            "question": "Walk me through how you would design a data pipeline from scratch.",
            "difficulty": "advanced",
            "category": "projects",
            "keywords": ["pipeline", "etl", "extract", "transform", "load",
                         "source", "destination", "schedule", "automate"],
            "roles": ["Data Analyst", "Machine Learning Engineer", "SQL Developer"],
        },
        {
            "question": "Describe the biggest technical challenge you faced in a project and how you solved it.",
            "difficulty": "intermediate",
            "category": "projects",
            "keywords": ["challenge", "problem", "debug", "solution", "research",
                         "error", "fix", "approach", "learned"],
            "roles": ["Python Developer", "Software Developer", "Data Analyst",
                      "Machine Learning Engineer", "SQL Developer"],
        },
        {
            "question": "Have you ever deployed an application or model? Describe the process.",
            "difficulty": "advanced",
            "category": "projects",
            "keywords": ["deploy", "server", "cloud", "docker", "heroku",
                         "aws", "environment", "production", "host"],
            "roles": ["Python Developer", "Software Developer", "Machine Learning Engineer"],
        },
    ],

    # ─────────────────────────────────────────────────────────────────────────
    # BEHAVIORAL QUESTIONS
    # ─────────────────────────────────────────────────────────────────────────
    "behavioral": [
        {
            "question": "Tell me about yourself and your journey into tech/data.",
            "difficulty": "beginner",
            "category": "behavioral",
            "keywords": ["background", "journey", "learn", "interest",
                         "experience", "skill", "goal", "started", "motivated"],
            "roles": ["Python Developer", "Data Analyst", "Machine Learning Engineer",
                      "Software Developer", "SQL Developer"],
        },
        {
            "question": "Where do you see yourself professionally in the next 3-5 years?",
            "difficulty": "beginner",
            "category": "behavioral",
            "keywords": ["goal", "future", "grow", "senior", "skill",
                         "career", "learn", "contribute", "plan"],
            "roles": ["Python Developer", "Data Analyst", "Machine Learning Engineer",
                      "Software Developer", "SQL Developer"],
        },
        {
            "question": "Describe a time you worked under a tight deadline. How did you manage it?",
            "difficulty": "beginner",
            "category": "behavioral",
            "keywords": ["deadline", "pressure", "prioritize", "manage",
                         "time", "deliver", "plan", "focus", "communicate"],
            "roles": ["Python Developer", "Data Analyst", "Machine Learning Engineer",
                      "Software Developer", "SQL Developer"],
        },
        {
            "question": "How do you handle receiving critical feedback on your work?",
            "difficulty": "beginner",
            "category": "behavioral",
            "keywords": ["feedback", "improve", "listen", "constructive",
                         "grow", "implement", "open", "change", "positive"],
            "roles": ["Python Developer", "Data Analyst", "Machine Learning Engineer",
                      "Software Developer", "SQL Developer"],
        },
        {
            "question": "Tell me about a time you learned a new technology quickly. How did you do it?",
            "difficulty": "intermediate",
            "category": "behavioral",
            "keywords": ["learn", "new", "documentation", "practice", "fast",
                         "project", "resource", "tutorial", "apply"],
            "roles": ["Python Developer", "Data Analyst", "Machine Learning Engineer",
                      "Software Developer", "SQL Developer"],
        },
        {
            "question": "How do you stay updated with the latest developments in your field?",
            "difficulty": "beginner",
            "category": "behavioral",
            "keywords": ["blog", "paper", "community", "newsletter", "github",
                         "course", "conference", "update", "learn"],
            "roles": ["Python Developer", "Data Analyst", "Machine Learning Engineer",
                      "Software Developer", "SQL Developer"],
        },
    ],
}


def get_all_questions() -> list:
    """Return every question in the bank as a flat list."""
    all_q = []
    for category_questions in QUESTION_BANK.values():
        all_q.extend(category_questions)
    return all_q


def get_questions_by_category(category: str) -> list:
    """Return all questions for a given category key."""
    return QUESTION_BANK.get(category, [])


def get_questions_by_difficulty(difficulty: str) -> list:
    """Return all questions matching a difficulty level (case-insensitive)."""
    difficulty = difficulty.lower()
    result = []
    for category_questions in QUESTION_BANK.values():
        for q in category_questions:
            if q["difficulty"] == difficulty:
                result.append(q)
    return result


def count_questions() -> dict:
    """Return a count of questions per category for debugging/display."""
    return {cat: len(qs) for cat, qs in QUESTION_BANK.items()}
