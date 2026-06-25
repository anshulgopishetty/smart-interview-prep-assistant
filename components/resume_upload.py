# components/resume_upload.py
# Streamlit UI component for the Resume Upload page.
# Handles file upload, displays extracted text, and shows detected skills.

import streamlit as st
from core.resume_parser import parse_resume
from core.skill_extractor import extract_skills, format_skills_for_display


def render_resume_upload():
    """
    Render the full Resume Upload page.
    Stores parsed resume text and detected skills in st.session_state.
    """
    st.markdown("## 📄 Upload Your Resume")
    st.markdown(
        "Upload your resume so we can detect your skills and personalise "
        "your interview questions. Supports **PDF** and **TXT** formats."
    )

    # ── File uploader ──────────────────────────────────────────────────────────
    uploaded_file = st.file_uploader(
        label="Choose your resume file",
        type=["pdf", "txt"],
        help="If your PDF is scanned/image-based, save your resume as a .txt file instead.",
        key="resume_file_uploader",
    )

    # ── Sample resume option ───────────────────────────────────────────────────
    st.markdown("---")
    col1, col2 = st.columns([3, 1])
    with col1:
        st.markdown("**Don't have a resume handy?** Use our sample resume to explore the app.")
    with col2:
        use_sample = st.button("📋 Use Sample Resume", use_container_width=True)

    # ── Process uploaded file ──────────────────────────────────────────────────
    if use_sample:
        _load_sample_resume()

    elif uploaded_file is not None:
        _process_uploaded_file(uploaded_file)

    # ── Display results if resume is already parsed ────────────────────────────
    if st.session_state.get("resume_text"):
        _display_resume_results()


def _load_sample_resume():
    """Load the sample resume from sample_data/ into session state."""
    try:
        with open("sample_data/sample_resume.txt", "r", encoding="utf-8") as f:
            text = f.read()

        skills_data = extract_skills(text)

        st.session_state["resume_text"]      = text
        st.session_state["detected_skills"]  = skills_data["all_skills"]
        st.session_state["skills_by_cat"]    = skills_data["by_category"]
        st.session_state["resume_file_name"] = "sample_resume.txt"
        st.session_state["resume_loaded"]    = True

        st.success("✅ Sample resume loaded! Scroll down to see detected skills.")
        st.rerun()

    except FileNotFoundError:
        st.error(
            "Sample resume file not found. "
            "Make sure `sample_data/sample_resume.txt` exists."
        )


def _process_uploaded_file(uploaded_file):
    """Parse the uploaded file and store results in session state."""
    with st.spinner("Extracting text from your resume..."):
        result = parse_resume(uploaded_file)

    if not result["success"]:
        st.error(f"❌ {result['error']}")
        return

    # Extract skills from the parsed text
    skills_data = extract_skills(result["text"])

    # Store everything in session state
    st.session_state["resume_text"]      = result["text"]
    st.session_state["detected_skills"]  = skills_data["all_skills"]
    st.session_state["skills_by_cat"]    = skills_data["by_category"]
    st.session_state["resume_file_name"] = result["file_name"]
    st.session_state["resume_loaded"]    = True

    st.success(
        f"✅ Resume parsed successfully! "
        f"({result['word_count']} words extracted, "
        f"{skills_data['skill_count']} skills detected)"
    )
    st.rerun()


def _display_resume_results():
    """Show parsed resume text and detected skills."""
    st.markdown("---")

    # ── Stats strip ───────────────────────────────────────────────────────────
    resume_text     = st.session_state.get("resume_text", "")
    detected_skills = st.session_state.get("detected_skills", [])
    file_name       = st.session_state.get("resume_file_name", "Unknown")

    col1, col2, col3 = st.columns(3)
    col1.metric("📁 File", file_name[:25] + ("…" if len(file_name) > 25 else ""))
    col2.metric("📝 Words Extracted", len(resume_text.split()))
    col3.metric("🔍 Skills Detected", len(detected_skills))

    st.markdown("---")

    # ── Detected skills ───────────────────────────────────────────────────────
    st.markdown("### 🔍 Detected Skills")

    skills_display = format_skills_for_display(
        {"by_category": st.session_state.get("skills_by_cat", {})}
    )

    if skills_display:
        cols = st.columns(2)
        for idx, (category_label, skills) in enumerate(skills_display.items()):
            with cols[idx % 2]:
                st.markdown(f"**{category_label}**")
                # Display skills as inline tags using markdown
                tags = "  ".join([f"`{s}`" for s in skills])
                st.markdown(tags)
                st.markdown("")
    else:
        st.warning(
            "⚠️ No skills were detected automatically. "
            "This sometimes happens if your resume uses unusual formatting. "
            "You can still proceed — questions will be based on your selected role."
        )

    # ── Extracted text preview ────────────────────────────────────────────────
    with st.expander("📃 View Extracted Resume Text", expanded=False):
        st.text_area(
            label="Extracted Text",
            value=resume_text,
            height=300,
            disabled=True,
            label_visibility="collapsed",
        )

    # ── Action buttons ────────────────────────────────────────────────────────
    st.markdown("---")
    col1, col2 = st.columns(2)

    with col1:
        if st.button("🔄 Upload a Different Resume", use_container_width=True):
            # Clear resume-related session state
            for key in ["resume_text", "detected_skills", "skills_by_cat",
                        "resume_file_name", "resume_loaded"]:
                st.session_state.pop(key, None)
            st.rerun()

    with col2:
        if st.button("➡️ Next: Select Role & Difficulty", type="primary", use_container_width=True):
            st.session_state["current_page"] = "question_generator"
            st.rerun()
