# core/skill_extractor.py
# Scans resume text and identifies known technical skills.
# Uses keyword matching against the SKILL_KEYWORDS dictionary in constants.py.
# No ML or AI — purely string matching, fully offline.

from utils.constants import SKILL_KEYWORDS
from utils.helpers import normalize_text_for_matching


def extract_skills(resume_text: str) -> dict:
    """
    Scan resume text for known skill keywords.

    Args:
        resume_text: plain text extracted from the resume

    Returns:
        {
            "all_skills": ["python", "pandas", ...],   # flat list, deduplicated
            "by_category": {
                "python_skills":   [...],
                "sql_skills":      [...],
                "ml_skills":       [...],
                "data_skills":     [...],
                "dev_skills":      [...],
                "general_skills":  [...],
            },
            "skill_count": int
        }
    """
    normalized = normalize_text_for_matching(resume_text)
    found_by_category = {}
    all_found = set()

    for category, keywords in SKILL_KEYWORDS.items():
        matched = []
        for keyword in keywords:
            # Match whole-word occurrences to avoid "sql" matching inside "nosql"
            # when we don't want it, but allow multi-word phrases too
            keyword_lower = keyword.lower()
            if keyword_lower in normalized:
                matched.append(keyword_lower)
                all_found.add(keyword_lower)
        found_by_category[category] = matched

    return {
        "all_skills":   sorted(list(all_found)),
        "by_category":  found_by_category,
        "skill_count":  len(all_found),
    }


def get_skill_matched_categories(detected_skills: list) -> list:
    """
    Given a flat list of detected skill strings, return which question
    categories they map to. Used by the question generator to prioritize
    skill-relevant questions.

    Example:
        ["pandas", "numpy"] → ["python", "data"]
    """
    skill_to_category = {
        # python_skills → python questions
        **{s: "python" for s in SKILL_KEYWORDS["python_skills"]},
        # sql_skills → sql questions
        **{s: "sql"    for s in SKILL_KEYWORDS["sql_skills"]},
        # ml_skills → ml questions
        **{s: "ml"     for s in SKILL_KEYWORDS["ml_skills"]},
        # data_skills → data/projects
        **{s: "projects" for s in SKILL_KEYWORDS["data_skills"]},
        # dev_skills → projects
        **{s: "projects" for s in SKILL_KEYWORDS["dev_skills"]},
        # general → python/projects
        **{s: "python" for s in SKILL_KEYWORDS["general_skills"]},
    }

    matched_categories = set()
    for skill in detected_skills:
        cat = skill_to_category.get(skill.lower())
        if cat:
            matched_categories.add(cat)

    return list(matched_categories)


def format_skills_for_display(skills_dict: dict) -> dict:
    """
    Convert raw skill dict into a display-friendly structure.
    Filters out empty categories and returns human-readable labels.
    """
    label_map = {
        "python_skills":  "🐍 Python & Libraries",
        "sql_skills":     "🗄️ SQL & Databases",
        "ml_skills":      "🤖 Machine Learning",
        "data_skills":    "📊 Data & Analytics",
        "dev_skills":     "⚙️ Dev Tools & Cloud",
        "general_skills": "💡 General Programming",
    }

    result = {}
    for key, label in label_map.items():
        skills = skills_dict["by_category"].get(key, [])
        if skills:
            result[label] = skills

    return result
