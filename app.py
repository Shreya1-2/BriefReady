import streamlit as st
from core.extractor import extract_requirements
from core.generator import (
    generate_project_brief,
    generate_deliverables,
    generate_prioritised_questions,
)

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="BriefReady | ClarityForge",
    page_icon="✦",
    layout="wide",
    initial_sidebar_state="expanded",
)

# ---------------- CUSTOM CSS ----------------

# ---------------- CUSTOM CSS ----------------
st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');

/* ================= GLOBAL ================= */

html, body, [class*="css"] {
    font-family: 'Inter', sans-serif;
}

.stApp {
    background: #090B14 !important;
    color: #F5F5FA !important;
}

/* TOP HEADER */

header[data-testid="stHeader"] {
    background: #090B14 !important;
}

[data-testid="stToolbar"] {
    background: transparent !important;
}

/* ================= SIDEBAR ================= */

section[data-testid="stSidebar"] {
    background: #101321 !important;
    border-right: 1px solid #343653 !important;
}

section[data-testid="stSidebar"] > div {
    background: #101321 !important;
}

section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"],
section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {
    color: #D8D9ED !important;
}

section[data-testid="stSidebar"] h2 {
    color: #FFFFFF !important;
    font-weight: 800 !important;
}

section[data-testid="stSidebar"] h3 {
    color: #B9ADFF !important;
    font-weight: 700 !important;
}

section[data-testid="stSidebar"] [data-testid="stCaptionContainer"],
section[data-testid="stSidebar"] [data-testid="stCaptionContainer"] p {
    color: #AEB4CC !important;
}

section[data-testid="stSidebar"] hr {
    border-color: #343653 !important;
}

section[data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p:hover {
    color: #B9AFFF !important;
}

/* ================= HERO ================= */

.hero {
    padding: 32px;
    border-radius: 18px;
    background: linear-gradient(120deg, #17172F, #202047, #151B35);
    border: 1px solid #34365C;
    margin-bottom: 25px;
}

.hero h1 {
    font-size: 38px;
    font-weight: 800;
    margin-bottom: 8px;
    color: #FFFFFF;
}

.hero p {
    color: #C5C6E0 !important;
    font-size: 15px;
}

/* ================= SECTION HEADINGS ================= */

.section-title {
    font-size: 21px;
    font-weight: 700;
    color: #F5F5FA !important;
    margin: 20px 0 10px;
}

/* ================= INFO CARDS ================= */

.info-card {
    background: #141827 !important;
    border: 1px solid #343953 !important;
    border-radius: 14px;
    padding: 20px;
    min-height: 125px;
}

.info-card h3 {
    color: #B9ADFF !important;
    font-size: 17px;
}

.info-card p {
    color: #C0C5D8 !important;
    font-size: 13px;
}

/* ================= RESULT CARDS ================= */

.result-card {
    background: #141827 !important;
    border: 1px solid #343953 !important;
    border-radius: 12px;
    padding: 17px;
    margin-bottom: 12px;
    color: #F5F5FA !important;
}

.result-card b {
    color: #FFFFFF !important;
}

/* ================= EVIDENCE ================= */

.evidence {
    background: #20243A !important;
    border-left: 3px solid #9B8CFF;
    padding: 10px;
    border-radius: 5px;
    color: #E0DEFF !important;
    font-size: 13px;
}

/* ================= ALERT BOXES ================= */
/* Fixes white/light-blue Streamlit info boxes */

div[data-testid="stAlert"],
div[data-testid="stAlert"] > div,
div[data-testid="stAlert"] > div > div,
div[role="alert"] {
    background: #171B2D !important;
    background-color: #171B2D !important;
    border: 1px solid #454064 !important;
    border-radius: 10px !important;
    color: #E5E3F5 !important;
    box-shadow: none !important;
}

/* Alert inner content */

div[data-testid="stAlert"] [data-testid="stMarkdownContainer"],
div[data-testid="stAlert"] [data-testid="stMarkdownContainer"] p,
div[data-testid="stAlert"] p {
    background: transparent !important;
    background-color: transparent !important;
    color: #E5E3F5 !important;
}

/* Alert icons */

div[data-testid="stAlert"] svg {
    color: #A99EFF !important;
}

/* ================= TEXT AREA ================= */

.stTextArea textarea {
    background: #111625 !important;
    background-color: #111625 !important;
    color: #FFFFFF !important;
    border: 1px solid #454C6B !important;
    border-radius: 12px !important;
    caret-color: #B9ADFF !important;
}

.stTextArea textarea::placeholder {
    color: #929AB5 !important;
    opacity: 1 !important;
}

/* ================= TEXT INPUT ================= */

.stTextInput input {
    background: #111625 !important;
    color: #FFFFFF !important;
    border: 1px solid #454C6B !important;
    border-radius: 10px !important;
}

.stTextInput input::placeholder {
    color: #929AB5 !important;
    opacity: 1 !important;
}

/* ================= SELECT BOX ================= */

.stSelectbox div[data-baseweb="select"] > div {
    background: #171B2D !important;
    color: #FFFFFF !important;
    border-color: #454C6B !important;
}

/* ================= BUTTONS ================= */

.stButton > button {
    background: linear-gradient(90deg, #7165E8, #4C72D9) !important;
    color: #FFFFFF !important;
    border: 1px solid transparent !important;
    border-radius: 10px !important;
    padding: 12px 25px;
    font-weight: 600;
    min-height: 45px;
}

.stButton > button:hover {
    background: linear-gradient(90deg, #887CF5, #6388EE) !important;
    border: 1px solid #B9ADFF !important;
    color: #FFFFFF !important;
}

/* ================= DOWNLOAD BUTTON ================= */

.stDownloadButton > button {
    background: #20243A !important;
    color: #E6E4FF !important;
    border: 1px solid #625B9C !important;
    border-radius: 10px !important;
}

.stDownloadButton > button:hover {
    background: #302B50 !important;
    border-color: #B9ADFF !important;
    color: #FFFFFF !important;
}

/* ================= METRICS ================= */

[data-testid="stMetricLabel"] {
    color: #BFC3D8 !important;
}

[data-testid="stMetricValue"] {
    color: #FFFFFF !important;
}

/* ================= EXPANDER ================= */

[data-testid="stExpander"] {
    background: #141827 !important;
    border: 1px solid #343953 !important;
    border-radius: 10px !important;
}

[data-testid="stExpander"] summary {
    color: #E6E4FF !important;
}

[data-testid="stExpander"] summary:hover {
    color: #B9ADFF !important;
}

/* ================= CHECKBOX ================= */

[data-testid="stCheckbox"] label,
[data-testid="stCheckbox"] p {
    color: #D8DAE8 !important;
}

/* ================= DIVIDERS ================= */

.stApp hr {
    border-color: #343953 !important;
}

/* ================= GENERAL TEXT ================= */

.stApp p,
.stApp li {
    color: #D8DAE8;
}

/* ================= FOOTER ================= */

.footer {
    text-align: center;
    color: #A1A8C0 !important;
    padding: 30px 0 10px;
    font-size: 12px;
}

</style>
""",
    unsafe_allow_html=True,
)


# ---------------- SIDEBAR ----------------
with st.sidebar:
    st.markdown("## ✦ BriefReady")
    st.caption("by ClarityForge")
    st.divider()

    st.markdown("### Workspace")
    st.markdown("🏠 New Analysis")
    st.markdown("📋 Project Brief")
    st.markdown("⚙️ Settings")

    st.divider()

    st.markdown("### About")
    st.caption("Evidence-First Requirement Intelligence")

    st.markdown("---")
    st.caption("BuildWithBold | Final Round")

# ---------------- HEADER ----------------
st.markdown(
    """
<div class="hero">
    <h1>Don't guess the project.<br>Clarify it first.</h1>
    <p>
        Transform informal client requests into structured,
        evidence-backed project requirements.
    </p>
</div>
""",
    unsafe_allow_html=True,
)

# ---------------- INPUT SECTION ----------------
st.markdown(
    '<div class="section-title">Start with a project request</div>',
    unsafe_allow_html=True,
)

st.write(
    "Paste the original message received from your client. "
    "BriefReady will analyse the requirements without "
    "inventing missing information."
)

project_request = st.text_area(
    "Original project request",
    height=220,
    placeholder=(
        "Example: Build a modern website for my restaurant. "
        "Customers should be able to view the menu and contact us..."
    ),
    label_visibility="collapsed",
)

col1, col2 = st.columns([1, 4])

with col1:
    analyse = st.button("✦ Analyse Request", use_container_width=True)

with col2:
    st.caption("AI-powered analysis | Evidence-backed results")

# ---------------- AI ANALYSIS ----------------
if analyse:
    if not project_request.strip():
        st.warning("Please enter a project request first.")
    else:
        try:
            with st.spinner("Analysing your project request..."):
                result = extract_requirements(project_request)

            # Save the latest successful analysis
            st.session_state["analysis_result"] = result
            st.session_state["original_request"] = project_request

            # Give each successful analysis a fresh editable-brief widget key
            st.session_state["analysis_version"] = (
                st.session_state.get("analysis_version", 0) + 1
            )
            st.session_state.pop("brief_to_copy", None)

            # Reset the previous deliverables checklist
            for key in list(st.session_state.keys()):
                if key.startswith("deliverable_"):
                    del st.session_state[key]

            st.success("Project request analysed successfully!")

        except ValueError as error:
            st.warning(str(error))

        except Exception:
            st.error(
                "Analysis could not be completed. "
                "Please check your API connection and try again."
            )

# ---------------- RESULTS ----------------
if "analysis_result" in st.session_state:

    result = st.session_state["analysis_result"]
    original_request = st.session_state["original_request"]

    st.divider()

    st.markdown(
        '<div class="section-title">Analysis Results</div>',
        unsafe_allow_html=True,
    )

    confirmed = result.get("confirmed", [])
    unclear = result.get("unclear", [])
    missing = result.get("missing", [])

    # Summary counts
    c1, c2, c3 = st.columns(3)

    c1.metric("✓ Confirmed", len(confirmed))
    c2.metric("◉ Unclear", len(unclear))
    c3.metric("✕ Missing", len(missing))

    # CONFIRMED
    st.markdown(
        '<div class="section-title">✓ Confirmed Requirements</div>',
        unsafe_allow_html=True,
    )

    if confirmed:
        for item in confirmed:
            requirement = item.get("requirement", "Not specified")
            evidence = item.get("evidence", "")

            st.markdown(
                f"""
                <div class="result-card">
                    <b>{requirement}</b>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if evidence and evidence in original_request:
                st.markdown(
                    f"""
                    <div class="evidence">
                        <b>Source evidence:</b> "{evidence}"
                        <br>✓ Exact phrase verified in original request
                    </div>
                    """,
                    unsafe_allow_html=True,
                )
            else:
                st.warning(f"Evidence could not be verified for: {requirement}")
    else:
        st.info("No confirmed requirements identified.")

    # UNCLEAR
    st.markdown(
        '<div class="section-title">◉ Unclear Requirements</div>',
        unsafe_allow_html=True,
    )

    if unclear:
        for item in unclear:
            requirement = item.get("requirement", "Not specified")
            evidence = item.get("evidence", "")
            question = item.get("question", "Please clarify this requirement.")

            st.markdown(
                f"""
                <div class="result-card">
                    <b>{requirement}</b>
                </div>
                """,
                unsafe_allow_html=True,
            )

            if evidence:
                if evidence in original_request:
                    st.markdown(f"**Source evidence:** `{evidence}`")
                else:
                    st.warning("Unclear-item evidence could not be verified.")

            st.info(f"**Clarification question:** {question}")

    else:
        st.info("No unclear requirements identified.")

    # MISSING
    st.markdown(
        '<div class="section-title">✕ Missing Information</div>',
        unsafe_allow_html=True,
    )

    if missing:
        for item in missing:
            requirement = item.get("requirement", "Not specified")
            question = item.get("question", "Please provide more information.")

            st.markdown(
                f"""
                <div class="result-card">
                    <b>{requirement}</b>
                    <br>
                    <span style="color:#A8AEC3;font-size:13px;">
                        To be confirmed
                    </span>
                </div>
                """,
                unsafe_allow_html=True,
            )

            st.info(f"**Question for client:** {question}")

    else:
        st.info("No missing information identified.")

    # ORIGINAL REQUEST
    with st.expander("View Original Client Request"):
        st.write(original_request)

    # DOWNLOAD RESULTS
    st.download_button(
        label="Download Analysis as JSON",
        data=__import__("json").dumps(result, indent=4, ensure_ascii=False),
        file_name="briefready_analysis.json",
        mime="application/json",
    )


# ---------------- EDITABLE PROJECT BRIEF ----------------
if "analysis_result" in st.session_state:

    st.divider()

    st.markdown(
        '<div class="section-title">Editable Project Brief</div>',
        unsafe_allow_html=True,
    )

    result = st.session_state["analysis_result"]
    original_request = st.session_state["original_request"]

    generated_brief = generate_project_brief(original_request, result)

    edited_brief = st.text_area(
        "Edit your project brief",
        value=generated_brief,
        height=450,
        key=f"editable_project_brief_{st.session_state.get('analysis_version', 0)}",
    )

    col1, col2 = st.columns(2)

    with col1:
        st.download_button(
            "Download Project Brief",
            data=edited_brief,
            file_name="BriefReady_Project_Brief.txt",
            mime="text/plain",
            use_container_width=True,
        )

    with col2:
        st.button(
            "Copy Brief",
            on_click=lambda: st.session_state.update({"brief_to_copy": edited_brief}),
            use_container_width=True,
        )

    if st.session_state.get("brief_to_copy"):
        st.code(st.session_state["brief_to_copy"])
        st.caption("Select the text above and copy it.")


# ---------------- DELIVERABLES CHECKLIST ----------------
if "analysis_result" in st.session_state:

    st.divider()

    st.markdown(
        '<div class="section-title">Deliverables Checklist</div>',
        unsafe_allow_html=True,
    )

    deliverables = generate_deliverables(st.session_state["analysis_result"])

    st.caption(
        "Track confirmed requirements separately from items "
        "that still need client confirmation."
    )

    for index, item in enumerate(deliverables):

        name = item["name"]
        status = item["status"]

        if status == "Confirmed":
            st.checkbox(f"{name}  |  Confirmed", key=f"deliverable_{index}")

        elif status == "Needs clarification":
            st.markdown(f"◉ **{name}**")
            st.caption("Needs client clarification")

        else:
            st.markdown(f"○ **{name}**")
            st.caption("Pending client confirmation")


# ---------------- PRIORITISED CLIENT QUESTIONS ----------------
if "analysis_result" in st.session_state:

    st.divider()

    st.markdown(
        '<div class="section-title">Prioritised Client Questions</div>',
        unsafe_allow_html=True,
    )

    questions = generate_prioritised_questions(st.session_state["analysis_result"])

    st.caption("Resolve important uncertainties before project development begins.")

    if questions:

        for index, item in enumerate(questions, 1):

            priority = item["priority"]
            question = item["question"]
            requirement = item["requirement"]

            if priority == "High":
                st.markdown(f"🔴 **HIGH PRIORITY – Question {index}**")
            else:
                st.markdown(f"🟡 **MEDIUM PRIORITY – Question {index}**")

            st.markdown(f"**Related requirement:** {requirement}")
            st.info(question)

    else:
        st.success("No pending clarification questions!")


# ---------------- FEATURE OVERVIEW ----------------
st.markdown(
    '<div class="section-title">What BriefReady analyses</div>',
    unsafe_allow_html=True,
)

c1, c2, c3 = st.columns(3)

with c1:
    st.markdown(
        """
    <div class="info-card">
        <h3>✓ Confirmed</h3>
        <p>Requirements explicitly supported
        by the client's original wording.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

with c2:
    st.markdown(
        """
    <div class="info-card">
        <h3>◉ Unclear</h3>
        <p>Requirements that need additional
        explanation or clarification.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

with c3:
    st.markdown(
        """
    <div class="info-card">
        <h3>✕ Missing</h3>
        <p>Important project decisions that
        have not yet been provided.</p>
    </div>
    """,
        unsafe_allow_html=True,
    )

# ---------------- FOOTER ----------------
st.markdown(
    """
<div class="footer">
    BriefReady by ClarityForge · Evidence before assumptions.
</div>
""",
    unsafe_allow_html=True,
)
