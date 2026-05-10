"""
pages/4_Research_SDG.py  –  Research Component & SDG Alignment
"""
import streamlit as st

st.set_page_config(page_title="NutriGuard | Research & SDG", page_icon="📚", layout="wide")

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap');
  html,body,[data-testid="stAppViewContainer"]{background:#f7f9f4!important;font-family:'DM Sans',sans-serif;}
  [data-testid="stSidebar"]{background:#eef4ea!important;}
  h1,h2,h3,h4{font-family:'DM Serif Display',serif;color:#1a3320;}

  .section-card{background:#fff;border-radius:14px;padding:1.8rem;
                box-shadow:0 2px 10px rgba(0,0,0,0.05);margin-bottom:1.2rem;
                border-left:5px solid #3a7d44;}
  .ref-card{background:#f0f7ec;border-radius:10px;padding:0.9rem 1.1rem;
            margin-bottom:0.6rem;font-size:0.85rem;color:#2c4a30;
            border-left:3px solid #3a7d44;}
  .sdg-card{background:#eaf4fb;border-radius:12px;padding:1.2rem;
            margin-bottom:0.8rem;border-left:5px solid #00689d;}
  .method-row{background:#fff;border-radius:10px;padding:1rem 1.2rem;
              margin-bottom:0.6rem;box-shadow:0 1px 6px rgba(0,0,0,0.05);}
  .tag{display:inline-block;border-radius:16px;padding:0.2rem 0.7rem;
       font-size:0.75rem;font-weight:600;margin:0.15rem;}
</style>
""", unsafe_allow_html=True)

st.markdown("# 📚 Research Component & SDG Alignment")
st.markdown("A comprehensive review of child malnutrition causes, impact, government initiatives, and methodological comparison.")

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "🧬 Causes", "📉 Impact", "🏛️ Gov. Initiatives", "⚖️ Methods", "🌍 SDG 3"
])

# ═══════════════════════════════════════════════════════════════════════════
# TAB 1 – CAUSES
# ═══════════════════════════════════════════════════════════════════════════
with tab1:
    st.markdown("## 🧬 Causes of Child Malnutrition")
    st.markdown("""
    <div class="section-card">
      <h3>UNICEF Conceptual Framework (Updated 2020)</h3>
      <p>UNICEF's updated framework identifies malnutrition as a multi-level problem with <strong>immediate</strong>,
      <strong>underlying</strong>, and <strong>systemic</strong> causes (UNICEF, 2020).</p>
    </div>
    """, unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown("""
        <div class="section-card" style="border-color:#e07b39">
          <h4>⚡ Immediate Causes</h4>
          <ul>
            <li><strong>Inadequate dietary intake</strong> – insufficient calories, protein, micronutrients (Moursi et al., 2008)</li>
            <li><strong>Disease burden</strong> – diarrhoea, ARI, fever increase nutrient loss and reduce absorption (Ntenda & Chuang, 2018)</li>
            <li><strong>Poor breastfeeding practices</strong> – non-exclusive breastfeeding raises stunting risk 1.6× (Meshram et al., 2012)</li>
          </ul>
        </div>

        <div class="section-card" style="border-color:#c0392b">
          <h4>🏠 Underlying Causes (Household Level)</h4>
          <ul>
            <li><strong>Household food insecurity</strong> – linked to income level and poverty (Pelletier et al., 1995)</li>
            <li><strong>Poor WASH</strong> – open defecation alone explains ~0.6 SD of stunting (Spears et al., 2013)</li>
            <li><strong>Low mother's education</strong> – each additional year of schooling reduces stunting 4–5% (Semba et al., 2008)</li>
            <li><strong>Low birth weight</strong> – LBW children are 2.4× more likely to be stunted at age 5 (Christian et al., 2013)</li>
          </ul>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
        <div class="section-card" style="border-color:#8e44ad">
          <h4>🌐 Systemic / Structural Causes</h4>
          <ul>
            <li><strong>Poverty and inequality</strong> – India's stunting rates exceed several African nations despite higher income (Deaton & Dreze, 2009)</li>
            <li><strong>Food systems failure</strong> – lack of dietary diversity at community level</li>
            <li><strong>Climate change</strong> – increasing food insecurity through crop failure</li>
            <li><strong>Conflict and displacement</strong> – reducing access to food and health services</li>
            <li><strong>Gender discrimination</strong> – girls receive less food in some households (Corsi et al., 2016)</li>
          </ul>
        </div>

        <div class="section-card" style="border-color:#00689d">
          <h4>🇮🇳 India-Specific Factors</h4>
          <ul>
            <li>Spatial clustering in UP, Bihar, MP, Jharkhand, Rajasthan (Singh et al., 2011)</li>
            <li>Double burden: stunted children + overweight adults in same household (Doak et al., 2005)</li>
            <li>Sanitation gap: widespread open defecation, worsened by environmental enteropathy</li>
            <li>NFHS-5 reports: Stunting 35.5%, Wasting 19.3%, Underweight 32.1% (MoHFW, 2021)</li>
          </ul>
        </div>
        """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# TAB 2 – IMPACT
# ═══════════════════════════════════════════════════════════════════════════
with tab2:
    st.markdown("## 📉 Impact of Child Malnutrition")

    st.markdown("""
    <div class="section-card">
      <h3>Mortality Impact</h3>
      <p>Malnutrition underlies approximately <strong>45% of all deaths in children under 5</strong> globally
      (Black et al., 2013). Even mild-to-moderate malnutrition — not just severe cases — accounts for the
      majority of attributable deaths, simply because far more children fall into this category (Pelletier et al., 1995).</p>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    impact_items = [
        ("🧠 Cognitive Development",
         "Stunting at age 2 is associated with 10–17% lower adult earnings and measurably reduced cognitive ability (Victora et al., 2008). Iron deficiency anaemia further impairs cognitive scores by 0.30 SD (Sachdev et al., 2005).",
         "#3a7d44"),
        ("📚 Education & Productivity",
         "The Mid-Day Meal Scheme in India improved HAZ by 0.18 SD and increased school attendance, particularly for girls (Singh et al., 2014). Wasting often precedes stunting — a child who goes untreated has high risk of chronic stunting (Schoenbuchner et al., 2019).",
         "#00689d"),
        ("💰 Economic Cost",
         "The World Bank estimates that malnutrition costs developing countries 3–16% of GDP through lost productivity and healthcare costs. The first 1,000 days of life are the critical window — interventions after this period have limited reversal potential.",
         "#e07b39"),
    ]
    for col, (title, body, c) in zip([c1,c2,c3], impact_items):
        with col:
            st.markdown(f"""<div class="section-card" style="border-color:{c}">
              <h4>{title}</h4><p style="font-size:0.88rem">{body}</p></div>""",
                        unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card" style="border-color:#c0392b">
      <h3>Key Statistics at a Glance</h3>
      <table style="width:100%;border-collapse:collapse;font-size:0.88rem">
        <tr style="background:#fdecea"><td style="padding:0.5rem"><strong>Indicator</strong></td>
          <td><strong>India (NFHS-5)</strong></td><td><strong>Global</strong></td></tr>
        <tr><td>Stunting (HAZ &lt; −2)</td><td>35.5%</td><td>~22%</td></tr>
        <tr style="background:#fef5ec"><td>Wasting (WHZ &lt; −2)</td><td>19.3%</td><td>~7%</td></tr>
        <tr><td>Underweight (WAZ &lt; −2)</td><td>32.1%</td><td>~14%</td></tr>
        <tr style="background:#fef5ec"><td>Child deaths linked to malnutrition</td><td>~45%</td><td>~45%</td></tr>
        <tr><td>Vitamin A supplementation mortality reduction</td><td colspan="2">24% (Imdad et al., 2017)</td></tr>
      </table>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# TAB 3 – GOVERNMENT INITIATIVES
# ═══════════════════════════════════════════════════════════════════════════
with tab3:
    st.markdown("## 🏛️ Government Initiatives (India Focus)")

    schemes = [
        ("POSHAN Abhiyaan (National Nutrition Mission)",
         "#3a7d44",
         "Launched 2018. Targets reduction of stunting by 2% p.a. and undernutrition by 2% p.a. Uses the Poshan Tracker mobile app for real-time monitoring. Despite improved institutional convergence, community-level reach remains inconsistent (Menon et al., 2019).",
         "Improved coordination across 13 ministries; digital tracking via Poshan Tracker app"),
        ("ICDS (Integrated Child Development Services)",
         "#00689d",
         "Established 1975. World's largest early childhood development programme. Operates through Anganwadi centres providing supplementary nutrition, immunization, health referral, pre-school education. The SNP (Supplementary Nutrition Programme) provides take-home rations.",
         "Covers 8 crore+ beneficiaries; backbone of India's child nutrition infrastructure"),
        ("Mid-Day Meal Scheme (PM Poshan)",
         "#e07b39",
         "Hot cooked meals in government schools for 12 crore+ children. Regression discontinuity analysis shows HAZ improvement of 0.18 SD and significantly better school attendance, especially for girls (Singh et al., 2014).",
         "Largest school feeding programme globally; strong evidence of impact"),
        ("National Food Security Act / PDS",
         "#8e44ad",
         "Entitles BPL households to 5 kg of subsidised grain/month. Covers ~80 crore beneficiaries. Critical for food security in Low income households. NutriGuard links eligible families to this scheme in its recommendations.",
         "Legal right to food; covers 67% of India's population"),
        ("Swachh Bharat Mission (Gramin)",
         "#c0392b",
         "Aims for Open Defecation Free (ODF) India. Evidence shows that district-level sanitation improvement equivalent to moving from 0% to 100% coverage would reduce stunting by ~0.6 SD (Spears et al., 2013). Over 11 crore toilets built.",
         "Directly addresses the sanitation–stunting link identified in research"),
        ("Jal Jeevan Mission",
         "#27ae60",
         "Target: piped water to every rural household by 2024. Unsafe water is a major driver of diarrhoea, which worsens malnutrition. NutriGuard flags families using river/pond water and directs them to this scheme.",
         "Addresses the WASH–malnutrition pathway directly"),
        ("Universal Immunization Programme (UIP)",
         "#2471a3",
         "Free vaccines for all children including BCG, OPV, Pentavalent, Measles-Rubella, Hepatitis B, and Vitamin A supplementation. Fully immunised children have 30% lower diarrhoea incidence and better HAZ (Victora et al., 1990).",
         "Protects against infections that worsen malnutrition"),
    ]

    for title, color, desc, outcome in schemes:
        st.markdown(f"""
        <div class="section-card" style="border-color:{color}">
          <h4 style="color:{color}">{title}</h4>
          <p style="font-size:0.88rem;margin-bottom:0.5rem">{desc}</p>
          <div class="tag" style="background:#eafaf1;color:#2d9e5f;border:1px solid #2d9e5f">
            ✓ {outcome}</div>
        </div>
        """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# TAB 4 – METHODS COMPARISON
# ═══════════════════════════════════════════════════════════════════════════
with tab4:
    st.markdown("## ⚖️ Comparison of Prediction Methods")
    st.markdown("""
    <div class="section-card">
      <p>A key design decision in NutriGuard was to use <strong>WHO rule-based Z-score classification</strong>
      rather than complex ML. This table summarises the trade-offs across major approaches reviewed in literature.</p>
    </div>
    """, unsafe_allow_html=True)

    methods = [
        ("WHO Z-Score Rules\n(NutriGuard approach)",
         "Deterministic thresholds: WAZ/HAZ/WHZ < −2 SD = Moderate, < −3 SD = Severe",
         "✅ Fully transparent · ✅ Globally validated · ✅ No training data needed · ✅ Field-usable",
         "❌ Cannot capture complex feature interactions",
         "~100% (by definition)", "NutriGuard — This Project", "#2d9e5f"),
        ("Logistic Regression",
         "Probability of malnutrition from age, gender, diet, WASH variables",
         "✅ Interpretable coefficients (odds ratios) · ✅ Low computational cost",
         "❌ Assumes linear relationship · ❌ Requires labelled data",
         "75–82% (Ntenda & Chuang, 2018)", "Optional in NutriGuard", "#3a7d44"),
        ("Decision Tree (CART)",
         "Rule-based splits on features; Gini impurity criterion",
         "✅ Easily visualised · ✅ Interpretable for field workers",
         "❌ Prone to overfitting · ❌ Sensitive to data quality",
         "~84% (Gebre et al., 2019)", "Optional lightweight model", "#e07b39"),
        ("Random Forest",
         "Ensemble of decision trees; majority vote classification",
         "✅ High accuracy · ✅ Handles missing data",
         "❌ Black-box · ❌ Requires large labelled data · ❌ Not field-interpretable",
         "AUC 0.87 (Ahmed et al., 2021)", "Research/Reference only", "#c0392b"),
        ("Neural Networks / Deep Learning",
         "Multi-layer feature extraction; image-based or tabular",
         "✅ State-of-art accuracy potential",
         "❌ Data hungry · ❌ Completely opaque · ❌ Requires infrastructure · ❌ Fails in low-resource settings",
         "82–91% (Hossain et al., 2021)", "Not recommended for field", "#8e44ad"),
    ]

    for meth, desc, pros, cons, acc, rec, clr in methods:
        st.markdown(f"""
        <div class="method-row" style="border-left:4px solid {clr}">
          <div style="display:flex;justify-content:space-between;flex-wrap:wrap">
            <span style="font-weight:700;font-size:0.95rem;color:{clr}">{meth}</span>
            <span class="tag" style="background:#eafaf1;color:#2d9e5f;border:1px solid #2d9e5f">{rec}</span>
          </div>
          <div style="font-size:0.83rem;color:#4a6a4e;margin:0.3rem 0">{desc}</div>
          <div style="font-size:0.8rem"><span style="color:#2d9e5f">{pros}</span></div>
          <div style="font-size:0.8rem"><span style="color:#c0392b">{cons}</span></div>
          <div style="font-size:0.8rem;margin-top:0.2rem"><strong>Reported Accuracy:</strong> {acc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card" style="border-color:#00689d">
      <h4>💡 Why Rule-Based Classification is Best for This Use Case</h4>
      <p>Goldstein et al. (2017) found that most predictive models in healthcare lack external validation and
      that <em>simpler rule-based systems often match complex ML for routine screening</em>.
      Celi et al. (2022) highlighted that AI in LMIC settings faces data scarcity, algorithmic bias, and
      poor interpretability — precisely the conditions under which NutriGuard must operate.</p>
      <p>NutriGuard's WHO Z-score approach aligns with Gebre et al. (2019), who demonstrated that
      an interpretable decision tree could be used with minimal training by community health workers —
      the same target users as NutriGuard.</p>
    </div>
    """, unsafe_allow_html=True)

# ═══════════════════════════════════════════════════════════════════════════
# TAB 5 – SDG 3
# ═══════════════════════════════════════════════════════════════════════════
with tab5:
    st.markdown("## 🌍 SDG 3 Alignment — Target 3.2")
    st.markdown("""
    <div class="section-card" style="border-color:#00689d">
      <h3>Target 3.2: End Preventable Deaths of Newborns and Children Under 5</h3>
      <p>By 2030, all countries should end preventable deaths of newborns and children under 5.
      The target sets specific benchmarks: neonatal mortality ≤12/1000 live births and
      under-5 mortality ≤25/1000 live births. Malnutrition is the underlying cause of ~45% of
      all under-5 deaths (Black et al., 2013), making early identification tools like NutriGuard
      directly relevant to achieving this target.</p>
    </div>
    """, unsafe_allow_html=True)

    sdg_links = [
        ("SDG 3 – Good Health and Well-Being", "#00689d",
         "NutriGuard's WHO Z-score engine provides immediate screening for at-risk children, supporting early intervention and reducing preventable mortality."),
        ("SDG 2 – Zero Hunger", "#f39c12",
         "The diet profiling module and dietary recommendations directly address food-based malnutrition and promote dietary diversity (Moursi et al., 2008)."),
        ("SDG 1 – No Poverty", "#e74c3c",
         "Income level is captured as a risk factor. Recommendations connect low-income families to subsidised food programmes (NFSA/PDS)."),
        ("SDG 4 – Quality Education", "#9b59b6",
         "By reducing stunting, NutriGuard supports cognitive development and school readiness. The Mid-Day Meal Scheme link addresses both nutrition and education access."),
        ("SDG 6 – Clean Water and Sanitation", "#3498db",
         "Water source and sanitation type are captured. Families with unsafe water/ODF conditions are linked to Jal Jeevan Mission and Swachh Bharat Mission."),
        ("SDG 10 – Reduced Inequalities", "#1abc9c",
         "State-level analytics reveal geographic disparities in child nutrition, supporting targeted resource allocation to high-burden states."),
        ("SDG 17 – Partnerships for the Goals", "#2c3e50",
         "NutriGuard is designed for use by Anganwadi workers, NGOs, and government health teams — enabling multi-stakeholder data sharing and collaboration."),
    ]

    for title, color, desc in sdg_links:
        st.markdown(f"""
        <div class="sdg-card" style="border-color:{color};background:#f8fcff">
          <div style="font-weight:700;color:{color};margin-bottom:0.3rem">{title}</div>
          <div style="font-size:0.87rem;color:#2c3e32">{desc}</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown("""
    <div class="section-card">
      <h3>📊 Select References</h3>
    """, unsafe_allow_html=True)

    refs = [
        "Black et al. (2013). Maternal and child undernutrition and overweight in LMIC. The Lancet, 382, 427–451.",
        "WHO Multicentre Growth Reference Study Group (2006). WHO Child Growth Standards. WHO Monograph.",
        "UNICEF (2020). State of the World's Children: Children, Food and Nutrition.",
        "Ministry of Health and Family Welfare (2021). NFHS-5 (2019–21) India Report. IIPS, Mumbai.",
        "Menon et al. (2019). POSHAN Abhiyaan: Progress, gaps, and the path forward. Food Policy, 87.",
        "Spears et al. (2013). Open defecation and childhood stunting in India. PLOS ONE.",
        "Semba et al. (2008). Maternal education and child stunting. The Lancet, 371, 322–328.",
        "Victora et al. (2008). Maternal and child undernutrition: Consequences for adult health. The Lancet, 371.",
        "Gebre et al. (2019). Decision tree analysis of malnutrition in rural Ethiopia. BioMed Research International.",
        "Goldstein et al. (2017). Predictive analytics in healthcare: A scoping review. Science Translational Medicine.",
        "Celi et al. (2022). AI in global child health: Opportunities and limitations. PLOS Digital Health.",
        "Rajagopal et al. (2022). Streamlit vs Flask for health dashboards. J. Health Informatics Dev. Countries.",
    ]
    for r in refs:
        st.markdown(f'<div class="ref-card">📄 {r}</div>', unsafe_allow_html=True)
    st.markdown("</div>", unsafe_allow_html=True)