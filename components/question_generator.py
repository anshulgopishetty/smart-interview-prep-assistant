# components/question_generator.py
# Streamlit UI for role selection, difficulty selection,
# and interview question generation.

import random
import streamlit as st
from utils.constants import (
    ROLES,
    DIFFICULTY_LEVELS,
    ROLE_QUESTION_WEIGHTS,
    CATEGORY_LABELS,
    DEFAULT_NUM_QUESTIONS,
)
from core.question_bank import QUESTION_BANK
from core.skill_extractor import get_skill_matched_categories


def generate_questions(role: str, difficulty: str, detected_skills: list) -> list:
    """
    Build a personalised question list using:
    1. Role-based category weights
    2. Difficulty filtering
    3. Skill-matched priority boosting

    Args:
        role:             selected role string
        difficulty:       "Beginner" | "Intermediate" | "Advanced"
        detected_skills:  flat list of skills from the resume

    Returns:
        List of question dicts ready for the mock interview
    """
    difficulty_lower     = difficulty.lower()
    weights              = ROLE_QUESTION_WEIGHTS.get(role, {})
    skill_matched_cats   = get_skill_matched_categories(detected_skills)
    final_questions      = []

    for category, num_needed in weights.items():
        pool = QUESTION_BANK.get(category, [])

        # Filter by difficulty
        difficulty_pool = [q for q in pool if q["difficulty"] == difficulty_lower]

        # If not enough questions at this difficulty, include adjacent levels
        if len(difficulty_pool) < num_needed:
            all_difficulties = {"beginner": 0, "intermediate": 1, "advanced": 2}
            target_level     = all_difficulties.get(difficulty_lower, 1)
            difficulty_pool  = [
                q for q in pool
                if abs(all_difficulties.get(q["difficulty"], 1) - target_level) <= 1
            ]

        # Separate into skill-matched (priority) and others
        priority_qs = [
            q for q in difficulty_pool
            if category in skill_matched_cats
        ]
        other_qs = [
            q for q in difficulty_pool
            if q not in priority_qs
        ]

        # Shuffle both pools
        random.shuffle(priority_qs)
        random.shuffle(other_qs)

        # Fill slots: priority first, then fill with others
        combined = priority_qs + other_qs
        selected = combined[:num_needed]

        # If we still don't have enough, pull from ANY difficulty
        if len(selected) < num_needed:
            fallback = [q for q in pool if q not in selected]
            random.shuffle(fallback)
            selected += fallback[: num_needed - len(selected)]

        final_questions.extend(selected)

    # Shuffle the final list so categories aren't grouped
    random.shuffle(final_questions)
    return final_questions[:DEFAULT_NUM_QUESTIONS]


def render_question_generator():
    """
    Render the role/difficulty selection page and generate questions on demand.
    """
    st.markdown("## 🎯 Select Your Role & Difficulty")

    # ── Check resume is loaded ─────────────────────────────────────────────────
    if not st.session_state.get("resume_loaded"):
        st.warning("⚠️ Please upload your resume first before selecting a role.")
        if st.button("← Go to Resume Upload"):
            st.session_state["current_page"] = "resume_upload"
            st.rerun()
        return

    detected_skills = st.session_state.get("detected_skills", [])

    # ── Role selection ─────────────────────────────────────────────────────────
    st.markdown("### 💼 Target Job Role")
    selected_role = st.selectbox(
        label="Which role are you preparing for?",
        options=ROLES,
        index=0,
        key="role_selector",
        help="Questions will be weighted toward the skills most important for this role.",
    )

    # Show the question distribution for the selected role
    weights = ROLE_QUESTION_WEIGHTS.get(selected_role, {})
    if weights:
        with st.expander("📊 See question distribution for this role", expanded=False):
            cols = st.columns(len(weights))
            for idx, (cat, count) in enumerate(weights.items()):
                cols[idx].metric(
                    label=CATEGORY_LABELS.get(cat, cat),
                    value=f"{count} questions",
                )

    st.markdown("---")

    # ── Difficulty selection ───────────────────────────────────────────────────
    st.markdown("### 🎓 Difficulty Level")
    difficulty_descriptions = {
        "Beginner":     "Core concepts and fundamentals — ideal if you are new to the role.",
        "Intermediate": "Practical knowledge and real-world scenarios — for 1–2 years of experience.",
        "Advanced":     "Deep dives and complex problem solving — for experienced professionals.",
    }

    selected_difficulty = st.radio(
        label="Select difficulty level",
        options=DIFFICULTY_LEVELS,
        index=1,  # Default to Intermediate
        key="difficulty_selector",
        horizontal=True,
    )
    st.caption(difficulty_descriptions.get(selected_difficulty, ""))

    st.markdown("---")

    # ── Skill summary ──────────────────────────────────────────────────────────
    if detected_skills:
        st.markdown("### 🔍 Skills from Your Resume")
        st.caption(
            f"{len(detected_skills)} skills detected. "
            "Questions matching your skills will be prioritised."
        )
        # Show first 15 skills as tags
        display_skills = detected_skills[:15]
        tags = "  ".join([f"`{s}`" for s in display_skills])
        st.markdown(tags)
        if len(detected_skills) > 15:
            st.caption(f"... and {len(detected_skills) - 15} more")
    else:
        st.info(
            "ℹ️ No skills were detected from your resume. "
            "Questions will be based purely on the selected role and difficulty."
        )

    st.markdown("---")

    # ── Generate button ────────────────────────────────────────────────────────
    col1, col2 = st.columns([2, 1])
    with col1:
        generate_clicked = st.button(
            label=f"🚀 Generate {DEFAULT_NUM_QUESTIONS} Questions",
            type="primary",
            use_container_width=True,
            key="generate_btn",
        )

    with col2:
        if st.button("← Back to Resume", use_container_width=True):
            st.session_state["current_page"] = "resume_upload"
            st.rerun()

    if generate_clicked:
        with st.spinner("Building your personalised question set..."):
            questions = generate_questions(
                role=selected_role,
                difficulty=selected_difficulty,
                detected_skills=detected_skills,
            )

        if not questions:
            st.error(
                "❌ Could not generate questions. "
                "Try a different difficulty level or check the question bank."
            )
            return

        # Store in session state
        st.session_state["questions"]       = questions
        st.session_state["selected_role"]   = selected_role
        st.session_state["difficulty"]      = selected_difficulty
        st.session_state["answers"]         = {}
        st.session_state["scores"]          = {}
        st.session_state["current_q_index"] = 0
        st.session_state["interview_done"]  = False

        st.success(
            f"✅ {len(questions)} questions generated for "
            f"**{selected_role}** at **{selected_difficulty}** level!"
        )

        # ── Question preview ────────────────────────────────────────────────────
        st.markdown("### 📋 Question Preview")
        st.caption("Here is what your mock interview will cover:")

        # Group by category for display
        cat_groups: dict = {}
        for q in questions:
            cat = q.get("category", "other")
            cat_groups.setdefault(cat, []).append(q)

        for cat, qs in cat_groups.items():
            label = CATEGORY_LABELS.get(cat, cat.title())
            with st.expander(f"{label} ({len(qs)} questions)", expanded=False):
                for i, q in enumerate(qs, 1):
                    st.markdown(f"{i}. {q['question']}")

        st.markdown("---")
        if st.button(
            "▶️ Start Mock Interview",
            type="primary",
            use_container_width=True,
            key="start_interview_btn",
        ):
            st.session_state["current_page"] = "mock_interview"
            st.rerun()
