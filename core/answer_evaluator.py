# core/answer_evaluator.py
# Rule-based answer evaluation engine.
# Scores each answer on 4 signals totalling 100 points.
# No AI APIs. No external calls. Fully offline.
#
# Signal breakdown:
#   Signal 1 – Keyword Coverage  (40 pts): question keywords found in answer
#   Signal 2 – Answer Length     (20 pts): word count bands
#   Signal 3 – Role Relevance    (25 pts): role-specific terms found
#   Signal 4 – Clarity           (15 pts): structural language indicators

from utils.constants import (
    SCORE_WEIGHTS,
    LENGTH_SCORE_BANDS,
    CLARITY_INDICATORS,
    ROLE_RELEVANCE_TERMS,
)
from utils.helpers import normalize_text_for_matching, count_words, clamp


# ─── Signal 1: Keyword Coverage (40 pts) ─────────────────────────────────────

def score_keyword_coverage(answer: str, question_keywords: list) -> dict:
    """
    Check how many of the expected answer keywords appear in the user's response.

    Args:
        answer:            the user's answer text
        question_keywords: list of expected keyword strings from the question bank

    Returns:
        {"score": int, "matched": list, "total": int, "ratio": float}
    """
    if not answer.strip() or not question_keywords:
        return {"score": 0, "matched": [], "total": len(question_keywords), "ratio": 0.0}

    normalized_answer = normalize_text_for_matching(answer)
    matched = []

    for keyword in question_keywords:
        kw_lower = keyword.lower()
        if kw_lower in normalized_answer:
            matched.append(keyword)

    total   = len(question_keywords)
    ratio   = len(matched) / total if total > 0 else 0.0
    points  = round(ratio * SCORE_WEIGHTS["keyword_coverage"])
    score   = clamp(points, 0, SCORE_WEIGHTS["keyword_coverage"])

    return {
        "score":   int(score),
        "matched": matched,
        "total":   total,
        "ratio":   round(ratio, 2),
    }


# ─── Signal 2: Answer Length (20 pts) ────────────────────────────────────────

def score_answer_length(answer: str) -> dict:
    """
    Award points based on word count of the answer.

    Args:
        answer: the user's answer text

    Returns:
        {"score": int, "word_count": int, "band": str}
    """
    word_count = count_words(answer)
    awarded    = 0
    band       = "Too short"

    for min_w, max_w, pts in LENGTH_SCORE_BANDS:
        if min_w <= word_count <= max_w:
            awarded = pts
            if word_count <= 10:
                band = "Very short (< 10 words)"
            elif word_count <= 30:
                band = "Short (11–30 words)"
            elif word_count <= 60:
                band = "Moderate (31–60 words)"
            elif word_count <= 120:
                band = "Good length (61–120 words)"
            else:
                band = "Detailed (120+ words)"
            break

    return {
        "score":      int(awarded),
        "word_count": word_count,
        "band":       band,
    }


# ─── Signal 3: Role Relevance (25 pts) ───────────────────────────────────────

def score_role_relevance(answer: str, role: str) -> dict:
    """
    Check how many role-specific terminology terms appear in the answer.
    Up to 5 unique term matches = full points.

    Args:
        answer: the user's answer text
        role:   the selected role string (must match ROLE_RELEVANCE_TERMS keys)

    Returns:
        {"score": int, "matched_terms": list, "total_checked": int}
    """
    if not answer.strip() or not role:
        return {"score": 0, "matched_terms": [], "total_checked": 0}

    normalized_answer = normalize_text_for_matching(answer)
    role_terms        = ROLE_RELEVANCE_TERMS.get(role, [])
    matched_terms     = []

    for term in role_terms:
        if term.lower() in normalized_answer:
            matched_terms.append(term)

    # Cap at 5 matches for full marks
    capped_matches = min(len(matched_terms), 5)
    score          = round((capped_matches / 5) * SCORE_WEIGHTS["relevance"])
    score          = clamp(score, 0, SCORE_WEIGHTS["relevance"])

    return {
        "score":         int(score),
        "matched_terms": matched_terms,
        "total_checked": len(role_terms),
    }


# ─── Signal 4: Clarity Indicators (15 pts) ───────────────────────────────────

def score_clarity(answer: str) -> dict:
    """
    Award points for clarity signals: structure, examples, and tool mentions.
    Each of the 3 clarity sub-signals is worth 5 points.

    Args:
        answer: the user's answer text

    Returns:
        {"score": int, "breakdown": {"examples": bool, "structure": bool, "tools": bool}}
    """
    if not answer.strip():
        return {"score": 0, "breakdown": {"examples": False, "structure": False, "tools": False}}

    normalized_answer = normalize_text_for_matching(answer)
    breakdown = {}
    total_score = 0

    for signal_name, config in CLARITY_INDICATORS.items():
        found = any(p.lower() in normalized_answer for p in config["patterns"])
        breakdown[signal_name] = found
        if found:
            total_score += config["points"]

    total_score = clamp(total_score, 0, SCORE_WEIGHTS["clarity"])

    return {
        "score":     int(total_score),
        "breakdown": breakdown,
    }


# ─── Main evaluation function ─────────────────────────────────────────────────

def evaluate_answer(answer: str, question: dict, role: str) -> dict:
    """
    Evaluate a single answer against a question and return a full score breakdown.

    Args:
        answer:   the user's typed answer
        question: the question dict from the question bank
        role:     the user's selected target role

    Returns:
        {
            "total_score":      int (0-100),
            "keyword_coverage": {"score": int, "matched": list, ...},
            "answer_length":    {"score": int, "word_count": int, ...},
            "role_relevance":   {"score": int, "matched_terms": list, ...},
            "clarity":          {"score": int, "breakdown": dict},
            "question":         str,
            "answer":           str,
            "category":         str,
        }
    """
    # Handle empty or very short answers
    if not answer or not answer.strip():
        return {
            "total_score":      0,
            "keyword_coverage": {"score": 0, "matched": [], "total": 0, "ratio": 0.0},
            "answer_length":    {"score": 0, "word_count": 0, "band": "No answer"},
            "role_relevance":   {"score": 0, "matched_terms": [], "total_checked": 0},
            "clarity":          {"score": 0, "breakdown": {}},
            "question":         question.get("question", ""),
            "answer":           "",
            "category":         question.get("category", ""),
        }

    keywords = question.get("keywords", [])

    s1 = score_keyword_coverage(answer, keywords)
    s2 = score_answer_length(answer)
    s3 = score_role_relevance(answer, role)
    s4 = score_clarity(answer)

    total = s1["score"] + s2["score"] + s3["score"] + s4["score"]
    total = clamp(total, 0, 100)

    return {
        "total_score":      int(total),
        "keyword_coverage": s1,
        "answer_length":    s2,
        "role_relevance":   s3,
        "clarity":          s4,
        "question":         question.get("question", ""),
        "answer":           answer,
        "category":         question.get("category", ""),
    }


def evaluate_all_answers(answers: dict, questions: list, role: str) -> list:
    """
    Evaluate all answers from a completed mock interview session.

    Args:
        answers:   {question_index: answer_text}
        questions: list of question dicts (in order)
        role:      the user's selected role

    Returns:
        List of evaluation result dicts (one per answered question)
    """
    results = []
    for i, question in enumerate(questions):
        answer_text = answers.get(i, "")
        result      = evaluate_answer(answer_text, question, role)
        result["question_index"] = i
        results.append(result)
    return results


def get_category_score_summary(evaluation_results: list) -> dict:
    """
    Summarize average score per category from a list of evaluation results.

    Returns:
        {"python": 72.5, "sql": 45.0, ...}
    """
    category_totals = {}
    category_counts = {}

    for result in evaluation_results:
        cat   = result.get("category", "unknown")
        score = result.get("total_score", 0)
        category_totals[cat] = category_totals.get(cat, 0) + score
        category_counts[cat] = category_counts.get(cat, 0) + 1

    return {
        cat: round(category_totals[cat] / category_counts[cat], 1)
        for cat in category_totals
    }
