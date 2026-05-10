"""
generate_dataset.py
NutriGuard – Child Malnutrition Prediction and Monitoring System
Generates a synthetic dataset of 2,000 child health records based on
WHO growth standards and NFHS-5 India data distributions.
"""

import numpy as np
import pandas as pd
import os

np.random.seed(42)
N = 2000

# ── Indian states and their approximate malnutrition burden weights ──────────
STATES = {
    "Uttar Pradesh": 0.12, "Bihar": 0.10, "Madhya Pradesh": 0.09,
    "Jharkhand": 0.08,    "Rajasthan": 0.07, "Odisha": 0.07,
    "Chhattisgarh": 0.06, "West Bengal": 0.06, "Maharashtra": 0.05,
    "Assam": 0.05,        "Gujarat": 0.05,  "Karnataka": 0.04,
    "Tamil Nadu": 0.04,   "Andhra Pradesh": 0.04, "Telangana": 0.04,
    "Kerala": 0.02,       "Punjab": 0.02,   "Haryana": 0.02,
    "Delhi": 0.02,        "Himachal Pradesh": 0.01,
}
state_names  = list(STATES.keys())
state_weights = np.array(list(STATES.values()))
state_weights /= state_weights.sum()

# ── WHO median reference values (simplified LMS approximation) ───────────────
def who_median_weight(age_months, gender):
    """Return approximate WHO median weight (kg) for age & gender."""
    base = 3.3 + age_months * 0.19
    if age_months > 12:
        base = 3.3 + 12 * 0.19 + (age_months - 12) * 0.15
    if age_months > 24:
        base = 3.3 + 12 * 0.19 + 12 * 0.15 + (age_months - 24) * 0.12
    if age_months > 36:
        base = (3.3 + 12 * 0.19 + 12 * 0.15 + 12 * 0.12
                + (age_months - 36) * 0.10)
    if age_months > 48:
        base = (3.3 + 12 * 0.19 + 12 * 0.15 + 12 * 0.12 + 12 * 0.10
                + (age_months - 48) * 0.09)
    return base * (1.02 if gender == "Male" else 1.0)

def who_median_height(age_months, gender):
    """Return approximate WHO median height (cm) for age & gender."""
    if age_months <= 24:
        base = 49.9 + age_months * 1.2
    elif age_months <= 36:
        base = 49.9 + 24 * 1.2 + (age_months - 24) * 0.95
    elif age_months <= 48:
        base = 49.9 + 24 * 1.2 + 12 * 0.95 + (age_months - 36) * 0.85
    else:
        base = 49.9 + 24 * 1.2 + 12 * 0.95 + 12 * 0.85 + (age_months - 48) * 0.80
    return base * (1.01 if gender == "Male" else 1.0)

WHO_SD_WEIGHT = 1.1   # approximate SD for weight Z-score
WHO_SD_HEIGHT = 5.0   # approximate SD for height Z-score

def classify_status(waz, haz, whz):
    """WHO rule-based classification."""
    if waz < -3 or haz < -3 or whz < -3:
        return "Severe"
    if waz < -2 or haz < -2 or whz < -2:
        return "Moderate"
    return "Normal"

# ── Generate records ─────────────────────────────────────────────────────────
records = []
for _ in range(N):
    gender     = np.random.choice(["Male", "Female"])
    age_months = int(np.random.uniform(0, 60))
    state      = np.random.choice(state_names, p=state_weights)

    # Socio-environmental factors
    income_level   = np.random.choice(["Low", "Middle", "High"],
                                       p=[0.55, 0.35, 0.10])
    diet_type      = np.random.choice(
        ["Balanced", "Vegetarian", "Poor/Inadequate", "Mostly Cereals"],
        p=[0.20, 0.30, 0.30, 0.20])
    water_source   = np.random.choice(
        ["Tap/Piped", "Borewell", "River/Pond", "Protected Well"],
        p=[0.35, 0.30, 0.15, 0.20])
    sanitation     = np.random.choice(
        ["Open Defecation", "Shared Toilet", "Private Toilet"],
        p=[0.30, 0.35, 0.35])
    immunization   = np.random.choice(["Complete", "Partial", "None"],
                                       p=[0.55, 0.30, 0.15])
    mother_edu     = np.random.choice(
        ["Illiterate", "Primary", "Secondary", "Graduate+"],
        p=[0.25, 0.30, 0.30, 0.15])
    breastfed      = np.random.choice(["Yes", "No"], p=[0.65, 0.35])
    birth_weight   = round(np.random.normal(2.8, 0.5), 2)
    birth_weight   = max(1.0, min(5.0, birth_weight))

    # Risk adjustment for Z-score generation
    risk_adj = 0.0
    if income_level   == "Low":            risk_adj -= 0.5
    if diet_type      in ["Poor/Inadequate","Mostly Cereals"]: risk_adj -= 0.4
    if water_source   in ["River/Pond"]:   risk_adj -= 0.3
    if sanitation     == "Open Defecation":risk_adj -= 0.4
    if immunization   == "None":           risk_adj -= 0.2
    if mother_edu     == "Illiterate":     risk_adj -= 0.3
    if breastfed      == "No":             risk_adj -= 0.2
    if birth_weight   < 2.5:              risk_adj -= 0.4
    if state in ["Uttar Pradesh","Bihar","Madhya Pradesh","Jharkhand"]:
        risk_adj -= 0.3

    # Generate Z-scores
    waz = round(np.random.normal(risk_adj - 0.8, 1.2), 2)
    haz = round(np.random.normal(risk_adj - 0.9, 1.3), 2)
    whz = round(np.random.normal(risk_adj - 0.6, 1.1), 2)

    # Derive anthropometric measurements from Z-scores
    med_w  = who_median_weight(age_months, gender)
    med_h  = who_median_height(age_months, gender)
    weight = round(med_w + waz * WHO_SD_WEIGHT, 2)
    height = round(med_h + haz * WHO_SD_HEIGHT, 2)
    weight = max(1.5, weight)
    height = max(40.0, height)

    bmi    = round(weight / ((height / 100) ** 2), 2)
    status = classify_status(waz, haz, whz)

    # Indicator flags
    stunted    = "Yes" if haz < -2 else "No"
    wasted     = "Yes" if whz < -2 else "No"
    underweight= "Yes" if waz < -2 else "No"

    records.append({
        "Child_ID"       : f"NG{_+1:04d}",
        "Age_Months"     : age_months,
        "Gender"         : gender,
        "State"          : state,
        "Weight_kg"      : weight,
        "Height_cm"      : height,
        "BMI"            : bmi,
        "WAZ"            : waz,
        "HAZ"            : haz,
        "WHZ"            : whz,
        "Nutrition_Status": status,
        "Stunted"        : stunted,
        "Wasted"         : wasted,
        "Underweight"    : underweight,
        "Diet_Type"      : diet_type,
        "Water_Source"   : water_source,
        "Sanitation"     : sanitation,
        "Income_Level"   : income_level,
        "Immunization"   : immunization,
        "Mother_Education": mother_edu,
        "Breastfed_6mo"  : breastfed,
        "Birth_Weight_kg": birth_weight,
    })

df = pd.DataFrame(records)

# Save to data/ folder
os.makedirs("data", exist_ok=True)
df.to_csv("data/nutriguard_dataset.csv", index=False)
print(f"✅ Dataset generated: {len(df)} records")
print(df["Nutrition_Status"].value_counts())
print(df.head(3))