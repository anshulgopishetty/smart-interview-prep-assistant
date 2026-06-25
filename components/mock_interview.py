# components/mock_interview.py
# Streamlit UI for the Mock Interview Mode.
# Displays one question at a time, collects the user's typed answer,
# evaluates it immediately, and lets the user move forward.

import streamlit as st
from core.answer_evaluator import evaluate_answer
from core.feedback_engine import generate_feedback
from utils.helpers import get_score_label
from utils.constants import CATEGORY_LABELS


def render_mock_interview():
    """
    Render the mock interview page.
    Uses st.session_state to track progress through the question list.
    """
    # ── Guard: ensure questions are generated ─────────────────────────────────
    questions = st.session_state.get("questions", [])
    if not questions:
        st.warning("⚠️ No questions loaded. Please go back and generate questions first.")
        if st.button("← Back to Setup"):
            st.session_state["current_page"] = "question_generator"
            st.rerun()
        return

    # ── Guard: interview already completed ────────────────────────────────────
    if st.session_state.get("interview_done"):
        _render_completion_screen()
        return

    # ── Current question index ─────────────────────────────────────────────────
    current_index = st.session_state.get("current_q_index", 0)
    total         = len(questions)

    # Safety clamp
    if current_index >= total:
        st.session_state["interview_done"] = True
        st.rerun()
        return

    current_question = questions[current_index]
    role             = st.session_state.get("selected_role", "")

    # ── Header ────────────────────────────────────────────────────────────────
    st.markdown("## 🎤 Mock Interview")

    # Progress bar
    progress = (current_index) / total
    st.progress(progress)
    st.caption(
        f"Question {current_index + 1} of {total} · "
        f"{CATEGORY_LABELS.get(current_question.get('category', ''), 'General')} · "
        f"{current_question.get('difficulty', '').title()}"
    )

    # ── Role badge ────────────────────────────────────────────────────────────
    col1, col2 = st.columns([3, 1])
    with col2:
        st.markdown(
            f"<div style='text-align:right; color: var(--text-color); "
            f"font-size: 0.8rem; padding-top: 4px;'>🎯 {role}</div>",
            unsafe_allow_html=True,
        )

    st.markdown("---")

    # ── Question card ──────────────────────────────────────────────────────────
    category_label = CATEGORY_LABELS.get(current_question.get("category", ""), "Question")
    difficulty     = current_question.get("difficulty", "").title()

    st.markdown(
        f"<div class='question-card'>"
        f"<div class='question-meta'>{category_label} · {difficulty}</div>"
        f"<div class='question-text'>{current_question['question']}</div>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown("")

    # ── Answer tips ───────────────────────────────────────────────────────────
    with st.expander("💡 Tips for a strong answer", expanded=False):
        st.markdown(
            "- **Be specific** — mention real tools, libraries, or projects you've used\n"
            "- **Use structure** — try: First... Then... Finally...\n"
            "- **Give an example** — 'For example, in my project X...'\n"
            "- **Aim for 50–100 words** — concise but detailed"
        )

    # ── Answer text area ───────────────────────────────────────────────────────
    # Use a unique key per question so the text area resets on navigation
    answer_key = f"answer_input_{current_index}"

    # Pre-fill if user is reviewing a previous answer
    saved_answers = st.session_state.get("answers", {})
    default_text  = saved_answers.get(current_index, "")

    user_answer = st.text_area(
        label="Your answer",
        value=default_text,
        height=180,
        placeholder="Type your answer here... Take your time and write clearly.",
        key=answer_key,
        help="Write as you would speak in a real interview. Aim for 50–120 words.",
    )

    # Word count indicator
    word_count = len(user_answer.split()) if user_answer.strip() else 0
    if word_count == 0:
        wc_color = "#888"
        wc_label = "Start typing your answer"
    elif word_count < 20:
        wc_color = "#E24B4A"
        wc_label = f"{word_count} words — too short"
    elif word_count < 50:
        wc_color = "#EF9F27"
        wc_label = f"{word_count} words — developing"
    elif word_count <= 150:
        wc_color = "#1D9E75"
        wc_label = f"{word_count} words — good length ✓"
    else:
        wc_color = "#534AB7"
        wc_label = f"{word_count} words — detailed ✓"

    st.markdown(
        f"<p style='font-size: 0.78rem; color: {wc_color}; margin-top: -8px;'>"
        f"{wc_label}</p>",
        unsafe_allow_html=True,
    )

    st.markdown("---")

    # ── Action buttons ─────────────────────────────────────────────────────────
    col_submit, col_skip, col_quit = st.columns([3, 1, 1])

    with col_submit:
        submitted = st.button(
            label="Submit Answer & Continue ➡️",
            type="primary",
            use_container_width=True,
            disabled=(word_count == 0),
            key=f"submit_btn_{current_index}",
        )

    with col_skip:
        skipped = st.button(
            label="Skip ⏭️",
            use_container_width=True,
            key=f"skip_btn_{current_index}",
        )

    with col_quit:
        quit_early = st.button(
            label="Finish 🏁",
            use_container_width=True,
            key=f"quit_btn_{current_index}",
        )

    # ── Handle submission ──────────────────────────────────────────────────────
    if submitted and user_answer.strip():
        _save_and_evaluate(current_index, user_answer, current_question, role)
        _advance_question(current_index, total)

    elif skipped:
        # Save empty answer and evaluate as 0
        _save_and_evaluate(current_index, "", current_question, role)
        _advance_question(current_index, total)

    elif quit_early:
        # Save any partial answer, then end the session
        if user_answer.strip():
            _save_and_evaluate(current_index, user_answer, current_question, role)
        st.session_state["interview_done"] = True
        st.rerun()

    # ── Live feedback (shown if this question was already answered) ────────────
    scores = st.session_state.get("scores", {})
    if current_index in scores and current_index in saved_answers:
        _show_last_answer_score(current_index, scores[current_index])


def _save_and_evaluate(index: int, answer: str, question: dict, role: str):
    """Evaluate the answer and save both the answer and score to session state."""
    result = evaluate_answer(answer, question, role)

    if "answers" not in st.session_state:
        st.session_state["answers"] = {}
    if "scores" not in st.session_state:
        st.session_state["scores"] = {}
    if "eval_results" not in st.session_state:
        st.session_state["eval_results"] = {}

    st.session_state["answers"][index]      = answer
    st.session_state["scores"][index]       = result["total_score"]
    st.session_state["eval_results"][index] = result


def _advance_question(current_index: int, total: int):
    """Move to the next question or end the interview."""
    next_index = current_index + 1
    if next_index >= total:
        st.session_state["interview_done"] = True
    else:
        st.session_state["current_q_index"] = next_index
    st.rerun()


def _show_last_answer_score(index: int, score: int):
    """Show a small score badge for an already-answered question."""
    label, color = get_score_label(score)
    st.markdown(
        f"<div style='margin-top:8px; font-size: 0.82rem; color: {color};'>"
        f"Your last score for this question: <strong>{score}/100 — {label}</strong>"
        f"</div>",
        unsafe_allow_html=True,
    )


def _render_completion_screen():
    """Show the 'interview complete' screen with summary and navigation."""
    scores       = st.session_state.get("scores", {})
    all_scores   = list(scores.values())
    answered     = len([s for s in scores.values() if s is not None])
    total        = len(st.session_state.get("questions", []))
    avg_score    = round(sum(all_scores) / len(all_scores), 1) if all_scores else 0
    label, color = get_score_label(int(avg_score))

    st.markdown("## 🎉 Interview Complete!")
    st.markdown("---")

    col1, col2, col3 = st.columns(3)
    col1.metric("Questions Answered", f"{answered} / {total}")
    col2.metric("Average Score", f"{avg_score} / 100")
    col3.metric(
        "Overall Rating",
        label,
    )

    st.markdown(
        f"<div style='text-align:center; margin: 20px 0; padding: 16px; "
        f"border-radius: 8px; background-color: {color}22; "
        f"border-left: 4px solid {color};'>"
        f"<strong style='color:{color}; font-size: 1.1rem;'>{label}</strong>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        if st.button(
            "📊 View Full Dashboard & Feedback",
            type="primary",
            use_container_width=True,
        ):
            st.session_state["current_page"] = "dashboard"
            st.rerun()

    with col2:
        if st.button("🔁 Restart Interview", use_container_width=True):
            # Clear interview progress but keep resume and role
            for key in ["answers", "scores", "eval_results",
                        "current_q_index", "interview_done", "questions"]:
                st.session_state.pop(key, None)
            st.session_state["current_page"] = "question_generator"
            st.rerun()
