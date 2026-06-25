# app.py
# Main entry point for the Smart Interview Prep Assistant.
# Run with: streamlit run app.py
#
# This file handles:
#   - Page routing via st.session_state["current_page"]
#   - Sidebar navigation with step progress indicators
#   - CSS loading
#   - Session state initialisation

import streamlit as st
from utils.constants import APP_NAME, APP_ICON, APP_VERSION

# ── Page config (must be the very first Streamlit call) ───────────────────────
st.set_page_config(
    page_title=APP_NAME,
    page_icon=APP_ICON,
    layout="wide",
    initial_sidebar_state="expanded",
)


# ── Load custom CSS ────────────────────────────────────────────────────────────
def load_css():
    """Inject custom CSS from assets/style.css."""
    try:
        with open("assets/style.css", "r") as f:
            css = f.read()
        st.markdown(f"<style>{css}</style>", unsafe_allow_html=True)
    except FileNotFoundError:
        pass  # CSS is optional; app works without it


load_css()


# ── Session state initialisation ──────────────────────────────────────────────
def init_session_state():
    """Set default values for all session state keys on first load."""
    defaults = {
        "current_page":    "resume_upload",
        "resume_loaded":   False,
        "resume_text":     "",
        "detected_skills": [],
        "skills_by_cat":   {},
        "resume_file_name": "",
        "selected_role":   "",
        "difficulty":      "Intermediate",
        "questions":       [],
        "answers":         {},
        "scores":          {},
        "eval_results":    {},
        "current_q_index": 0,
        "interview_done":  False,
    }
    for key, value in defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value


init_session_state()


# ── Navigation helpers ─────────────────────────────────────────────────────────
PAGES = [
    {
        "key":   "resume_upload",
        "label": "Upload Resume",
        "icon":  "📄",
        "step":  1,
    },
    {
        "key":   "question_generator",
        "label": "Setup Interview",
        "icon":  "🎯",
        "step":  2,
    },
    {
        "key":   "mock_interview",
        "label": "Mock Interview",
        "icon":  "🎤",
        "step":  3,
    },
    {
        "key":   "dashboard",
        "label": "Dashboard",
        "icon":  "📊",
        "step":  4,
    },
    {
        "key":   "report",
        "label": "Download Report",
        "icon":  "📥",
        "step":  5,
    },
]


def get_step_status(page_key: str) -> str:
    """
    Return 'done', 'active', or 'pending' for a given page.
    Used to colour the sidebar step indicators.
    """
    current = st.session_state.get("current_page", "resume_upload")
    page_order = [p["key"] for p in PAGES]

    try:
        current_idx = page_order.index(current)
        this_idx    = page_order.index(page_key)
    except ValueError:
        return "pending"

    if this_idx < current_idx:
        return "done"
    elif this_idx == current_idx:
        return "active"
    else:
        return "pending"


# ── Sidebar ────────────────────────────────────────────────────────────────────
def render_sidebar():
    with st.sidebar:
        # Logo area
        st.markdown(
            f"""
            <div class="app-logo">
                <div class="app-logo-icon">{APP_ICON}</div>
                <div>
                    <div class="app-logo-text">{APP_NAME}</div>
                    <div class="app-logo-sub">v{APP_VERSION} · 100% Offline</div>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        # Session context pill
        role = st.session_state.get("selected_role", "")
        diff = st.session_state.get("difficulty", "")
        if role:
            st.markdown(
                f"<div style='font-size:0.75rem; color:#a89cff; "
                f"padding:6px 10px; background:rgba(255,255,255,0.07); "
                f"border-radius:6px; margin-bottom:12px;'>"
                f"🎯 {role}<br>🎓 {diff}</div>",
                unsafe_allow_html=True,
            )

        st.markdown(
            "<div style='font-size:0.68rem; color:#8070cc; "
            "text-transform:uppercase; letter-spacing:0.1em; "
            "margin-bottom:8px;'>Navigation</div>",
            unsafe_allow_html=True,
        )

        # Step buttons
        for page in PAGES:
            status = get_step_status(page["key"])
            is_active = (status == "active")

            # Visual step number style
            if status == "done":
                num_style  = "background:#1D9E75; color:#fff;"
                num_symbol = "✓"
            elif status == "active":
                num_style  = "background:#534AB7; color:#fff;"
                num_symbol = str(page["step"])
            else:
                num_style  = "background:rgba(255,255,255,0.12); color:#aaa;"
                num_symbol = str(page["step"])

            label_color = "#ffffff" if is_active else "#c4bdff"

            st.markdown(
                f"""
                <div style="display:flex; align-items:center; gap:10px;
                            padding:7px 10px; border-radius:8px; margin:2px 0;
                            background:{'rgba(255,255,255,0.10)' if is_active else 'transparent'};">
                    <div style="width:22px; height:22px; border-radius:50%;
                                display:flex; align-items:center; justify-content:center;
                                font-size:0.72rem; font-weight:700; flex-shrink:0;
                                {num_style}">{num_symbol}</div>
                    <span style="font-size:0.86rem; color:{label_color};
                                 font-weight:{'600' if is_active else '400'};">
                        {page['icon']} {page['label']}
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )

            # Invisible click area mapped to each page
            if st.button(
                f"Go to {page['label']}",
                key=f"nav_{page['key']}",
                use_container_width=True,
            ):
                st.session_state["current_page"] = page["key"]
                st.rerun()
            # Hide the button text with CSS trick — the label above is the visual
            

        st.markdown("---")

        # Progress summary in sidebar
        answered     = len(st.session_state.get("answers", {}))
        total_q      = len(st.session_state.get("questions", []))
        resume_ready = st.session_state.get("resume_loaded", False)

        st.markdown(
            "<div style='font-size:0.68rem; color:#8070cc; "
            "text-transform:uppercase; letter-spacing:0.1em; "
            "margin-bottom:8px;'>Session Status</div>",
            unsafe_allow_html=True,
        )

        status_items = [
            ("Resume",    "✅ Loaded" if resume_ready else "⏳ Pending"),
            ("Questions", f"{total_q} generated" if total_q else "⏳ Pending"),
            ("Answered",  f"{answered} / {total_q}" if total_q else "—"),
        ]
        for s_label, s_value in status_items:
            st.markdown(
                f"<div style='display:flex; justify-content:space-between; "
                f"font-size:0.8rem; padding:3px 0; color:#c4bdff;'>"
                f"<span>{s_label}</span><span style='color:#ffffff;'>{s_value}</span></div>",
                unsafe_allow_html=True,
            )

        st.markdown("<br>", unsafe_allow_html=True)
        st.markdown(
            "<div style='font-size:0.7rem; color:#6a5f9e; text-align:center; "
            "line-height:1.5;'>🔒 Fully offline · No API keys<br>"
            "All data stays on your device</div>",
            unsafe_allow_html=True,
        )


render_sidebar()


# ── Page routing ───────────────────────────────────────────────────────────────
# Import components lazily (inside the routing block) to avoid circular imports.

current_page = st.session_state.get("current_page", "resume_upload")

if current_page == "resume_upload":
    from components.resume_upload import render_resume_upload
    render_resume_upload()

elif current_page == "question_generator":
    from components.question_generator import render_question_generator
    render_question_generator()

elif current_page == "mock_interview":
    from components.mock_interview import render_mock_interview
    render_mock_interview()

elif current_page == "dashboard":
    from components.dashboard import render_dashboard
    render_dashboard()

elif current_page == "report":
    from components.report import render_report
    render_report()

else:
    st.error(f"Unknown page: '{current_page}'. Please use the sidebar to navigate.")
    st.session_state["current_page"] = "resume_upload"
    st.rerun()
