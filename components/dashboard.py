# components/dashboard.py
# Interview Readiness Dashboard.
# Displays Plotly charts, score breakdown, strong/weak areas, and feedback.

import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

from core.answer_evaluator import get_category_score_summary
from core.feedback_engine import generate_feedback, generate_session_feedback
from utils.helpers import get_score_label, build_session_summary, calculate_average
from utils.constants import CATEGORY_LABELS


# ─── Chart builders ───────────────────────────────────────────────────────────

def _build_score_bar_chart(questions: list, scores: dict) -> go.Figure:
    """Bar chart showing score per question, coloured by score band."""
    labels = []
    values = []
    colors = []

    for i, q in enumerate(questions):
        score = scores.get(i, 0)
        short_label = f"Q{i+1}"
        _, color = get_score_label(score)
        labels.append(short_label)
        values.append(score)
        colors.append(color)

    fig = go.Figure(
        go.Bar(
            x=labels,
            y=values,
            marker_color=colors,
            text=values,
            textposition="outside",
            hovertemplate="<b>%{x}</b><br>Score: %{y}/100<extra></extra>",
        )
    )
    fig.update_layout(
        title="Score Per Question",
        xaxis_title="Question",
        yaxis_title="Score (out of 100)",
        yaxis=dict(range=[0, 110]),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        font=dict(size=12),
        margin=dict(t=50, b=30, l=30, r=30),
        showlegend=False,
    )
    fig.add_hline(y=60, line_dash="dot", line_color="#1D9E75",
                  annotation_text="Pass threshold (60)", annotation_position="top right")
    return fig


def _build_category_radar_chart(category_scores: dict) -> go.Figure:
    """Radar / spider chart showing average score per category."""
    if not category_scores:
        return None

    cats   = [CATEGORY_LABELS.get(c, c.title()) for c in category_scores.keys()]
    values = list(category_scores.values())

    # Radar chart needs the first value repeated at the end to close the polygon
    cats.append(cats[0])
    values.append(values[0])

    fig = go.Figure(
        go.Scatterpolar(
            r=values,
            theta=cats,
            fill="toself",
            fillcolor="rgba(83, 74, 183, 0.15)",
            line=dict(color="#534AB7", width=2),
            marker=dict(size=6, color="#534AB7"),
            hovertemplate="%{theta}: %{r:.0f}/100<extra></extra>",
        )
    )
    fig.update_layout(
        polar=dict(
            radialaxis=dict(
                visible=True,
                range=[0, 100],
                tickvals=[20, 40, 60, 80, 100],
                ticktext=["20", "40", "60", "80", "100"],
            )
        ),
        title="Score by Category",
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        margin=dict(t=60, b=30, l=30, r=30),
        showlegend=False,
    )
    return fig


def _build_signal_breakdown_chart(eval_results: dict) -> go.Figure:
    """Stacked bar chart showing how each signal contributed to scores."""
    if not eval_results:
        return None

    q_labels, kw_scores, al_scores, rr_scores, cl_scores = [], [], [], [], []

    for i, result in eval_results.items():
        q_labels.append(f"Q{int(i)+1}")
        kw_scores.append(result.get("keyword_coverage", {}).get("score", 0))
        al_scores.append(result.get("answer_length",    {}).get("score", 0))
        rr_scores.append(result.get("role_relevance",   {}).get("score", 0))
        cl_scores.append(result.get("clarity",          {}).get("score", 0))

    fig = go.Figure()
    fig.add_trace(go.Bar(name="Keywords (40)",  x=q_labels, y=kw_scores, marker_color="#534AB7"))
    fig.add_trace(go.Bar(name="Length (20)",    x=q_labels, y=al_scores, marker_color="#1D9E75"))
    fig.add_trace(go.Bar(name="Relevance (25)", x=q_labels, y=rr_scores, marker_color="#EF9F27"))
    fig.add_trace(go.Bar(name="Clarity (15)",   x=q_labels, y=cl_scores, marker_color="#E24B4A"))

    fig.update_layout(
        barmode="stack",
        title="Score Signal Breakdown per Question",
        xaxis_title="Question",
        yaxis_title="Points",
        yaxis=dict(range=[0, 105]),
        plot_bgcolor="rgba(0,0,0,0)",
        paper_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h", yanchor="bottom", y=1.02, xanchor="right", x=1),
        margin=dict(t=70, b=30, l=30, r=30),
    )
    return fig


# ─── Main dashboard renderer ──────────────────────────────────────────────────

def render_dashboard():
    """Render the full Interview Readiness Dashboard."""

    # ── Guard: check session has data ─────────────────────────────────────────
    scores       = st.session_state.get("scores", {})
    questions    = st.session_state.get("questions", [])
    eval_results = st.session_state.get("eval_results", {})

    if not scores or not questions:
        st.warning(
            "⚠️ No interview results found. "
            "Complete a mock interview first to see your dashboard."
        )
        col1, col2 = st.columns(2)
        with col1:
            if st.button("← Back to Interview Setup"):
                st.session_state["current_page"] = "question_generator"
                st.rerun()
        return

    # ── Build summary ──────────────────────────────────────────────────────────
    summary      = build_session_summary(st.session_state)
    all_results  = list(eval_results.values())
    cat_scores   = get_category_score_summary(all_results) if all_results else {}
    session_fb   = generate_session_feedback(all_results)

    avg_score    = summary["avg_score"]
    label, color = get_score_label(int(avg_score))

    # ── Page header ───────────────────────────────────────────────────────────
    st.markdown("## 📊 Interview Readiness Dashboard")
    st.caption(
        f"Role: **{summary['role']}** · "
        f"Difficulty: **{summary['difficulty']}** · "
        f"Generated: {summary['timestamp']}"
    )
    st.markdown("---")

    # ── Top KPI strip ──────────────────────────────────────────────────────────
    k1, k2, k3, k4 = st.columns(4)
    k1.metric("Questions Answered", f"{summary['answered']} / {summary['total_questions']}")
    k2.metric("Average Score",      f"{avg_score} / 100")
    k3.metric("Overall Rating",     label)
    k4.metric("Skills Detected",    len(summary["detected_skills"]))

    # Readiness banner
    st.markdown(
        f"<div style='margin: 16px 0; padding: 14px 20px; border-radius: 8px; "
        f"background: {color}18; border-left: 4px solid {color};'>"
        f"<strong style='color:{color};'>📋 Readiness Assessment: {label}</strong><br>"
        f"<span style='font-size:0.9rem;'>{session_fb['readiness_message']}</span>"
        f"</div>",
        unsafe_allow_html=True,
    )

    st.markdown("---")

    # ── Charts: row 1 ─────────────────────────────────────────────────────────
    st.markdown("### 📈 Performance Charts")
    col_bar, col_radar = st.columns([3, 2])

    with col_bar:
        bar_fig = _build_score_bar_chart(questions, scores)
        st.plotly_chart(bar_fig, use_container_width=True)

    with col_radar:
        if cat_scores:
            radar_fig = _build_category_radar_chart(cat_scores)
            if radar_fig:
                st.plotly_chart(radar_fig, use_container_width=True)
        else:
            st.info("Not enough category data for radar chart.")

    # ── Signal breakdown chart ─────────────────────────────────────────────────
    if eval_results:
        breakdown_fig = _build_signal_breakdown_chart(eval_results)
        if breakdown_fig:
            st.plotly_chart(breakdown_fig, use_container_width=True)

    st.markdown("---")

    # ── Strong & Weak areas ───────────────────────────────────────────────────
    st.markdown("### 💪 Strong & Weak Areas")
    col_strong, col_weak = st.columns(2)

    with col_strong:
        st.markdown("**✅ Strong Areas**")
        if summary["strong_areas"]:
            for cat in summary["strong_areas"]:
                score = cat_scores.get(cat, 0)
                lbl, clr = get_score_label(int(score))
                st.markdown(
                    f"<div style='padding:8px 12px; border-radius:6px; margin-bottom:6px; "
                    f"background:{clr}18; border-left:3px solid {clr};'>"
                    f"<strong>{CATEGORY_LABELS.get(cat, cat.title())}</strong> "
                    f"— {score:.0f}/100 ({lbl})</div>",
                    unsafe_allow_html=True,
                )
        else:
            st.info("Keep practising to build strong areas!")

    with col_weak:
        st.markdown("**⚠️ Areas to Improve**")
        if summary["weak_areas"]:
            for cat in summary["weak_areas"]:
                score = cat_scores.get(cat, 0)
                _, clr = get_score_label(int(score))
                st.markdown(
                    f"<div style='padding:8px 12px; border-radius:6px; margin-bottom:6px; "
                    f"background:#E24B4A18; border-left:3px solid #E24B4A;'>"
                    f"<strong>{CATEGORY_LABELS.get(cat, cat.title())}</strong> "
                    f"— {score:.0f}/100</div>",
                    unsafe_allow_html=True,
                )
        else:
            st.success("No major weak areas — great work!")

    st.markdown("---")

    # ── Revision suggestions ───────────────────────────────────────────────────
    if session_fb.get("weak_category_tips"):
        st.markdown("### 📚 Suggested Topics to Revise")
        for cat, topics in session_fb["weak_category_tips"].items():
            cat_label = CATEGORY_LABELS.get(cat, cat.title())
            st.markdown(f"**{cat_label}**")
            for topic in topics:
                st.markdown(f"- {topic}")

    st.markdown("---")

    # ── Per-question detailed feedback ────────────────────────────────────────
    st.markdown("### 🔍 Question-by-Question Feedback")
    st.caption("Click each question to see your answer, score breakdown, and tips.")

    for i, question in enumerate(questions):
        result = eval_results.get(i)
        if result is None:
            continue

        score       = result.get("total_score", 0)
        label, color = get_score_label(score)
        answer_text = st.session_state.get("answers", {}).get(i, "")
        feedback    = generate_feedback(result)
        q_short     = question["question"][:70] + ("..." if len(question["question"]) > 70 else "")

        with st.expander(f"Q{i+1}: {q_short} — {score}/100 ({label})", expanded=False):
            # Question
            st.markdown(f"**Question:** {question['question']}")
            st.markdown(f"**Category:** {CATEGORY_LABELS.get(question.get('category',''), 'General')} · "
                        f"**Difficulty:** {question.get('difficulty','').title()}")
            st.markdown("---")

            # Answer
            st.markdown("**Your Answer:**")
            if answer_text.strip():
                st.markdown(
                    f"<div style='background: rgba(83,74,183,0.08); padding:12px; "
                    f"border-radius:6px; font-style:italic;'>{answer_text}</div>",
                    unsafe_allow_html=True,
                )
            else:
                st.markdown("*No answer provided (skipped)*")

            st.markdown("---")

            # Score breakdown
            st.markdown("**Score Breakdown:**")
            kw = result.get("keyword_coverage", {})
            al = result.get("answer_length", {})
            rr = result.get("role_relevance", {})
            cl = result.get("clarity", {})

            sc1, sc2, sc3, sc4 = st.columns(4)
            sc1.metric("Keywords", f"{kw.get('score',0)}/40",
                       help=f"Matched: {', '.join(kw.get('matched',[])[:5]) or 'none'}")
            sc2.metric("Length",   f"{al.get('score',0)}/20",
                       help=f"{al.get('word_count',0)} words — {al.get('band','')}")
            sc3.metric("Relevance",f"{rr.get('score',0)}/25",
                       help=f"Terms: {', '.join(rr.get('matched_terms',[])[:5]) or 'none'}")
            sc4.metric("Clarity",  f"{cl.get('score',0)}/15")

            # Feedback suggestions
            if feedback["suggestions"]:
                st.markdown("**💬 Feedback & Tips:**")
                for suggestion in feedback["suggestions"]:
                    st.markdown(f"> {suggestion}")

            if feedback["category_tip"]:
                st.info(feedback["category_tip"])

    st.markdown("---")

    # ── Navigation buttons ─────────────────────────────────────────────────────
    col1, col2, col3 = st.columns(3)
    with col1:
        if st.button("🔁 New Interview", use_container_width=True):
            for key in ["answers", "scores", "eval_results",
                        "current_q_index", "interview_done", "questions"]:
                st.session_state.pop(key, None)
            st.session_state["current_page"] = "question_generator"
            st.rerun()

    with col2:
        if st.button("📥 Download Report", type="primary", use_container_width=True):
            st.session_state["current_page"] = "report"
            st.rerun()

    with col3:
        if st.button("🏠 Home", use_container_width=True):
            st.session_state["current_page"] = "resume_upload"
            st.rerun()
