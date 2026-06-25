# components/report.py
# Generates downloadable interview performance reports.
# Supports plain TXT (built-in) and PDF (via fpdf2, lightweight, offline).

import io
import streamlit as st
from utils.helpers import build_session_summary, get_score_label
from utils.constants import CATEGORY_LABELS
from core.answer_evaluator import get_category_score_summary
from core.feedback_engine import generate_feedback, generate_session_feedback


# ─── Text report builder ──────────────────────────────────────────────────────

def build_text_report(session_state) -> str:
    """
    Build a plain-text interview report from session data.
    Returns a multi-line string ready for download as .txt.
    """
    summary      = build_session_summary(session_state)
    questions    = session_state.get("questions", [])
    answers      = session_state.get("answers", {})
    scores       = session_state.get("scores", {})
    eval_results = session_state.get("eval_results", {})
    all_results  = list(eval_results.values())
    cat_scores   = get_category_score_summary(all_results) if all_results else {}
    session_fb   = generate_session_feedback(all_results)
    label, _     = get_score_label(int(summary["avg_score"]))

    lines = []

    # ── Header ────────────────────────────────────────────────────────────────
    lines.append("=" * 65)
    lines.append("      Smart Interview Prep Assistant — PERFORMANCE REPORT")
    lines.append("=" * 65)
    lines.append(f"Generated : {summary['timestamp']}")
    lines.append(f"Role      : {summary['role']}")
    lines.append(f"Difficulty: {summary['difficulty']}")
    lines.append("")

    # ── Summary stats ─────────────────────────────────────────────────────────
    lines.append("-" * 65)
    lines.append("SUMMARY")
    lines.append("-" * 65)
    lines.append(f"Questions Answered : {summary['answered']} / {summary['total_questions']}")
    lines.append(f"Average Score      : {summary['avg_score']} / 100")
    lines.append(f"Overall Rating     : {label}")
    lines.append("")
    lines.append(f"Readiness: {session_fb['readiness_message']}")
    lines.append("")

    # ── Category scores ────────────────────────────────────────────────────────
    if cat_scores:
        lines.append("-" * 65)
        lines.append("CATEGORY SCORES")
        lines.append("-" * 65)
        for cat, score in cat_scores.items():
            cat_label = CATEGORY_LABELS.get(cat, cat.title())
            lbl, _    = get_score_label(int(score))
            lines.append(f"  {cat_label:<25} {score:>5.1f}/100  [{lbl}]")
        lines.append("")

    # ── Strong areas ──────────────────────────────────────────────────────────
    if summary["strong_areas"]:
        lines.append("STRONG AREAS:")
        for cat in summary["strong_areas"]:
            lines.append(f"  ✓ {CATEGORY_LABELS.get(cat, cat.title())}")
        lines.append("")

    # ── Weak areas ────────────────────────────────────────────────────────────
    if summary["weak_areas"]:
        lines.append("AREAS TO IMPROVE:")
        for cat in summary["weak_areas"]:
            lines.append(f"  ✗ {CATEGORY_LABELS.get(cat, cat.title())}")
        lines.append("")

    # ── Revision suggestions ───────────────────────────────────────────────────
    if session_fb.get("weak_category_tips"):
        lines.append("-" * 65)
        lines.append("SUGGESTED TOPICS TO REVISE")
        lines.append("-" * 65)
        for cat, topics in session_fb["weak_category_tips"].items():
            lines.append(f"\n{CATEGORY_LABELS.get(cat, cat.title())}:")
            for topic in topics:
                lines.append(f"  - {topic}")
        lines.append("")

    # ── Per-question detail ────────────────────────────────────────────────────
    lines.append("=" * 65)
    lines.append("DETAILED QUESTION REVIEW")
    lines.append("=" * 65)

    for i, question in enumerate(questions):
        result      = eval_results.get(i)
        answer_text = answers.get(i, "")
        score       = scores.get(i, 0)
        lbl, _      = get_score_label(score)

        lines.append(f"\nQ{i+1}: {question['question']}")
        lines.append(f"Category  : {CATEGORY_LABELS.get(question.get('category',''), 'General')}")
        lines.append(f"Score     : {score}/100 ({lbl})")

        if answer_text.strip():
            lines.append(f"\nYour Answer:")
            # Wrap long lines at 60 chars
            words   = answer_text.split()
            line_buf = []
            char_count = 0
            for word in words:
                if char_count + len(word) + 1 > 60:
                    lines.append("  " + " ".join(line_buf))
                    line_buf   = [word]
                    char_count = len(word)
                else:
                    line_buf.append(word)
                    char_count += len(word) + 1
            if line_buf:
                lines.append("  " + " ".join(line_buf))
        else:
            lines.append("Your Answer: (skipped)")

        if result:
            kw = result.get("keyword_coverage", {})
            al = result.get("answer_length",    {})
            rr = result.get("role_relevance",   {})
            cl = result.get("clarity",          {})
            lines.append(f"\nScore Breakdown:")
            lines.append(f"  Keyword Coverage : {kw.get('score',0):>3}/40  "
                         f"(matched {len(kw.get('matched',[]))}/{kw.get('total',0)} keywords)")
            lines.append(f"  Answer Length    : {al.get('score',0):>3}/20  "
                         f"({al.get('word_count',0)} words)")
            lines.append(f"  Role Relevance   : {rr.get('score',0):>3}/25")
            lines.append(f"  Clarity          : {cl.get('score',0):>3}/15")

            feedback = generate_feedback(result)
            if feedback["suggestions"]:
                lines.append("\nFeedback:")
                for suggestion in feedback["suggestions"][:2]:
                    # Strip emoji for plain text
                    clean = suggestion.encode("ascii", errors="ignore").decode()
                    lines.append(f"  * {clean.strip()}")

        lines.append("\n" + "-" * 65)

    # ── Footer ────────────────────────────────────────────────────────────────
    lines.append("")
    lines.append("=" * 65)
    lines.append("    Smart Interview Prep Assistant | Built with Python + Streamlit")
    lines.append("=" * 65)

    return "\n".join(lines)


# ─── PDF report builder ───────────────────────────────────────────────────────

def build_pdf_report(session_state) -> bytes:
    """
    Build a PDF interview report using fpdf2.
    Returns bytes that can be offered as a download.
    """
    try:
        from fpdf import FPDF
    except ImportError:
        return b""

    summary      = build_session_summary(session_state)
    questions    = session_state.get("questions", [])
    answers      = session_state.get("answers", {})
    scores       = session_state.get("scores", {})
    eval_results = session_state.get("eval_results", {})
    all_results  = list(eval_results.values())
    cat_scores   = get_category_score_summary(all_results) if all_results else {}
    session_fb   = generate_session_feedback(all_results)
    label, _     = get_score_label(int(summary["avg_score"]))

    pdf = FPDF()
    pdf.set_auto_page_break(auto=True, margin=15)
    pdf.add_page()

    # ── Title page ────────────────────────────────────────────────────────────
    pdf.set_font("Helvetica", "B", 20)
    pdf.set_text_color(83, 74, 183)
    pdf.cell(0, 12, "Smart Interview Prep Assistant", ln=True, align="C")

    pdf.set_font("Helvetica", "", 14)
    pdf.set_text_color(50, 50, 50)
    pdf.cell(0, 8, "Performance Report", ln=True, align="C")
    pdf.ln(4)

    # Meta info
    pdf.set_font("Helvetica", "", 10)
    pdf.set_text_color(100, 100, 100)
    pdf.cell(0, 6, f"Generated: {summary['timestamp']}", ln=True, align="C")
    pdf.cell(0, 6, f"Role: {summary['role']}  |  Difficulty: {summary['difficulty']}", ln=True, align="C")
    pdf.ln(6)

    # Divider
    pdf.set_draw_color(200, 200, 200)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(6)

    # ── Summary stats ─────────────────────────────────────────────────────────
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(40, 40, 40)
    pdf.cell(0, 8, "Summary", ln=True)
    pdf.ln(2)

    stats = [
        ("Questions Answered", f"{summary['answered']} / {summary['total_questions']}"),
        ("Average Score",      f"{summary['avg_score']} / 100"),
        ("Overall Rating",     label),
    ]

    pdf.set_font("Helvetica", "", 11)
    for stat_label, stat_value in stats:
        pdf.set_text_color(80, 80, 80)
        pdf.cell(70, 7, stat_label + ":", ln=False)
        pdf.set_text_color(40, 40, 40)
        pdf.set_font("Helvetica", "B", 11)
        pdf.cell(0, 7, stat_value, ln=True)
        pdf.set_font("Helvetica", "", 11)

    pdf.ln(3)

    # Readiness message
    pdf.set_font("Helvetica", "I", 10)
    pdf.set_text_color(80, 80, 80)
    clean_msg = session_fb["readiness_message"].encode("ascii", errors="ignore").decode()
    pdf.multi_cell(0, 6, clean_msg)
    pdf.ln(4)

    # ── Category scores ────────────────────────────────────────────────────────
    if cat_scores:
        pdf.line(15, pdf.get_y(), 195, pdf.get_y())
        pdf.ln(4)
        pdf.set_font("Helvetica", "B", 13)
        pdf.set_text_color(40, 40, 40)
        pdf.cell(0, 8, "Category Scores", ln=True)
        pdf.ln(2)

        for cat, score in cat_scores.items():
            cat_label = CATEGORY_LABELS.get(cat, cat.title())
            lbl, _    = get_score_label(int(score))
            pdf.set_font("Helvetica", "", 10)
            pdf.set_text_color(80, 80, 80)
            pdf.cell(80, 6, cat_label, ln=False)
            pdf.set_text_color(40, 40, 40)
            pdf.cell(30, 6, f"{score:.1f}/100", ln=False)
            pdf.set_font("Helvetica", "B", 10)
            pdf.cell(0, 6, f"[{lbl}]", ln=True)

        pdf.ln(4)

    # ── Per-question details ───────────────────────────────────────────────────
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 13)
    pdf.set_text_color(40, 40, 40)
    pdf.cell(0, 10, "Detailed Question Review", ln=True)
    pdf.line(15, pdf.get_y(), 195, pdf.get_y())
    pdf.ln(4)

    for i, question in enumerate(questions):
        result      = eval_results.get(i)
        answer_text = answers.get(i, "")
        score       = scores.get(i, 0)
        lbl, _      = get_score_label(score)

        # Question number + score
        pdf.set_font("Helvetica", "B", 11)
        pdf.set_text_color(83, 74, 183)
        pdf.cell(0, 7, f"Q{i+1}  [{score}/100 - {lbl}]", ln=True)

        # Question text
        pdf.set_font("Helvetica", "", 10)
        pdf.set_text_color(40, 40, 40)
        clean_q = question["question"].encode("ascii", errors="ignore").decode()
        pdf.multi_cell(0, 5, clean_q)
        pdf.ln(2)

        # Answer
        if answer_text.strip():
            pdf.set_font("Helvetica", "I", 9)
            pdf.set_text_color(80, 80, 80)
            clean_a = answer_text.encode("ascii", errors="ignore").decode()
            pdf.multi_cell(0, 5, f"Answer: {clean_a}")
        else:
            pdf.set_font("Helvetica", "I", 9)
            pdf.set_text_color(150, 150, 150)
            pdf.cell(0, 5, "Answer: (skipped)", ln=True)

        # Feedback
        if result:
            feedback = generate_feedback(result)
            if feedback["suggestions"]:
                pdf.ln(1)
                pdf.set_font("Helvetica", "", 9)
                pdf.set_text_color(100, 100, 100)
                for suggestion in feedback["suggestions"][:1]:
                    clean_s = suggestion.encode("ascii", errors="ignore").decode()
                    pdf.multi_cell(0, 5, f"Tip: {clean_s.strip()}")

        pdf.ln(3)
        pdf.set_draw_color(220, 220, 220)
        pdf.line(15, pdf.get_y(), 195, pdf.get_y())
        pdf.ln(3)

        # Page break if close to bottom
        if pdf.get_y() > 260:
            pdf.add_page()

    # Output as bytes
    return bytes(pdf.output())


# ─── Main report page renderer ────────────────────────────────────────────────

def render_report():
    """Render the Report Download page."""
    st.markdown("## 📥 Download Your Interview Report")

    scores    = st.session_state.get("scores", {})
    questions = st.session_state.get("questions", [])

    if not scores or not questions:
        st.warning("⚠️ No interview data found. Complete a mock interview first.")
        if st.button("← Back to Setup"):
            st.session_state["current_page"] = "question_generator"
            st.rerun()
        return

    summary   = build_session_summary(st.session_state)
    label, _  = get_score_label(int(summary["avg_score"]))

    # ── Report preview ─────────────────────────────────────────────────────────
    st.markdown("### 📋 Report Summary")
    col1, col2, col3 = st.columns(3)
    col1.metric("Role",           summary["role"])
    col2.metric("Average Score",  f"{summary['avg_score']}/100")
    col3.metric("Rating",         label)

    st.markdown("---")
    st.markdown("### 💾 Choose Format")

    # ── Text report ────────────────────────────────────────────────────────────
    st.markdown("#### 📄 Plain Text Report (.txt)")
    st.caption(
        "A readable .txt file with all questions, answers, scores, and feedback. "
        "Works everywhere, no special software needed."
    )

    if st.button("📄 Generate Text Report", use_container_width=False):
        with st.spinner("Building your report..."):
            text_content = build_text_report(st.session_state)

        file_name = f"interview_report_{summary['role'].replace(' ','_').lower()}.txt"

        st.download_button(
            label="⬇️ Download .txt Report",
            data=text_content.encode("utf-8"),
            file_name=file_name,
            mime="text/plain",
            use_container_width=True,
        )
        st.success("✅ Text report ready! Click the button above to download.")

        with st.expander("👀 Preview Report", expanded=False):
            st.text(text_content[:2000] + ("\n... (truncated for preview)" if len(text_content) > 2000 else ""))

    st.markdown("---")

    # ── PDF report ─────────────────────────────────────────────────────────────
    st.markdown("#### 📑 PDF Report (.pdf)")
    st.caption(
        "A formatted PDF document with a clean layout. "
        "Great for saving to your portfolio or sharing with a mentor."
    )

    if st.button("📑 Generate PDF Report", use_container_width=False):
        with st.spinner("Building your PDF report..."):
            try:
                pdf_bytes = build_pdf_report(st.session_state)
                if pdf_bytes:
                    file_name = f"interview_report_{summary['role'].replace(' ','_').lower()}.pdf"
                    st.download_button(
                        label="⬇️ Download PDF Report",
                        data=pdf_bytes,
                        file_name=file_name,
                        mime="application/pdf",
                        use_container_width=True,
                    )
                    st.success("✅ PDF report ready! Click the button above to download.")
                else:
                    st.error(
                        "❌ PDF generation failed. Make sure `fpdf2` is installed: "
                        "`pip install fpdf2`"
                    )
            except Exception as e:
                st.error(f"❌ Error generating PDF: {e}")

    st.markdown("---")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("← Back to Dashboard", use_container_width=True):
            st.session_state["current_page"] = "dashboard"
            st.rerun()
    with col2:
        if st.button("🔁 New Interview", use_container_width=True):
            for key in ["answers", "scores", "eval_results",
                        "current_q_index", "interview_done", "questions"]:
                st.session_state.pop(key, None)
            st.session_state["current_page"] = "question_generator"
            st.rerun()
