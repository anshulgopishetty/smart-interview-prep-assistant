# utils/helpers.py
# Small reusable helper functions used across the project.
# Keep these simple and well-commented so they're easy to understand.

import re
import math
from datetime import datetime
from utils.constants import SCORE_BANDS


def clean_text(text: str) -> str:
    """
    Remove extra whitespace and normalize line breaks from extracted text.
    Useful after pulling text out of a PDF.
    """
    if not text:
        return ""
    # Replace multiple spaces/tabs with a single space
    text = re.sub(r"[ \t]+", " ", text)
    # Replace 3+ newlines with 2 (preserve paragraph breaks but remove excess)
    text = re.sub(r"\n{3,}", "\n\n", text)
    return text.strip()


def count_words(text: str) -> int:
    """Return the number of words in a text string."""
    if not text or not text.strip():
        return 0
    return len(text.split())


def truncate_text(text: str, max_chars: int = 300) -> str:
    """
    Shorten a text string to max_chars characters.
    Adds '...' at the end if truncated.
    """
    if len(text) <= max_chars:
        return text
    return text[:max_chars].rstrip() + "..."


def get_score_label(score: int) -> tuple:
    """
    Given a numeric score 0-100, return (label, color_hex).
    Example: get_score_label(75) → ("Good", "#1D9E75")
    """
    for low, high, label, color in SCORE_BANDS:
        if low <= score <= high:
            return label, color
    return "Needs Work", "#E24B4A"


def format_score_percentage(score: int) -> str:
    """Format a score as a percentage string. Example: 75 → '75%'"""
    return f"{score}%"


def get_current_timestamp() -> str:
    """Return a formatted timestamp string for reports."""
    return datetime.now().strftime("%B %d, %Y at %I:%M %p")


def get_date_string() -> str:
    """Return just the date. Example: 'June 15, 2025'"""
    return datetime.now().strftime("%B %d, %Y")


def calculate_average(scores: list) -> float:
    """
    Calculate the average of a list of numbers.
    Returns 0.0 if the list is empty.
    """
    if not scores:
        return 0.0
    return round(sum(scores) / len(scores), 1)


def find_strong_and_weak_categories(category_scores: dict) -> tuple:
    """
    Given a dict of {category: average_score}, return:
    - strong_areas: list of categories scoring above 65
    - weak_areas: list of categories scoring below 50

    Example:
        category_scores = {"python": 80, "sql": 40, "behavioral": 70}
        → (["python", "behavioral"], ["sql"])
    """
    strong = [cat for cat, score in category_scores.items() if score >= 65]
    weak   = [cat for cat, score in category_scores.items() if score < 50]
    return strong, weak


def normalize_text_for_matching(text: str) -> str:
    """
    Lowercase and strip punctuation for keyword matching.
    Example: "Python, Pandas!" → "python pandas"
    """
    text = text.lower()
    text = re.sub(r"[^\w\s]", " ", text)
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def split_into_sentences(text: str) -> list:
    """Split text into sentences on '.', '!', '?'."""
    sentences = re.split(r"[.!?]+", text)
    return [s.strip() for s in sentences if s.strip()]


def safe_divide(numerator: float, denominator: float, default: float = 0.0) -> float:
    """Division that returns `default` instead of crashing on zero."""
    if denominator == 0:
        return default
    return numerator / denominator


def clamp(value: float, min_val: float, max_val: float) -> float:
    """Keep a value inside [min_val, max_val]."""
    return max(min_val, min(max_val, value))


def build_session_summary(session_state) -> dict:
    """
    Pull all interview results from Streamlit session_state and return
    a clean summary dictionary for use in the dashboard and report.

    Expected session_state keys:
        - questions: list of question dicts
        - answers: dict of {question_index: answer_text}
        - scores: dict of {question_index: score_int}
        - selected_role: str
        - difficulty: str
        - detected_skills: list
    """
    questions  = session_state.get("questions", [])
    answers    = session_state.get("answers", {})
    scores     = session_state.get("scores", {})

    total_questions = len(questions)
    answered        = len(answers)
    all_scores      = list(scores.values())
    avg_score       = calculate_average(all_scores)

    # Build per-category scores
    category_scores_raw = {}  # {category: [score1, score2, ...]}
    for i, q in enumerate(questions):
        cat = q.get("category", "unknown")
        if i in scores:
            category_scores_raw.setdefault(cat, []).append(scores[i])

    category_averages = {
        cat: calculate_average(vals)
        for cat, vals in category_scores_raw.items()
    }

    strong_areas, weak_areas = find_strong_and_weak_categories(category_averages)

    return {
        "total_questions": total_questions,
        "answered":        answered,
        "all_scores":      all_scores,
        "avg_score":       avg_score,
        "category_averages": category_averages,
        "strong_areas":    strong_areas,
        "weak_areas":      weak_areas,
        "role":            session_state.get("selected_role", "Not selected"),
        "difficulty":      session_state.get("difficulty", "Not selected"),
        "detected_skills": session_state.get("detected_skills", []),
        "timestamp":       get_current_timestamp(),
    }
