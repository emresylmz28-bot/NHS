import streamlit as st

st.set_page_config(
    page_title="Newborn Hearing Screening Risk Assessment",
    page_icon="👶",
    layout="wide"
)

st.title("Newborn Hearing Screening Risk Assessment")

st.markdown(
    """
This application evaluates newborn hearing loss risk factors and provides a 
**low / moderate / high risk** classification.

> This tool is intended for clinical decision support only. It does not provide a diagnosis.
"""
)

st.divider()

FEATURE_WEIGHTS = {
    "NICU Stay Duration (days)": 30.7,
    "Positive Family History": 20.3,
    "Medication Use During Pregnancy": 13.9,
    "Consanguineous Marriage": 11.1,
    "Gestational Week": 7.7,
    "Other Risk Factors": 5.1,
    "Maternal Infection During Pregnancy": 4.9,
    "Additional Disability": 4.2,
    "Hyperbilirubinemia": 1.4,
    "Chronic Disease": 0.5,
    "Low Birth Weight": 0.4,
    "Prematurity": 0.0,
    "Phototherapy": 0.0,
    "Presence of Syndrome": 0.0,
    "Presence of Infection": 0.0,
}

left, right = st.columns([2, 1])

with left:
    st.subheader("Risk Factors")

    col1, col2 = st.columns(2)

    with col1:
        nicu_days = st.number_input(
            "NICU stay duration (days)",
            min_value=0.0,
            max_value=365.0,
            value=0.0,
            step=1.0
        )

        gestational_week = st.number_input(
            "Gestational week",
            min_value=20.0,
            max_value=42.0,
            value=38.0,
            step=0.5
        )

        positive_family_history = st.selectbox(
            "Positive family history of hearing loss",
            ["No", "Yes"]
        )

        medication_pregnancy = st.selectbox(
            "Ototoxic / high-risk medication use during pregnancy",
            ["No", "Yes"]
        )

        consanguineous_marriage = st.selectbox(
            "Consanguineous marriage",
            ["No", "Yes"]
        )

        maternal_infection = st.selectbox(
            "Maternal infection during pregnancy",
            ["No", "Yes"]
        )

    with col2:
        hyperbilirubinemia = st.selectbox(
            "Hyperbilirubinemia",
            ["No", "Yes"]
        )

        phototherapy = st.selectbox(
            "Phototherapy",
            ["No", "Yes"]
        )

        low_birth_weight = st.selectbox(
            "Low birth weight",
            ["No", "Yes"]
        )

        prematurity = st.selectbox(
            "Prematurity",
            ["No", "Yes"]
        )

        chronic_disease = st.selectbox(
            "Chronic disease",
            ["No", "Yes"]
        )

        additional_disability = st.selectbox(
            "Additional disability / comorbidity",
            ["No", "Yes"]
        )

        syndrome = st.selectbox(
            "Presence of syndrome",
            ["No", "Yes"]
        )

        infection = st.selectbox(
            "Neonatal infection",
            ["No", "Yes"]
        )

        other_risk = st.selectbox(
            "Other risk factors",
            ["No", "Yes"]
        )


def calculate_risk():
    score = 0
    explanations = []

    if nicu_days >= 10:
        score += FEATURE_WEIGHTS["NICU Stay Duration (days)"] * 1.00
        explanations.append("NICU stay ≥10 days: strong risk factor")
    elif nicu_days >= 5:
        score += FEATURE_WEIGHTS["NICU Stay Duration (days)"] * 0.75
        explanations.append("NICU stay ≥5 days: important risk factor")
    elif nicu_days > 0:
        score += FEATURE_WEIGHTS["NICU Stay Duration (days)"] * 0.35
        explanations.append("Short NICU stay: mild to moderate risk contribution")

    if gestational_week < 32:
        score += FEATURE_WEIGHTS["Gestational Week"] * 1.00
        explanations.append("Gestational week <32: high prematurity-related risk")
    elif gestational_week < 37:
        score += FEATURE_WEIGHTS["Gestational Week"] * 0.70
        explanations.append("Gestational week <37: prematurity-related risk")

    binary_features = {
        "Positive Family History": positive_family_history,
        "Medication Use During Pregnancy": medication_pregnancy,
        "Consanguineous Marriage": consanguineous_marriage,
        "Other Risk Factors": other_risk,
        "Maternal Infection During Pregnancy": maternal_infection,
        "Additional Disability": additional_disability,
        "Hyperbilirubinemia": hyperbilirubinemia,
        "Chronic Disease": chronic_disease,
        "Low Birth Weight": low_birth_weight,
        "Prematurity": prematurity,
        "Phototherapy": phototherapy,
        "Presence of Syndrome": syndrome,
        "Presence of Infection": infection,
    }

    for feature, value in binary_features.items():
        if value == "Yes":
            weight = FEATURE_WEIGHTS[feature]
            score += weight
            if weight > 0:
                explanations.append(f"{feature}: contributes to risk")

    if syndrome == "Yes":
        score += 5
        explanations.append("Presence of syndrome: clinically important risk factor")

    if infection == "Yes":
        score += 4
        explanations.append("Neonatal infection: clinically important risk factor")

    if phototherapy == "Yes" and hyperbilirubinemia == "Yes":
        score += 2
        explanations.append("Hyperbilirubinemia with phototherapy: additional risk contribution")

    if prematurity == "Yes" and gestational_week < 37:
        score += 2
        explanations.append("Prematurity and low gestational week are both present")

    score = min(score, 100)

    return score, explanations


score, explanations = calculate_risk()

with right:
    st.subheader("Risk Result")

    if score < 20:
        risk_class = "Low Risk"
        st.success(risk_class)
    elif score < 45:
        risk_class = "Moderate Risk"
        st.warning(risk_class)
    else:
        risk_class = "High Risk"
        st.error(risk_class)

    st.metric("Risk score", f"{score:.1f} / 100")

    st.info(
    "This machine learning–based tool estimates the risk of hearing loss in newborns. "
    "It is intended for screening and clinical decision-support purposes only and does not provide a definitive diagnosis. "
    "Please consult a clinician for comprehensive audiological evaluation and medical decision-making."
)