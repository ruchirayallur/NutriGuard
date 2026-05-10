"""
pages/1_Home.py  –  NutriGuard Home & National KPIs
"""

import streamlit as st
import pandas as pd
import os

st.set_page_config(
    page_title="NutriGuard | Home",
    page_icon="🌿",
    layout="wide",
)

# ── Light palette CSS ────────────────────────────────────────────────────────
st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap');

  html, body, [data-testid="stAppViewContainer"] {
      background: #f7f9f4 !important;
      font-family: 'DM Sans', sans-serif;
  }
  [data-testid="stSidebar"] {
      background: #eef4ea !important;
  }
  h1, h2, h3 { font-family: 'DM Serif Display', serif; color: #1a3320; }

  .hero-banner {
      background: linear-gradient(135deg, #d8edd0 0%, #c3e6b5 60%, #a8d99b 100%);
      border-radius: 18px;
      padding: 2.5rem 3rem;
      margin-bottom: 2rem;
      border-left: 6px solid #3a7d44;
  }
  .hero-title {
      font-family: 'DM Serif Display', serif;
      font-size: 2.8rem;
      color: #1a3320;
      margin: 0 0 0.4rem 0;
      line-height: 1.15;
  }
  .hero-sub {
      font-size: 1.05rem;
      color: #3a5c3f;
      margin: 0;
  }

  .kpi-card {
      background: #ffffff;
      border-radius: 14px;
      padding: 1.4rem 1.6rem;
      box-shadow: 0 2px 12px rgba(0,0,0,0.06);
      border-top: 4px solid;
      text-align: center;
  }
  .kpi-value { font-size: 2.2rem; font-weight: 700; margin: 0.2rem 0; }
  .kpi-label { font-size: 0.82rem; color: #5a7a5e; text-transform: uppercase;
               letter-spacing: 0.08em; }

  .info-box {
      background: #ffffff;
      border-radius: 14px;
      padding: 1.8rem;
      box-shadow: 0 2px 10px rgba(0,0,0,0.05);
      margin-bottom: 1.2rem;
      border-left: 5px solid #3a7d44;
  }
  .sdg-badge {
      display:inline-block; background:#00689d; color:#fff;
      border-radius:8px; padding:0.3rem 0.9rem;
      font-size:0.85rem; font-weight:600; margin:0.2rem;
  }
</style>
""", unsafe_allow_html=True)

# ── Hero Banner ──────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero-banner">
  <div class="hero-title">🌿 NutriGuard</div>
  <p class="hero-sub">
    Child Malnutrition Prediction &amp; Monitoring System &nbsp;·&nbsp;
    Powered by WHO Z-Score Analytics &nbsp;·&nbsp; Aligned with <strong>SDG 3 – Target 3.2</strong>
  </p>
</div>
""", unsafe_allow_html=True)

# ── Load dataset ─────────────────────────────────────────────────────────────
DATA_PATH = "data/nutriguard_dataset.csv"

@st.cache_data
def load_data():
    if os.path.exists(DATA_PATH):
        return pd.read_csv(DATA_PATH)
    return None

df = load_data()

# ── National KPIs ─────────────────────────────────────────────────────────────
st.markdown("### 📊 National KPIs — NFHS-5 India (2019-21) + Dataset Snapshot")

col1, col2, col3, col4, col5 = st.columns(5)

nfhs_kpis = [
    ("35.5%", "Stunted\n(HAZ < −2)", "#e07b39"),
    ("19.3%", "Wasted\n(WHZ < −2)", "#c0392b"),
    ("32.1%", "Underweight\n(WAZ < −2)", "#e74c3c"),
    ("45%",   "Child Deaths\nlinked to Malnutrition", "#8e44ad"),
    ("SDG 3.2", "Target:\nEnd Preventable\nChild Deaths", "#00689d"),
]

for col, (val, label, color) in zip([col1,col2,col3,col4,col5], nfhs_kpis):
    with col:
        st.markdown(f"""
        <div class="kpi-card" style="border-color:{color}">
          <div class="kpi-value" style="color:{color}">{val}</div>
          <div class="kpi-label">{label}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Dataset KPIs ──────────────────────────────────────────────────────────────
if df is not None:
    st.markdown("#### 🗄️ Live Dataset Statistics")
    c1, c2, c3, c4 = st.columns(4)
    total   = len(df)
    normal  = (df["Nutrition_Status"] == "Normal").sum()
    mod     = (df["Nutrition_Status"] == "Moderate").sum()
    sev     = (df["Nutrition_Status"] == "Severe").sum()

    metrics = [
        (total, "Total Records", "#3a7d44"),
        (f"{normal} ({100*normal//total}%)", "Normal", "#2d9e5f"),
        (f"{mod} ({100*mod//total}%)",  "Moderate Risk", "#e07b39"),
        (f"{sev} ({100*sev//total}%)",  "Severe Risk", "#c0392b"),
    ]
    for col, (val, label, color) in zip([c1,c2,c3,c4], metrics):
        with col:
            st.markdown(f"""
            <div class="kpi-card" style="border-color:{color}">
              <div class="kpi-value" style="color:{color}">{val}</div>
              <div class="kpi-label">{label}</div>
            </div>""", unsafe_allow_html=True)
else:
    st.warning("⚠️ Dataset not found. Run `python generate_dataset.py` first.")

st.markdown("<br>", unsafe_allow_html=True)

# ── About the System ─────────────────────────────────────────────────────────
col_l, col_r = st.columns([3, 2])

with col_l:
    st.markdown("""
    <div class="info-box">
      <h3 style="margin-top:0">🎯 About NutriGuard</h3>
      <p>NutriGuard is a <strong>data-driven, interpretable</strong> child nutrition monitoring system 
      designed for Anganwadi workers, public health professionals, and researchers. It uses 
      <strong>WHO-validated Z-score rule-based classification</strong> — no black-box ML — 
      ensuring every decision is transparent and explainable.</p>
      <p><strong>Key features:</strong></p>
      <ul>
        <li>🔬 WHO Z-Score engine (WAZ · HAZ · WHZ)</li>
        <li>📋 Rule-based risk classification (Normal / Moderate / Severe)</li>
        <li>💡 Personalised recommendations linked to Government of India schemes</li>
        <li>📊 Population analytics dashboard with 8 visualisations</li>
        <li>📚 Research & SDG alignment documentation</li>
      </ul>
    </div>
    """, unsafe_allow_html=True)

with col_r:
    st.markdown("""
    <div class="info-box" style="border-color:#00689d">
      <h3 style="margin-top:0">🌍 SDG Alignment</h3>
      <p>This project directly supports:</p>
      <span class="sdg-badge">SDG 3 – Good Health</span>
      <span class="sdg-badge">SDG 2 – Zero Hunger</span>
      <span class="sdg-badge">SDG 1 – No Poverty</span>
      <span class="sdg-badge">SDG 4 – Quality Education</span>
      <span class="sdg-badge">SDG 6 – Clean Water</span>
      <br><br>
      <p><strong>Target 3.2:</strong> End preventable deaths of newborns and children under 5.</p>
      <hr style="border-color:#d0e8f0">
      <p style="font-size:0.85rem;color:#5a7a90">
        Source: NFHS-5 (2019-21) · WHO Growth Standards 2006 · UNICEF 2020
      </p>
    </div>
    """, unsafe_allow_html=True)

# ── Navigation Guide ──────────────────────────────────────────────────────────
st.markdown("---")
st.markdown("### 🗺️ Navigate the Application")

n1, n2, n3, n4 = st.columns(4)
nav_items = [
    ("🔍", "Predict Risk", "Enter a child's measurements to get instant WHO-based risk classification and personalised recommendations.", "#3a7d44"),
    ("📊", "Dashboard",    "Explore population-level analytics: state maps, age trends, gender comparisons, Z-score distributions.", "#e07b39"),
    ("📚", "Research & SDG","Read about causes of malnutrition, government initiatives, prediction methods, and SDG 3 alignment.", "#00689d"),
    ("ℹ️",  "About",        "Technical stack, methodology, dataset details, and project acknowledgements.", "#6d4c8e"),
]
for col, (icon, title, desc, color) in zip([n1,n2,n3,n4], nav_items):
    with col:
        st.markdown(f"""
        <div class="kpi-card" style="border-top:4px solid {color}; text-align:left; padding:1.2rem">
          <div style="font-size:1.8rem">{icon}</div>
          <div style="font-weight:600; color:{color}; margin:0.4rem 0">{title}</div>
          <div style="font-size:0.82rem; color:#5a7060; line-height:1.5">{desc}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<br><br><center style='color:#9ab09e;font-size:0.8rem'>NutriGuard v1.0 · Built with Python & Streamlit · WHO Standards 2006</center>", unsafe_allow_html=True)