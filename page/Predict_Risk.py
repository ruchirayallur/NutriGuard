"""
pages/2_Predict_Risk.py  –  Individual Child Risk Assessment
WHO Z-Score rule-based classification. No ML.
"""

import streamlit as st
import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from utils.who_standards import (
    compute_zscores, classify_status, get_indicators,
    get_recommendations, STATUS_COLORS, STATUS_BG
)

st.set_page_config(page_title="NutriGuard | Predict Risk", page_icon="🔍", layout="wide")

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap');
  html, body, [data-testid="stAppViewContainer"] {
      background: #f7f9f4 !important; font-family: 'DM Sans', sans-serif;
  }
  [data-testid="stSidebar"] { background: #eef4ea !important; }
  h1,h2,h3 { font-family:'DM Serif Display',serif; color:#1a3320; }

  .status-banner {
      border-radius:16px; padding:1.8rem 2.2rem; margin:1rem 0 1.5rem;
      text-align:center;
  }
  .status-title { font-size:2rem; font-weight:700; margin:0; }
  .status-sub   { font-size:0.95rem; margin:0.3rem 0 0; }

  .zscore-row {
      background:#fff; border-radius:12px; padding:1.2rem 1.6rem;
      margin-bottom:0.8rem; box-shadow:0 2px 8px rgba(0,0,0,0.05);
  }
  .zscore-label { font-weight:600; font-size:0.9rem; color:#2c4a30; margin-bottom:0.4rem; }

  .rec-card {
      background:#fff; border-radius:12px; padding:1.2rem 1.4rem;
      margin-bottom:0.8rem; box-shadow:0 2px 8px rgba(0,0,0,0.05);
      border-left:5px solid;
  }
  .rec-category { font-weight:600; font-size:0.88rem; color:#3a5c3f; }
  .rec-message  { font-size:0.92rem; color:#2c3e32; margin:0.3rem 0; }
  .rec-scheme   { font-size:0.8rem;  color:#7a9a7e; font-style:italic; }

  .indicator-chip {
      display:inline-block; border-radius:20px; padding:0.28rem 0.8rem;
      font-size:0.82rem; font-weight:600; margin:0.2rem;
  }
  .form-card {
      background:#fff; border-radius:16px; padding:1.8rem;
      box-shadow:0 2px 12px rgba(0,0,0,0.07); margin-bottom:1.5rem;
  }
</style>
""", unsafe_allow_html=True)

st.markdown("# 🔍 Individual Child Risk Assessment")
st.markdown("Enter the child's measurements and socio-environmental data to receive a WHO-validated nutritional status.")

# ── Input Form ───────────────────────────────────────────────────────────────
with st.form("predict_form"):
    st.markdown('<div class="form-card">', unsafe_allow_html=True)
    st.markdown("### 👶 Child Measurements")

    col1, col2, col3 = st.columns(3)
    with col1:
        age_months = st.slider("Age (months)", 0, 59, 24,
                               help="Enter age in completed months (0–59)")
        gender     = st.selectbox("Gender", ["Male", "Female"])
    with col2:
        weight_kg  = st.number_input("Weight (kg)", 1.5, 30.0, 10.5, 0.1,
                                      format="%.1f")
        height_cm  = st.number_input("Height (cm)", 40.0, 130.0, 82.0, 0.5,
                                      format="%.1f")
    with col3:
        state      = st.selectbox("State / Region", [
            "Uttar Pradesh","Bihar","Madhya Pradesh","Jharkhand","Rajasthan",
            "Odisha","Chhattisgarh","West Bengal","Maharashtra","Assam",
            "Gujarat","Karnataka","Tamil Nadu","Andhra Pradesh","Telangana",
            "Kerala","Punjab","Haryana","Delhi","Himachal Pradesh","Other"
        ])

    st.markdown("---")
    st.markdown("### 🌍 Socio-Environmental Factors")

    c1, c2, c3 = st.columns(3)
    with c1:
        diet_type    = st.selectbox("Primary Diet Type", [
            "Balanced","Vegetarian","Poor/Inadequate","Mostly Cereals"])
        income_level = st.selectbox("Household Income Level",
                                    ["Low","Middle","High"])
    with c2:
        water_source = st.selectbox("Drinking Water Source", [
            "Tap/Piped","Borewell","Protected Well","River/Pond"])
        sanitation   = st.selectbox("Sanitation", [
            "Private Toilet","Shared Toilet","Open Defecation"])
    with c3:
        immunization  = st.selectbox("Immunization Status",
                                     ["Complete","Partial","None"])
        mother_edu    = st.selectbox("Mother's Education", [
            "Graduate+","Secondary","Primary","Illiterate"])
        breastfed     = st.selectbox("Exclusively Breastfed (first 6 mo)",
                                     ["Yes","No"])

    birth_weight = st.number_input("Birth Weight (kg)", 0.5, 6.0, 2.8, 0.1,
                                    format="%.1f")

    st.markdown('</div>', unsafe_allow_html=True)
    submitted = st.form_submit_button("🔬 Assess Nutritional Status",
                                       use_container_width=True, type="primary")

# ── Results ───────────────────────────────────────────────────────────────────
if submitted:
    zscores    = compute_zscores(age_months, weight_kg, height_cm, gender)
    status     = classify_status(zscores["WAZ"], zscores["HAZ"], zscores["WHZ"])
    indicators = get_indicators(zscores["WAZ"], zscores["HAZ"],
                                zscores["WHZ"], zscores["BMI"])
    recs       = get_recommendations(status, indicators, diet_type,
                                     water_source, sanitation,
                                     immunization, income_level)

    color = STATUS_COLORS[status]
    bg    = STATUS_BG[status]

    emoji_map = {"Normal": "✅", "Moderate": "⚠️", "Severe": "🚨"}
    desc_map  = {
        "Normal"  : "Child's growth is within normal WHO ranges.",
        "Moderate": "One or more Z-scores below −2 SD. Intervention recommended.",
        "Severe"  : "One or more Z-scores below −3 SD. Immediate medical attention required.",
    }

    st.markdown(f"""
    <div class="status-banner" style="background:{bg}; border:2px solid {color}">
      <div class="status-title" style="color:{color}">
        {emoji_map[status]} {status.upper()} MALNUTRITION RISK
      </div>
      <div class="status-sub" style="color:{color}">{desc_map[status]}</div>
    </div>
    """, unsafe_allow_html=True)

    # ── Indicator chips ───────────────────────────────────────────────────────
    chip_cfg = {
        "Stunted"    : ("#c0392b", "#fdecea", "Stunted (HAZ<−2)"),
        "Wasted"     : ("#d35400", "#fef5ec", "Wasted (WHZ<−2)"),
        "Underweight": ("#8e44ad", "#f4ecfb", "Underweight (WAZ<−2)"),
        "Overweight" : ("#2471a3", "#eaf4fb", "Overweight"),
        "Severe_Acute_Malnutrition": ("#c0392b", "#fdecea", "SAM (WHZ<−3)"),
        "Global_Acute_Malnutrition": ("#e07b39", "#fef5ec", "GAM (WHZ<−2)"),
    }

    chips_html = ""
    for flag, present in indicators.items():
        if present and flag in chip_cfg:
            fc, bc, label = chip_cfg[flag]
            chips_html += (f'<span class="indicator-chip" '
                           f'style="background:{bc};color:{fc};border:1px solid {fc}">'
                           f'{label}</span>')

    if chips_html:
        st.markdown(f"<div style='margin:0.5rem 0 1rem'>{chips_html}</div>",
                    unsafe_allow_html=True)
    else:
        st.markdown('<span class="indicator-chip" '
                    'style="background:#eafaf1;color:#2d9e5f;border:1px solid #2d9e5f">'
                    '✓ No risk indicators detected</span>',
                    unsafe_allow_html=True)

    # ── Z-score bars ──────────────────────────────────────────────────────────
    st.markdown("### 📏 Z-Score Analysis")
    col_z1, col_z2 = st.columns(2)

    zscore_items = [
        ("WAZ – Weight-for-Age",   zscores["WAZ"],
         "Reflects overall nutritional status and underweight risk."),
        ("HAZ – Height-for-Age",   zscores["HAZ"],
         "Reflects chronic malnutrition / stunting."),
        ("WHZ – Weight-for-Height",zscores["WHZ"],
         "Reflects acute malnutrition / wasting."),
        ("BMI",                    zscores["BMI"],
         f"Body Mass Index: {zscores['BMI']} kg/m²"),
    ]

    def z_bar_color(z):
        if z < -3: return "#c0392b"
        if z < -2: return "#e07b39"
        if z >  2: return "#2471a3"
        return "#2d9e5f"

    for i, (label, val, desc) in enumerate(zscore_items):
        col = col_z1 if i % 2 == 0 else col_z2
        with col:
            color_bar = z_bar_color(val if label != "BMI" else 0)
            pct = min(100, max(0, (val + 4) / 8 * 100)) if label != "BMI" else 50
            st.markdown(f"""
            <div class="zscore-row">
              <div class="zscore-label">{label}</div>
              <div style="font-size:1.5rem;font-weight:700;color:{color_bar}">{val}</div>
              <div style="background:#eef4ea;border-radius:6px;height:8px;margin:0.4rem 0">
                <div style="background:{color_bar};width:{pct}%;height:8px;border-radius:6px;
                            transition:width 0.8s ease"></div>
              </div>
              <div style="display:flex;justify-content:space-between;font-size:0.7rem;color:#9ab09e">
                <span>−4 (Severe)</span><span>−2 (Moderate)</span>
                <span>0 (Median)</span><span>+2</span>
              </div>
              <div style="font-size:0.8rem;color:#6a8a6e;margin-top:0.3rem">{desc}</div>
            </div>
            """, unsafe_allow_html=True)

    # ── Measurements summary ───────────────────────────────────────────────────
    st.markdown("### 📋 Measurements Summary")
    import pandas as pd

    summary = pd.DataFrame({
        "Parameter": ["Age","Gender","Weight","Height","BMI",
                       "WHO Median Weight","WHO Median Height","State"],
        "Value"    : [f"{age_months} months", gender,
                      f"{weight_kg} kg", f"{height_cm} cm",
                      f"{zscores['BMI']} kg/m²",
                      f"{zscores['Median_Weight']} kg",
                      f"{zscores['Median_Height']} cm",
                      state],
    })
    st.dataframe(summary, use_container_width=True, hide_index=True)

    # ── Recommendations ────────────────────────────────────────────────────────
    st.markdown("### 💡 Personalised Recommendations")
    st.caption("Based on WHO classification + India government scheme mapping")

    priority_colors = {
        "🔴 URGENT": "#c0392b", "🟠 High": "#e07b39",
        "🟡 Medium": "#d4ac0d", "🟢 Good": "#2d9e5f",
    }

    for rec in recs:
        pc = priority_colors.get(rec["priority"], "#3a7d44")
        st.markdown(f"""
        <div class="rec-card" style="border-color:{pc}">
          <div style="display:flex;justify-content:space-between;align-items:center">
            <span class="rec-category">{rec['category']}</span>
            <span style="font-size:0.8rem;font-weight:600;color:{pc}">{rec['priority']}</span>
          </div>
          <div class="rec-message">{rec['message']}</div>
          <div class="rec-scheme">📋 Scheme: {rec['scheme']}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("---")
    st.caption("⚠️ NutriGuard is a screening tool. Always consult a qualified healthcare professional for diagnosis and treatment.")