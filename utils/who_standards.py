"""
utils/who_standards.py
Core WHO Z-score engine and rule-based classification for NutriGuard.
No ML – pure WHO threshold rules.
"""

from __future__ import annotations
import math


# ── WHO median reference (simplified LMS) ───────────────────────────────────

def who_median_weight(age_months: int, gender: str) -> float:
    """Approximate WHO median weight (kg)."""
    a = age_months
    m = 3.3
    m += min(a, 12) * 0.19
    if a > 12: m += min(a - 12, 12) * 0.15
    if a > 24: m += min(a - 24, 12) * 0.12
    if a > 36: m += min(a - 36, 12) * 0.10
    if a > 48: m += (a - 48) * 0.09
    return m * (1.02 if gender.lower() == "male" else 1.0)


def who_median_height(age_months: int, gender: str) -> float:
    """Approximate WHO median height (cm)."""
    a = age_months
    h = 49.9
    h += min(a, 24) * 1.20
    if a > 24: h += min(a - 24, 12) * 0.95
    if a > 36: h += min(a - 36, 12) * 0.85
    if a > 48: h += (a - 48) * 0.80
    return h * (1.01 if gender.lower() == "male" else 1.0)


WHO_SD_WEIGHT = 1.10
WHO_SD_HEIGHT = 5.00


def compute_zscores(age_months: int, weight_kg: float,
                    height_cm: float, gender: str) -> dict:
    """Return WAZ, HAZ, WHZ and BMI."""
    med_w = who_median_weight(age_months, gender)
    med_h = who_median_height(age_months, gender)

    waz = (weight_kg - med_w) / WHO_SD_WEIGHT
    haz = (height_cm - med_h) / WHO_SD_HEIGHT

    # WHZ: use weight vs expected weight for that height
    expected_w_for_h = (height_cm / med_h) ** 3 * med_w
    whz = (weight_kg - expected_w_for_h) / WHO_SD_WEIGHT

    bmi = weight_kg / ((height_cm / 100) ** 2)

    return {
        "WAZ": round(waz, 2),
        "HAZ": round(haz, 2),
        "WHZ": round(whz, 2),
        "BMI": round(bmi, 2),
        "Median_Weight": round(med_w, 2),
        "Median_Height": round(med_h, 2),
    }


# ── WHO rule-based classification ────────────────────────────────────────────

def classify_status(waz: float, haz: float, whz: float) -> str:
    if waz < -3 or haz < -3 or whz < -3:
        return "Severe"
    if waz < -2 or haz < -2 or whz < -2:
        return "Moderate"
    return "Normal"


def get_indicators(waz: float, haz: float, whz: float, bmi: float) -> dict:
    return {
        "Stunted"    : haz < -2,
        "Wasted"     : whz < -2,
        "Underweight": waz < -2,
        "Overweight" : bmi > 25 or whz > 2,
        "Severe_Acute_Malnutrition": whz < -3,
        "Global_Acute_Malnutrition": whz < -2,
    }


# ── Personalized recommendations ─────────────────────────────────────────────

def get_recommendations(status: str, indicators: dict,
                         diet_type: str, water_source: str,
                         sanitation: str, immunization: str,
                         income_level: str) -> list[dict]:
    """
    Return a prioritized list of recommendations.
    Each item: { 'priority': str, 'category': str, 'message': str, 'scheme': str }
    """
    recs = []

    # ── Nutrition ────────────────────────────────────────────────────────────
    if status == "Severe":
        recs.append({
            "priority": "🔴 URGENT",
            "category": "Medical Referral",
            "message" : "Immediate referral to a Nutrition Rehabilitation Centre (NRC) is required. "
                        "The child meets criteria for Severe Acute Malnutrition (SAM).",
            "scheme"  : "SAM Management under NHM / POSHAN Abhiyaan",
        })
        recs.append({
            "priority": "🔴 URGENT",
            "category": "Therapeutic Food",
            "message" : "Start Ready-to-Use Therapeutic Food (RUTF / Plumpy'Nut). "
                        "Target 150–200 kcal/kg/day for catch-up growth.",
            "scheme"  : "ICDS / Anganwadi Supplementary Nutrition Programme",
        })

    if status == "Moderate":
        recs.append({
            "priority": "🟠 High",
            "category": "Supplementary Nutrition",
            "message" : "Enroll the child in the ICDS Supplementary Nutrition Programme. "
                        "Ensure the child receives the daily take-home ration from the Anganwadi centre.",
            "scheme"  : "ICDS Supplementary Nutrition Programme",
        })

    if indicators.get("Stunted"):
        recs.append({
            "priority": "🟠 High",
            "category": "Diet – Protein & Micronutrients",
            "message" : "Introduce protein-rich foods daily: eggs, dal, milk, paneer, or legumes. "
                        "Add iron-rich greens (spinach, methi). Stunting reflects chronic deficiency.",
            "scheme"  : "POSHAN Abhiyaan – Diet Diversification Initiative",
        })

    if indicators.get("Wasted"):
        recs.append({
            "priority": "🟠 High",
            "category": "Diet – Energy Dense Foods",
            "message" : "Increase caloric density: add ghee/oil to meals, offer peanut-based foods, "
                        "banana, sweet potato. Feed 5–6 small meals per day.",
            "scheme"  : "Mid-Day Meal Scheme (if school age) / Anganwadi SNP",
        })

    if diet_type in ["Poor/Inadequate", "Mostly Cereals"]:
        recs.append({
            "priority": "🟡 Medium",
            "category": "Diet Diversity",
            "message" : "Current diet is inadequate. Aim for ≥4 food groups daily: "
                        "grains + pulses + dairy + vegetables/fruits. "
                        "Include orange/yellow vegetables for Vitamin A.",
            "scheme"  : "POSHAN Abhiyaan – Dietary Diversity Promotion",
        })

    # ── WASH ─────────────────────────────────────────────────────────────────
    if water_source in ["River/Pond"]:
        recs.append({
            "priority": "🟠 High",
            "category": "Water Safety",
            "message" : "Current water source (river/pond) is unsafe. "
                        "Boil water before use or use chlorine tablets. "
                        "Apply for household piped water connection.",
            "scheme"  : "Jal Jeevan Mission – Har Ghar Jal",
        })

    if sanitation == "Open Defecation":
        recs.append({
            "priority": "🟠 High",
            "category": "Sanitation",
            "message" : "Open defecation significantly increases diarrhoea and stunting risk "
                        "(Spears et al., 2013). Apply for a household toilet under SBM-G.",
            "scheme"  : "Swachh Bharat Mission (Gramin) – Free Toilet Construction",
        })

    # ── Immunisation ─────────────────────────────────────────────────────────
    if immunization in ["Partial", "None"]:
        recs.append({
            "priority": "🟡 Medium",
            "category": "Immunization",
            "message" : "Incomplete vaccination increases infection risk, which worsens nutrition. "
                        "Visit the nearest PHC/Anganwadi to complete the UIP schedule "
                        "(BCG, OPV, Pentavalent, Measles-Rubella, Vitamin A supplementation).",
            "scheme"  : "Universal Immunization Programme (UIP)",
        })

    # ── Income / Financial ────────────────────────────────────────────────────
    if income_level == "Low":
        recs.append({
            "priority": "🟡 Medium",
            "category": "Financial Support",
            "message" : "Low household income is a key malnutrition driver. "
                        "The family may be eligible for BPL ration card benefits "
                        "under the National Food Security Act (NFSA) – 5 kg subsidised grain/month.",
            "scheme"  : "NFSA / PDS – BPL Subsidised Food Grains",
        })

    # ── Normal ───────────────────────────────────────────────────────────────
    if status == "Normal" and not any(indicators.values()):
        recs.append({
            "priority": "🟢 Good",
            "category": "Maintain Health",
            "message" : "Child's growth is within normal WHO range. "
                        "Continue balanced diet, regular health check-ups every 3 months, "
                        "and ensure complete vaccination schedule.",
            "scheme"  : "Routine Growth Monitoring – ICDS",
        })

    return recs


# ── Status colour map ─────────────────────────────────────────────────────────

STATUS_COLORS = {
    "Normal"  : "#2d9e5f",
    "Moderate": "#e07b39",
    "Severe"  : "#c0392b",
}

STATUS_BG = {
    "Normal"  : "#eafaf1",
    "Moderate": "#fef5ec",
    "Severe"  : "#fdecea",
}