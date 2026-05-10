"""
app.py  –  NutriGuard Entry Point
Run: streamlit run app.py
"""

import streamlit as st

st.set_page_config(
    page_title="NutriGuard",
    page_icon="🌿",
    layout="wide",
    initial_sidebar_state="expanded",
)

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap');
  html, body, [data-testid="stAppViewContainer"] {
      background: #f7f9f4 !important;
      font-family: 'DM Sans', sans-serif;
  }
  [data-testid="stSidebar"] { background: #eef4ea !important; }
  h1,h2,h3 { font-family: 'DM Serif Display', serif; color: #1a3320; }

  [data-testid="stSidebarNav"] a {
      font-family: 'DM Sans', sans-serif !important;
      font-size: 0.95rem !important;
      color: #2c4a30 !important;
  }
</style>
""", unsafe_allow_html=True)

# ── Sidebar branding ────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown("""
    <div style="text-align:center;padding:1rem 0.5rem 1.5rem">
      <div style="font-size:2.5rem">🌿</div>
      <div style="font-family:'DM Serif Display',serif;font-size:1.4rem;
                  color:#1a3320;font-weight:700">NutriGuard</div>
      <div style="font-size:0.75rem;color:#6a8a6e;margin-top:0.2rem">
        Child Malnutrition Monitoring
      </div>
      <hr style="border-color:#c8dfc4;margin:1rem 0">
      <div style="font-size:0.75rem;color:#9ab09e">
        🌍 Aligned with SDG 3 · Target 3.2<br>
        📊 WHO Z-Score Classification<br>
        🇮🇳 India Focus
      </div>
    </div>
    """, unsafe_allow_html=True)

# ── Landing redirect ─────────────────────────────────────────────────────────
st.markdown("""
<div style="background:linear-gradient(135deg,#d8edd0,#c3e6b5);
            border-radius:18px;padding:2.5rem 3rem;margin-bottom:2rem;
            border-left:6px solid #3a7d44">
  <div style="font-family:'DM Serif Display',serif;font-size:2.6rem;
              color:#1a3320;margin:0 0 0.5rem">
    🌿 Welcome to NutriGuard
  </div>
  <p style="color:#3a5c3f;font-size:1rem;margin:0">
    Child Malnutrition Prediction &amp; Monitoring System &nbsp;·&nbsp;
    WHO-validated · Interpretable · SDG 3 Aligned
  </p>
</div>
""", unsafe_allow_html=True)

st.info("👈 **Use the sidebar to navigate** between pages: Home · Predict Risk · Dashboard · Research & SDG · About")

st.markdown("""
### Quick Start Guide

| Step | Action |
|------|--------|
| 1️⃣ | Generate dataset: `python generate_dataset.py` |
| 2️⃣ | Go to **🔍 Predict Risk** — enter a child's measurements to get instant WHO risk assessment |
| 3️⃣ | Go to **📊 Dashboard** — explore population-level analytics across states, age groups, genders |
| 4️⃣ | Go to **📚 Research & SDG** — read the full research component including literature review |
| 5️⃣ | Go to **ℹ️ About** — understand the tech stack, architecture, and limitations |
""")