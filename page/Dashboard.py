"""
pages/3_Dashboard.py  –  Population Analytics Dashboard
8 Matplotlib visualizations with interactive Streamlit filters.
"""

import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import os, sys
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

st.set_page_config(page_title="NutriGuard | Dashboard", page_icon="📊", layout="wide")

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=DM+Serif+Display&family=DM+Sans:wght@300;400;500;600&display=swap');
  html,body,[data-testid="stAppViewContainer"]{background:#f7f9f4!important;font-family:'DM Sans',sans-serif;}
  [data-testid="stSidebar"]{background:#eef4ea!important;}
  h1,h2,h3{font-family:'DM Serif Display',serif;color:#1a3320;}
  .chart-card{background:#fff;border-radius:14px;padding:1.2rem;
              box-shadow:0 2px 10px rgba(0,0,0,0.06);margin-bottom:1rem;}
  .kpi-mini{background:#fff;border-radius:12px;padding:1rem 1.2rem;
            text-align:center;box-shadow:0 2px 8px rgba(0,0,0,0.05);border-top:4px solid;}
</style>
""", unsafe_allow_html=True)

# ── Palette ───────────────────────────────────────────────────────────────────
PAL = {
    "Normal"  : "#2d9e5f",
    "Moderate": "#e07b39",
    "Severe"  : "#c0392b",
    "bg"      : "#f7f9f4",
    "grid"    : "#e8f0e4",
    "text"    : "#1a3320",
}
FONT = "DejaVu Sans"

def style_ax(ax, title):
    ax.set_facecolor("#fafcf8")
    ax.set_title(title, fontsize=11, fontweight="bold", color=PAL["text"], pad=10)
    ax.tick_params(colors="#4a6a4e", labelsize=8)
    ax.spines[["top","right"]].set_visible(False)
    ax.spines[["left","bottom"]].set_color("#d0e0cc")
    ax.yaxis.grid(True, color=PAL["grid"], linewidth=0.8, linestyle="--")
    ax.set_axisbelow(True)

def make_fig(ncols=1, nrows=1, w=7, h=4.5):
    fig, ax = plt.subplots(nrows, ncols, figsize=(w, h))
    fig.patch.set_facecolor("#fafcf8")
    return fig, ax

# ── Load data ─────────────────────────────────────────────────────────────────
DATA_PATH = "data/nutriguard_dataset.csv"

@st.cache_data
def load():
    if os.path.exists(DATA_PATH):
        return pd.read_csv(DATA_PATH)
    return None

df_full = load()

st.markdown("# 📊 Population Analytics Dashboard")
st.markdown("Interactive visualisations of child nutrition data across India. Use the filters below to explore sub-groups.")

if df_full is None:
    st.error("Dataset not found. Please run `python generate_dataset.py` first.")
    st.stop()

# ── Filters ───────────────────────────────────────────────────────────────────
with st.expander("🔽 Filters", expanded=True):
    fc1, fc2, fc3 = st.columns(3)
    with fc1:
        sel_gender = st.multiselect("Gender", ["Male","Female"],
                                    default=["Male","Female"])
    with fc2:
        age_range = st.slider("Age Range (months)", 0, 59, (0, 59))
    with fc3:
        sel_states = st.multiselect(
            "States", sorted(df_full["State"].unique().tolist()),
            default=sorted(df_full["State"].unique().tolist()))

df = df_full[
    df_full["Gender"].isin(sel_gender) &
    df_full["Age_Months"].between(age_range[0], age_range[1]) &
    df_full["State"].isin(sel_states)
].copy()

if df.empty:
    st.warning("No data matches the selected filters.")
    st.stop()

# ── Mini KPIs ─────────────────────────────────────────────────────────────────
k1,k2,k3,k4,k5 = st.columns(5)
total  = len(df)
n_pct  = round(100*(df["Nutrition_Status"]=="Normal").sum()/total,1)
m_pct  = round(100*(df["Nutrition_Status"]=="Moderate").sum()/total,1)
s_pct  = round(100*(df["Nutrition_Status"]=="Severe").sum()/total,1)
stunt  = round(100*(df["Stunted"]=="Yes").sum()/total,1)

for col,(val,lbl,clr) in zip(
    [k1,k2,k3,k4,k5],
    [(total,"Records","#3a7d44"),(f"{n_pct}%","Normal","#2d9e5f"),
     (f"{m_pct}%","Moderate","#e07b39"),(f"{s_pct}%","Severe","#c0392b"),
     (f"{stunt}%","Stunted","#8e44ad")]):
    with col:
        st.markdown(f"""<div class="kpi-mini" style="border-color:{clr}">
          <div style="font-size:1.6rem;font-weight:700;color:{clr}">{val}</div>
          <div style="font-size:0.75rem;color:#6a8a6e;text-transform:uppercase;letter-spacing:.08em">{lbl}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
# CHART ROW 1
# ════════════════════════════════════════════════════════════════════════════
row1_c1, row1_c2 = st.columns(2)

# ── Chart 1: State-wise malnutrition distribution (stacked bar) ──────────────
with row1_c1:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    state_status = (df.groupby(["State","Nutrition_Status"])
                    .size().unstack(fill_value=0))
    for s in ["Normal","Moderate","Severe"]:
        if s not in state_status.columns:
            state_status[s] = 0
    state_status = state_status[["Normal","Moderate","Severe"]]
    state_status["Total"] = state_status.sum(axis=1)
    state_status = state_status.sort_values("Total", ascending=False).head(12)

    fig, ax = make_fig(w=7, h=5)
    bottom = np.zeros(len(state_status))
    for s, c in [("Normal","#2d9e5f"),("Moderate","#e07b39"),("Severe","#c0392b")]:
        ax.bar(range(len(state_status)), state_status[s],
               bottom=bottom, color=c, label=s, width=0.6, alpha=0.88)
        bottom += state_status[s].values

    ax.set_xticks(range(len(state_status)))
    ax.set_xticklabels(state_status.index, rotation=45, ha="right", fontsize=7.5)
    ax.set_ylabel("No. of Children", fontsize=9)
    style_ax(ax, "📍 Chart 1: State-wise Malnutrition Distribution")
    ax.legend(fontsize=8, framealpha=0.5, loc="upper right")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.markdown("</div>", unsafe_allow_html=True)

# ── Chart 2: Nutrition status pie chart ──────────────────────────────────────
with row1_c2:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    status_counts = df["Nutrition_Status"].value_counts()

    fig, ax = make_fig(w=5.5, h=4.5)
    wedge_props = dict(width=0.55, edgecolor="white", linewidth=2)
    colors = [PAL.get(s,"#aaa") for s in status_counts.index]
    wedges, texts, autotexts = ax.pie(
        status_counts, labels=status_counts.index,
        autopct="%1.1f%%", colors=colors,
        wedgeprops=wedge_props, pctdistance=0.75,
        startangle=140)
    for t in texts:    t.set_fontsize(10); t.set_color(PAL["text"])
    for a in autotexts: a.set_fontsize(9);  a.set_color("white"); a.set_fontweight("bold")
    ax.set_title("🥧 Chart 2: Overall Nutrition Status Distribution",
                 fontsize=11, fontweight="bold", color=PAL["text"], pad=12)
    fig.patch.set_facecolor("#fafcf8")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.markdown("</div>", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
# CHART ROW 2
# ════════════════════════════════════════════════════════════════════════════
row2_c1, row2_c2 = st.columns(2)

# ── Chart 3: Age group vs nutrition status ────────────────────────────────────
with row2_c1:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    bins   = [0,6,12,24,36,48,60]
    labels = ["0–6m","6–12m","12–24m","24–36m","36–48m","48–60m"]
    df["Age_Group"] = pd.cut(df["Age_Months"], bins=bins,
                              labels=labels, right=False)
    age_st = (df.groupby(["Age_Group","Nutrition_Status"])
               .size().unstack(fill_value=0))
    for s in ["Normal","Moderate","Severe"]:
        if s not in age_st.columns: age_st[s] = 0
    age_st_pct = age_st.div(age_st.sum(axis=1), axis=0) * 100

    fig, ax = make_fig(w=7, h=4.5)
    x = np.arange(len(age_st_pct))
    w = 0.28
    for i,(s,c) in enumerate([("Normal","#2d9e5f"),
                                ("Moderate","#e07b39"),
                                ("Severe","#c0392b")]):
        ax.bar(x + i*w, age_st_pct[s], width=w, color=c,
               label=s, alpha=0.88)

    ax.set_xticks(x + w)
    ax.set_xticklabels(age_st_pct.index, fontsize=8.5)
    ax.set_ylabel("Percentage (%)", fontsize=9)
    ax.set_ylim(0, 100)
    style_ax(ax, "📅 Chart 3: Age Group vs Nutrition Status (%)")
    ax.legend(fontsize=8, framealpha=0.5)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.markdown("</div>", unsafe_allow_html=True)

# ── Chart 4: Gender comparison ────────────────────────────────────────────────
with row2_c2:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    gen_st = (df.groupby(["Gender","Nutrition_Status"])
               .size().unstack(fill_value=0))
    for s in ["Normal","Moderate","Severe"]:
        if s not in gen_st.columns: gen_st[s] = 0
    gen_pct = gen_st.div(gen_st.sum(axis=1), axis=0) * 100

    fig, ax = make_fig(w=5.5, h=4.5)
    x  = np.arange(len(gen_pct))
    w2 = 0.25
    for i,(s,c) in enumerate([("Normal","#2d9e5f"),
                                ("Moderate","#e07b39"),
                                ("Severe","#c0392b")]):
        ax.bar(x + i*w2, gen_pct[s], width=w2, color=c, label=s, alpha=0.88)
    ax.set_xticks(x + w2)
    ax.set_xticklabels(gen_pct.index, fontsize=10)
    ax.set_ylabel("Percentage (%)", fontsize=9)
    ax.set_ylim(0, 100)
    style_ax(ax, "♀♂ Chart 4: Gender-based Nutrition Comparison (%)")
    ax.legend(fontsize=8, framealpha=0.5)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.markdown("</div>", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
# CHART ROW 3
# ════════════════════════════════════════════════════════════════════════════
row3_c1, row3_c2 = st.columns(2)

# ── Chart 5: Z-score distribution histogram ───────────────────────────────────
with row3_c1:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    fig, axes = plt.subplots(1,3, figsize=(8.5,4))
    fig.patch.set_facecolor("#fafcf8")
    fig.suptitle("📉 Chart 5: Z-Score Distributions (WAZ · HAZ · WHZ)",
                 fontsize=10, fontweight="bold", color=PAL["text"])

    for ax_i,(col,c,lbl) in enumerate(zip(
        ["WAZ","HAZ","WHZ"],
        ["#3a7d44","#00689d","#8e44ad"],
        ["Weight-for-Age","Height-for-Age","Weight-for-Height"])):
        ax_i_ax = axes[ax_i]
        data = df[col].dropna()
        ax_i_ax.hist(data, bins=25, color=c, alpha=0.75, edgecolor="white")
        ax_i_ax.axvline(-2, color="#e07b39", linewidth=1.5, linestyle="--", label="−2 SD")
        ax_i_ax.axvline(-3, color="#c0392b", linewidth=1.5, linestyle="--", label="−3 SD")
        ax_i_ax.set_title(lbl, fontsize=8, color=PAL["text"])
        ax_i_ax.set_xlabel(col, fontsize=8)
        ax_i_ax.set_facecolor("#fafcf8")
        ax_i_ax.spines[["top","right"]].set_visible(False)
        ax_i_ax.spines[["left","bottom"]].set_color("#d0e0cc")
        ax_i_ax.tick_params(labelsize=7, colors="#4a6a4e")
        ax_i_ax.yaxis.grid(True, color=PAL["grid"], linewidth=0.7, linestyle="--")
        ax_i_ax.set_axisbelow(True)
        if ax_i_ax == axes[0]:
            ax_i_ax.legend(fontsize=7)

    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.markdown("</div>", unsafe_allow_html=True)

# ── Chart 6: Diet type vs malnutrition ────────────────────────────────────────
with row3_c2:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    diet_st = (df.groupby(["Diet_Type","Nutrition_Status"])
                .size().unstack(fill_value=0))
    for s in ["Normal","Moderate","Severe"]:
        if s not in diet_st.columns: diet_st[s] = 0
    diet_pct = diet_st.div(diet_st.sum(axis=1), axis=0) * 100

    fig, ax = make_fig(w=6.5, h=4.5)
    bottom = np.zeros(len(diet_pct))
    for s,c in [("Normal","#2d9e5f"),("Moderate","#e07b39"),("Severe","#c0392b")]:
        ax.barh(range(len(diet_pct)), diet_pct[s],
                left=bottom, color=c, label=s, alpha=0.88)
        bottom += diet_pct[s].values

    ax.set_yticks(range(len(diet_pct)))
    ax.set_yticklabels(diet_pct.index, fontsize=8.5)
    ax.set_xlabel("Percentage (%)", fontsize=9)
    ax.set_xlim(0, 100)
    style_ax(ax, "🥗 Chart 6: Diet Type vs Malnutrition (%)")
    ax.legend(fontsize=8, framealpha=0.5, loc="lower right")
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.markdown("</div>", unsafe_allow_html=True)

# ════════════════════════════════════════════════════════════════════════════
# CHART ROW 4
# ════════════════════════════════════════════════════════════════════════════
row4_c1, row4_c2 = st.columns(2)

# ── Chart 7: Income level vs nutrition status ─────────────────────────────────
with row4_c1:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    inc_st = (df.groupby(["Income_Level","Nutrition_Status"])
               .size().unstack(fill_value=0))
    for s in ["Normal","Moderate","Severe"]:
        if s not in inc_st.columns: inc_st[s] = 0
    inc_pct = inc_st.div(inc_st.sum(axis=1), axis=0) * 100
    inc_pct = inc_pct.reindex(["Low","Middle","High"])

    fig, ax = make_fig(w=5.5, h=4.2)
    x = np.arange(len(inc_pct))
    w = 0.25
    for i,(s,c) in enumerate([("Normal","#2d9e5f"),("Moderate","#e07b39"),("Severe","#c0392b")]):
        ax.bar(x+i*w, inc_pct[s], width=w, color=c, label=s, alpha=0.88)
    ax.set_xticks(x+w)
    ax.set_xticklabels(inc_pct.index, fontsize=9)
    ax.set_ylabel("Percentage (%)", fontsize=9)
    ax.set_ylim(0,100)
    style_ax(ax, "💰 Chart 7: Income Level vs Malnutrition (%)")
    ax.legend(fontsize=8, framealpha=0.5)
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.markdown("</div>", unsafe_allow_html=True)

# ── Chart 8: Sanitation & water vs stunting ───────────────────────────────────
with row4_c2:
    st.markdown('<div class="chart-card">', unsafe_allow_html=True)
    san_stunt = (df.groupby("Sanitation")
                 .apply(lambda x: 100*(x["Stunted"]=="Yes").sum()/len(x))
                 .reset_index(name="Stunting_%"))
    wat_stunt = (df.groupby("Water_Source")
                 .apply(lambda x: 100*(x["Stunted"]=="Yes").sum()/len(x))
                 .reset_index(name="Stunting_%"))

    fig, (ax1,ax2) = plt.subplots(1,2, figsize=(7,4))
    fig.patch.set_facecolor("#fafcf8")

    for ax_i, (data, col_name, clr) in zip(
        [ax1,ax2],
        [(san_stunt,"Sanitation","#3a7d44"),
         (wat_stunt,"Water_Source","#00689d")]):
        bars = ax_i.bar(range(len(data)), data["Stunting_%"],
                        color=clr, alpha=0.82, edgecolor="white")
        ax_i.set_xticks(range(len(data)))
        ax_i.set_xticklabels(data[col_name], rotation=30, ha="right", fontsize=7.5)
        ax_i.set_ylabel("Stunting %" if ax_i==ax1 else "", fontsize=8)
        ax_i.set_ylim(0,70)
        for bar in bars:
            h = bar.get_height()
            ax_i.annotate(f"{h:.0f}%", xy=(bar.get_x()+bar.get_width()/2, h),
                          xytext=(0,3), textcoords="offset points",
                          ha="center", fontsize=7, color="#1a3320")
        ax_i.set_facecolor("#fafcf8")
        ax_i.spines[["top","right"]].set_visible(False)
        ax_i.spines[["left","bottom"]].set_color("#d0e0cc")
        ax_i.tick_params(colors="#4a6a4e", labelsize=7.5)
        ax_i.yaxis.grid(True, color=PAL["grid"], linewidth=0.7, linestyle="--")
        ax_i.set_axisbelow(True)

    ax1.set_title("By Sanitation", fontsize=9, fontweight="bold", color=PAL["text"])
    ax2.set_title("By Water Source", fontsize=9, fontweight="bold", color=PAL["text"])
    fig.suptitle("🚰 Chart 8: WASH Factors vs Stunting Rate (%)",
                 fontsize=10, fontweight="bold", color=PAL["text"])
    plt.tight_layout()
    st.pyplot(fig)
    plt.close()
    st.markdown("</div>", unsafe_allow_html=True)

# ── Raw data preview ──────────────────────────────────────────────────────────
st.markdown("---")
with st.expander("🗂️ View Raw Dataset (first 50 rows)"):
    st.dataframe(df.head(50), use_container_width=True)
    st.download_button(
        "⬇️ Download Filtered Dataset (CSV)",
        df.to_csv(index=False).encode(),
        "nutriguard_filtered.csv", "text/csv"
    )

st.markdown("<br><center style='color:#9ab09e;font-size:0.8rem'>Charts generated with Matplotlib · Data: Synthetic based on NFHS-5 &amp; WHO 2006</center>", unsafe_allow_html=True)