import streamlit as st
import time
from gemini_client import init_gemini
from recommender import generate_university
from pdf_generator import generate_pdf

# ---------------- PAGE CONFIG ----------------
st.set_page_config(
    page_title="CareerGem 💎",
    page_icon="💎",
    layout="wide"
)

# ---------------- DARK MODE CSS ----------------
st.markdown("""
<style>
/* Global Dark Theme */
.stApp {
    background: linear-gradient(135deg, #0a0e27 0%, #1a1f3a 50%, #0f1419 100%);
    color: #e5e7eb;
}

.main {
    padding: 0rem 2rem;
}

/* Hero Section */
.hero {
    background: linear-gradient(135deg, #6366f1, #8b5cf6, #c084fc);
    padding: 3.5rem;
    border-radius: 24px;
    color: white;
    text-align: center;
    margin-bottom: 2.5rem;
    box-shadow: 0 25px 70px rgba(99, 102, 241, 0.5);
    position: relative;
    overflow: hidden;
}

.hero::before {
    content: '';
    position: absolute;
    top: 0;
    left: 0;
    right: 0;
    bottom: 0;
    background: radial-gradient(circle at top right, rgba(255,255,255,0.1), transparent);
    pointer-events: none;
}

.hero h1 {
    font-size: 3.5rem;
    margin-bottom: 0.5rem;
    font-weight: 800;
    position: relative;
    z-index: 1;
}

.hero p {
    font-size: 1.3rem;
    opacity: 0.95;
    position: relative;
    z-index: 1;
}

/* Card Styling */
.card {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    padding: 2rem;
    border-radius: 20px;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5);
    margin-bottom: 1.5rem;
    border: 1px solid #334155;
    transition: all 0.4s ease;
}

.card:hover {
    border-color: #6366f1;
    box-shadow: 0 15px 50px rgba(99, 102, 241, 0.4), 0 0 40px rgba(99, 102, 241, 0.2);
    transform: translateY(-2px);
}

.card h2, .card h3 {
    color: #f9fafb;
    margin-bottom: 1.2rem;
}

.card p, .card li {
    color: #cbd5e1;
    line-height: 1.8;
}

/* University Card */
.uni-card {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%);
    padding: 2rem;
    border-radius: 20px;
    border-left: 6px solid #6366f1;
    margin-bottom: 1.8rem;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.4);
    transition: all 0.3s ease;
    border: 1px solid #334155;
    position: relative;
    overflow: hidden;
}

.uni-card::after {
    content: '';
    position: absolute;
    top: 0;
    right: 0;
    width: 100px;
    height: 100px;
    background: radial-gradient(circle, rgba(99, 102, 241, 0.1), transparent);
    pointer-events: none;
}

.uni-card:hover {
    transform: translateY(-6px);
    box-shadow: 0 25px 70px rgba(99, 102, 241, 0.35);
    border-left-color: #8b5cf6;
    border-color: #475569;
}

.uni-title {
    font-size: 1.5rem;
    font-weight: 700;
    color: #f9fafb;
    margin-bottom: 1.2rem;
    position: relative;
    z-index: 1;
}

.uni-card p {
    color: #cbd5e1;
    margin: 0.7rem 0;
    font-size: 1.05rem;
    position: relative;
    z-index: 1;
}

.label {
    font-weight: 600;
    color: #94a3b8;
    display: inline-block;
    min-width: 150px;
}

/* Form Elements */
input[type="text"],
input[type="number"],
select,
.stTextInput input,
.stSelectbox select,
.stMultiSelect > div > div {
    background-color: #0f172a !important;
    color: #f9fafb !important;
    border: 1px solid #334155 !important;
    border-radius: 12px !important;
    padding: 0.7rem !important;
    transition: all 0.3s ease !important;
}

.stTextInput input:focus,
.stSelectbox select:focus {
    border-color: #6366f1 !important;
    box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.2) !important;
}

/* Labels */
label {
    color: #e5e7eb !important;
    font-weight: 500 !important;
    font-size: 0.95rem !important;
}

/* Form Submit Button - FIXED */
.stFormSubmitButton > button,
.stButton > button {
    background: linear-gradient(90deg, #6366f1, #8b5cf6) !important;
    color: #ffffff !important;
    border-radius: 14px !important;
    font-weight: 700 !important;
    font-size: 1.05rem !important;
    padding: 0.75rem 2rem !important;
    border: none !important;
    box-shadow: 0 10px 30px rgba(99, 102, 241, 0.5) !important;
    transition: all 0.3s ease !important;
    width: 100%;
    letter-spacing: 0.3px !important;
}

.stFormSubmitButton > button:hover,
.stButton > button:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 15px 40px rgba(99, 102, 241, 0.7) !important;
    background: linear-gradient(90deg, #7c3aed, #a855f7) !important;
}

.stFormSubmitButton > button:active,
.stButton > button:active {
    transform: translateY(-1px) !important;
}

/* Download Button */
.stDownloadButton > button {
    background: linear-gradient(90deg, #22c55e, #10b981) !important;
    color: #ffffff !important;
    border-radius: 14px !important;
    font-weight: 700 !important;
    font-size: 1.05rem !important;
    padding: 0.9rem 2rem !important;
    border: none !important;
    box-shadow: 0 10px 30px rgba(34, 197, 94, 0.5) !important;
    transition: all 0.3s ease !important;
    letter-spacing: 0.3px !important;
}

.stDownloadButton > button:hover {
    transform: translateY(-3px) !important;
    box-shadow: 0 15px 40px rgba(34, 197, 94, 0.7) !important;
    background: linear-gradient(90deg, #16a34a, #059669) !important;
}

/* Form Container */
.stForm {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

/* Hide default form border */
div[data-testid="stForm"] {
    background: transparent !important;
    border: none !important;
    padding: 0 !important;
}

/* Hide column containers */
div[data-testid="column"] > div {
    background: linear-gradient(135deg, #1e293b 0%, #0f172a 100%) !important;
    border: 1px solid #334155 !important;
    border-radius: 20px !important;
    padding: 2rem !important;
    box-shadow: 0 10px 40px rgba(0, 0, 0, 0.5) !important;
    transition: all 0.4s ease !important;
    margin-bottom: 1.5rem !important;
}

div[data-testid="column"] > div:hover {
    border-color: #6366f1 !important;
    box-shadow: 0 15px 50px rgba(99, 102, 241, 0.4), 0 0 40px rgba(99, 102, 241, 0.2) !important;
    transform: translateY(-2px) !important;
}

/* Subheaders */
h1, h2, h3, h4 {
    color: #f9fafb !important;
    font-weight: 700;
}

/* Spinner */
.stSpinner > div {
    border-top-color: #6366f1 !important;
}

/* Error/Warning Messages */
.stAlert {
    background-color: rgba(239, 68, 68, 0.15) !important;
    border: 1px solid #ef4444 !important;
    color: #fca5a5 !important;
    border-radius: 12px !important;
}

/* Multiselect */
.stMultiSelect [data-baseweb="tag"] {
    background-color: #6366f1 !important;
    color: white !important;
    border-radius: 8px !important;
}

.stMultiSelect [data-baseweb="tag"] svg {
    color: white !important;
}

/* Section Divider */
hr {
    border-color: #334155 !important;
}

/* Info Box Styling */
.info-item {
    background: rgba(99, 102, 241, 0.1);
    padding: 0.5rem 1rem;
    border-radius: 10px;
    display: inline-block;
    margin: 0.3rem 0;
    border: 1px solid rgba(99, 102, 241, 0.3);
}

/* Selectbox dropdown */
.stSelectbox [data-baseweb="select"] > div {
    background-color: #0f172a !important;
    border-color: #334155 !important;
}

/* Results Header */
.results-header {
    text-align: center;
    margin: 3rem 0 2rem 0;
    padding: 1.5rem;
    background: linear-gradient(135deg, rgba(99, 102, 241, 0.1), rgba(139, 92, 246, 0.1));
    border-radius: 16px;
    border: 1px solid rgba(99, 102, 241, 0.2);
}

.results-header h2 {
    font-size: 2.2rem;
    margin: 0;
    background: linear-gradient(135deg, #818cf8 0%, #c084fc 100%);
    -webkit-background-clip: text;
    -webkit-text-fill-color: transparent;
}
</style>
""", unsafe_allow_html=True)

# ---------------- HERO SECTION ----------------
st.markdown("""
<div class="hero">
    <h1>CareerGem 💎</h1>
    <p>Your AI-powered university & career counselor</p>
</div>
""", unsafe_allow_html=True)

# ---------------- FORM SECTION ----------------
left, right = st.columns([1.2, 1])

with left:
    st.subheader("🎓 Student Profile")

    with st.form("student_form"):
        name = st.text_input("Student Name *")
        gpa = st.text_input("GPA")
        grades = st.text_input("Secondary School Grades")
        test_score = st.text_input("SAT / ACT Score")
        english = st.text_input("IELTS / TOEFL Score")

        budget = st.selectbox(
            "Annual Budget",
            ["<$10,000", "$10,000–$20,000", "$20,000+"]
        )

        countries = st.multiselect(
            "Preferred Countries *",
            ["USA", "Canada", "UK", "Germany", "Australia"]
        )

        submitted = st.form_submit_button("💎 Get My University Matches")

with right:
    st.subheader("✨ How It Works")
    st.markdown("""
    <div style="margin-top: 1rem;">
        <p style="margin-bottom: 1rem; font-size: 1.05rem; line-height: 2;">
            <span style="color: #818cf8; font-weight: 700; font-size: 1.2rem;">1.</span> 
            <span style="margin-left: 0.5rem;">Enter your academic profile</span>
        </p>
        <p style="margin-bottom: 1rem; font-size: 1.05rem; line-height: 2;">
            <span style="color: #818cf8; font-weight: 700; font-size: 1.2rem;">2.</span> 
            <span style="margin-left: 0.5rem;">Select your budget & countries</span>
        </p>
        <p style="margin-bottom: 1rem; font-size: 1.05rem; line-height: 2;">
            <span style="color: #818cf8; font-weight: 700; font-size: 1.2rem;">3.</span> 
            <span style="margin-left: 0.5rem;">AI matches universities using Gemini 3</span>
        </p>
        <p style="margin-bottom: 0; font-size: 1.05rem; line-height: 2;">
            <span style="color: #818cf8; font-weight: 700; font-size: 1.2rem;">4.</span> 
            <span style="margin-left: 0.5rem;">Download a professional PDF report</span>
        </p>
    </div>
    """, unsafe_allow_html=True)

# ---------------- CACHE ----------------
@st.cache_data(show_spinner=False)
def get_recommendations(profile, selected_countries):
    model = init_gemini()
    universities = []
    used = []

    for country in selected_countries:
        uni = generate_university(
            model=model,
            profile=profile,
            used_universities=used,
            target_country=country
        )

        if uni and uni.get("name"):
            universities.append(uni)
            used.append(uni["name"])

        time.sleep(1)
        if len(universities) == 3:
            break

    return universities

# ---------------- RESULTS ----------------
if submitted:
    if not name or not countries:
        st.error("Please fill all required fields marked with *")
        st.stop()

    profile = {
        "gpa": gpa,
        "grades": grades,
        "test_score": test_score,
        "english": english,
        "budget": budget,
        "countries": ", ".join(countries)
    }

    with st.spinner("🔮 Finding the best universities for you..."):
        universities = get_recommendations(profile, countries)

    if not universities:
        st.error("API limit reached. Please wait a moment and try again.")
        st.stop()

    st.markdown("""
    <div class="results-header">
        <h2>🎯 Your Personalized University Matches</h2>
    </div>
    """, unsafe_allow_html=True)

    for i, uni in enumerate(universities, start=1):
        st.markdown(f"""
        <div class="uni-card">
            <div class="uni-title">{i}. {uni['name']} ({uni['country']})</div>
            <p><span class="label">Tuition:</span> {uni['tuition_per_year']}</p>
            <p><span class="label">Scholarship:</span> {uni['max_scholarship']}</p>
            <p><span class="label">Acceptance Chance:</span> {uni['acceptance_probability']}</p>
            <p><span class="label">Estimated Cost:</span> {uni['estimated_total_cost']}</p>
            <p><span class="label">Website:</span> {uni['website']}</p>
        </div>
        """, unsafe_allow_html=True)

    # ---------------- PDF ----------------
    pdf = generate_pdf(name, universities)
    pdf_path = "CareerGem_Report.pdf"
    pdf.output(pdf_path)

    with open(pdf_path, "rb") as f:
        st.download_button(
            "📄 Download Professional PDF Report",
            f,
            file_name="CareerGem_Report.pdf",
            mime="application/pdf"
        )