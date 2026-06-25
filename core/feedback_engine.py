# core/feedback_engine.py
# Generates improvement suggestions for each answer.
# Purely rule-based: maps score bands + weak signals → template messages.
# No AI APIs needed. Fully offline.

from utils.constants import CATEGORY_LABELS
from utils.helpers import get_score_label


# ─── Feedback templates ───────────────────────────────────────────────────────
# Each template is a list of strings. We pick one or more based on the
# evaluation signal results.

FEEDBACK_TEMPLATES = {

    # When keyword coverage is weak
    "low_keywords": [
        "💡 Try to include more technical terms specific to the question topic. "
        "Interviewers listen for keywords to confirm you understand the concept.",

        "📌 Your answer is missing several key terms. Read the question carefully "
        "and make sure you address the core concept directly.",
    ],

    # When answer is too short
    "too_short": [
        "📝 Your answer is quite brief. Aim for approximately 50-80 words to show depth of understanding. A one-line answer rarely impresses interviewers.",

        "📝 Expand your answer! Try the STAR format for behavioral questions "
        "(Situation → Task → Action → Result), or explain your reasoning "
        "step by step for technical ones.",
    ],

    # When role relevance is weak
    "low_relevance": [
        "🎯 Connect your answer to the target role. Mention tools, skills, or "
        "concepts that are specific to the job you are applying for.",

        "🎯 Try to use domain-specific vocabulary. For example, if you are applying "
        "for a Data Analyst role, use terms like 'query', 'visualization', or 'insight'.",
    ],

    # When clarity signals are missing
    "no_structure": [
        "🗂️ Structure your answer using signal words like 'First...', 'Then...', "
        "'Finally...' — this makes your response much clearer to the interviewer.",

        "🗂️ Use numbered steps or a clear before/after contrast to organize "
        "your thoughts. Structured answers are easier to follow and score better.",
    ],

    "no_examples": [
        "💼 Add a real example from your projects! Say 'For example, in my project X, "
        "I used Y to achieve Z.' Concrete examples make your answers memorable.",

        "💼 Interviewers love specifics. Mention a tool, dataset, or project "
        "to illustrate your point instead of staying abstract.",
    ],

    "no_tools": [
        "🔧 Mention specific tools or libraries you have used. Instead of saying "
        "'I used a library for this', say 'I used Pandas' or 'I used scikit-learn'.",

        "🔧 Name the technologies involved. Interviewers want to know your actual "
        "tech stack, not just that you solved a problem.",
    ],

    # When score is moderate
    "moderate_answer": [
        "👍 Good foundation! To push higher, add a concrete example from your work "
        "and mention at least one specific tool or library.",

        "👍 Solid answer. Polish it by being more precise about how you applied "
        "the concept in a real situation.",
    ],

    # When score is high
    "good_answer": [
        "✅ Great answer! You covered the key points well. In the real interview, "
        "speaking at this level will make a strong impression.",

        "✅ Strong response. You used good technical vocabulary and gave a clear "
        "explanation. Keep this up!",
    ],

    # When score is excellent
    "excellent_answer": [
        "🌟 Excellent answer! This is interview-ready. You covered the concept, "
        "used domain vocabulary, and gave clear structure.",

        "🌟 Outstanding response! This demonstrates strong knowledge and "
        "communication skills. A real interviewer would be impressed.",
    ],

    # Category-specific tips
    "python_tip": [
        "🐍 For Python questions: always mention whether a concept is related to "
        "performance, readability, or best practices (PEP 8). Interviewers value this.",
    ],
    "sql_tip": [
        "🗄️ For SQL questions: if possible, describe the query you would write, "
        "not just the concept. Saying 'I would use GROUP BY with HAVING' is stronger "
        "than just 'I would filter aggregated data'.",
    ],
    "ml_tip": [
        "🤖 For ML questions: always link theory to practice. Mention a dataset "
        "or metric you have worked with to ground your answer.",
    ],
    "projects_tip": [
        "🚀 For project questions: use the STAR method — Situation, Task, Action, Result. "
        "Even a small personal project counts as experience.",
    ],
    "behavioral_tip": [
        "🤝 For behavioral questions: be specific and personal. 'I once had to...' "
        "is far stronger than 'In general, people should...'.",
    ],
}

# Topics to suggest for revision based on weak categories
REVISION_SUGGESTIONS = {
    "python": [
        "Python data types and built-in functions",
        "OOP concepts: classes, inheritance, polymorphism",
        "Exception handling and debugging",
        "List comprehensions and generators",
        "Python decorators and closures",
    ],
    "sql": [
        "SQL JOINs (INNER, LEFT, RIGHT, FULL OUTER)",
        "Aggregate functions and GROUP BY",
        "Window functions: ROW_NUMBER, RANK, LAG, LEAD",
        "Subqueries and CTEs",
        "Query optimization and indexing",
    ],
    "ml": [
        "Supervised vs unsupervised learning",
        "Model evaluation metrics (accuracy, F1, ROC-AUC)",
        "Bias-variance tradeoff",
        "Feature engineering techniques",
        "How gradient descent works",
    ],
    "projects": [
        "STAR method for answering project questions",
        "How to describe your tech stack clearly",
        "Explaining challenges and solutions concisely",
        "Git/GitHub workflow basics",
        "How to quantify project results",
    ],
    "behavioral": [
        "STAR method: Situation, Task, Action, Result",
        "Common behavioral interview questions",
        "How to talk about weaknesses professionally",
        "Describing career goals clearly",
        "Discussing teamwork and conflict resolution",
    ],
}


# ─── Main feedback function ───────────────────────────────────────────────────

def generate_feedback(evaluation_result: dict) -> dict:
    """
    Given a single answer's evaluation result, return structured feedback.

    Args:
        evaluation_result: the dict returned by evaluate_answer()

    Returns:
        {
            "suggestions":  list of feedback strings,
            "score_label":  str (e.g. "Good"),
            "score_color":  str (hex color),
            "category_tip": str,
            "revision_topics": list of str (if score < 60)
        }
    """
    total_score = evaluation_result.get("total_score", 0)
    category    = evaluation_result.get("category", "")
    kw          = evaluation_result.get("keyword_coverage", {})
    al          = evaluation_result.get("answer_length", {})
    rr          = evaluation_result.get("role_relevance", {})
    cl          = evaluation_result.get("clarity", {})
    breakdown   = cl.get("breakdown", {})

    suggestions = []
    label, color = get_score_label(total_score)

    # ── Score band → primary suggestion ──────────────────────────────────────
    if total_score <= 40:
        # Low score: pick most urgent issue first
        if al.get("word_count", 0) < 20:
            suggestions.append(FEEDBACK_TEMPLATES["too_short"][0])
        if kw.get("ratio", 0) < 0.3:
            suggestions.append(FEEDBACK_TEMPLATES["low_keywords"][0])
        if rr.get("score", 0) < 8:
            suggestions.append(FEEDBACK_TEMPLATES["low_relevance"][0])

    elif total_score <= 60:
        # Developing score: point to what's missing
        if kw.get("ratio", 0) < 0.5:
            suggestions.append(FEEDBACK_TEMPLATES["low_keywords"][1])
        if not breakdown.get("example_phrases"):
            suggestions.append(FEEDBACK_TEMPLATES["no_examples"][0])
        if not breakdown.get("structure_phrases"):
            suggestions.append(FEEDBACK_TEMPLATES["no_structure"][0])
        suggestions.append(FEEDBACK_TEMPLATES["moderate_answer"][0])

    elif total_score <= 80:
        # Good score: polish suggestions
        if not breakdown.get("example_phrases"):
            suggestions.append(FEEDBACK_TEMPLATES["no_examples"][1])
        if not breakdown.get("tool_mentions"):
            suggestions.append(FEEDBACK_TEMPLATES["no_tools"][0])
        suggestions.append(FEEDBACK_TEMPLATES["good_answer"][0])

    else:
        # Excellent
        suggestions.append(FEEDBACK_TEMPLATES["excellent_answer"][0])

    # ── Clarity sub-signal gaps ───────────────────────────────────────────────
    if total_score > 40:  # only show for non-failing answers
        if not breakdown.get("structure_phrases") and total_score < 80:
            suggestions.append(FEEDBACK_TEMPLATES["no_structure"][1])
        if not breakdown.get("tool_mentions") and total_score < 70:
            suggestions.append(FEEDBACK_TEMPLATES["no_tools"][1])

    # ── Category-specific tip ─────────────────────────────────────────────────
    cat_tip_key  = f"{category}_tip"
    category_tip = FEEDBACK_TEMPLATES.get(cat_tip_key, [""])[0]

    # ── Revision topics (only for weak answers) ───────────────────────────────
    revision_topics = []
    if total_score < 60 and category in REVISION_SUGGESTIONS:
        revision_topics = REVISION_SUGGESTIONS[category][:3]  # top 3 suggestions

    return {
        "suggestions":     suggestions,
        "score_label":     label,
        "score_color":     color,
        "category_tip":    category_tip,
        "revision_topics": revision_topics,
    }


def generate_session_feedback(evaluation_results: list) -> dict:
    """
    Aggregate feedback for the entire interview session.

    Args:
        evaluation_results: list of evaluate_answer() result dicts

    Returns:
        {
            "overall_label":       str,
            "overall_color":       str,
            "weak_category_tips":  dict of {category: [topics]},
            "top_suggestions":     list of str (3 most important tips),
            "readiness_message":   str
        }
    """
    if not evaluation_results:
        return {
            "overall_label":      "No data",
            "overall_color":      "#888888",
            "weak_category_tips": {},
            "top_suggestions":    [],
            "readiness_message":  "Complete the mock interview to see feedback.",
        }

    scores = [r.get("total_score", 0) for r in evaluation_results]
    avg    = sum(scores) / len(scores) if scores else 0
    label, color = get_score_label(int(avg))

    # Find weak categories
    from core.answer_evaluator import get_category_score_summary
    cat_scores   = get_category_score_summary(evaluation_results)
    weak_cats    = {cat: score for cat, score in cat_scores.items() if score < 55}

    weak_tips = {
        cat: REVISION_SUGGESTIONS.get(cat, [])[:3]
        for cat in weak_cats
    }

    # Top 3 global suggestions (most common weakness)
    all_suggestions = []
    for result in evaluation_results:
        fb = generate_feedback(result)
        all_suggestions.extend(fb["suggestions"])

    # Deduplicate while preserving order
    seen = set()
    unique_suggestions = []
    for s in all_suggestions:
        if s not in seen:
            seen.add(s)
            unique_suggestions.append(s)
    top_3 = unique_suggestions[:3]

    # Readiness message
    if avg >= 80:
        readiness_message = (
            "🎉 You're interview-ready! Your answers show strong technical depth "
            "and clear communication. Focus on practicing out loud."
        )
    elif avg >= 65:
        readiness_message = (
            "👍 You have a solid foundation. Work on the weak areas below and "
            "add more concrete examples to your answers."
        )
    elif avg >= 45:
        readiness_message = (
            "📚 You're on the right track but need more preparation. "
            "Review the suggested topics and retry the mock interview."
        )
    else:
        readiness_message = (
            "🔁 More practice needed. Start with the revision topics listed "
            "below and focus on understanding core concepts before your interview."
        )

    return {
        "overall_label":      label,
        "overall_color":      color,
        "weak_category_tips": weak_tips,
        "top_suggestions":    top_3,
        "readiness_message":  readiness_message,
    }
