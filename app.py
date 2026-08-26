import streamlit as st
import joblib
import pandas as pd

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Industrial Safety",
    page_icon="⚙️",
    layout="centered"
)

# -----------------------------
# Load Trained Model
# -----------------------------
model = joblib.load("industrial_safety_model.pkl")

# -----------------------------
# Title
# -----------------------------
st.title("⚙️ Industrial Safety & Predictive Maintenance")
st.write(
    "Machine Failure Risk Prediction System"
)

st.divider()

# -----------------------------
# Machine Inputs
# -----------------------------
st.subheader("Machine Parameters")

machine_type = st.selectbox(
    "Machine Type",
    ["L", "M", "H"]
)

air_temperature = st.number_input(
    "Air Temperature [K]",
    min_value=295.0,
    max_value=305.0,
    value=300.0
)

process_temperature = st.number_input(
    "Process Temperature [K]",
    min_value=305.0,
    max_value=314.0,
    value=310.0
)

rotational_speed = st.number_input(
    "Rotational Speed [rpm]",
    min_value=1000,
    max_value=3000,
    value=1500
)

torque = st.number_input(
    "Torque [Nm]",
    min_value=0.0,
    max_value=80.0,
    value=40.0
)

tool_wear = st.number_input(
    "Tool Wear [min]",
    min_value=0,
    max_value=300,
    value=100
)

st.divider()

# -----------------------------
# Prediction
# -----------------------------
if st.button(
    "🔍 Predict Machine Risk",
    use_container_width=True
):

    input_data = {
        "Type": machine_type,
        "Air temperature [K]": air_temperature,
        "Process temperature [K]": process_temperature,
        "Rotational speed [rpm]": rotational_speed,
        "Torque [Nm]": torque,
        "Tool wear [min]": tool_wear
    }

    input_df = pd.DataFrame([input_data])

    # Failure probability
    probability = float(
        model.predict_proba(input_df)[0, 1]
    )

    # Classification threshold = 0.45
    prediction = int(probability >= 0.45)

    # -----------------------------
    # Risk Classification
    # -----------------------------
    if probability < 0.30:
        risk_level = "Low Risk"
    elif probability < 0.60:
        risk_level = "Medium Risk"
    else:
        risk_level = "High Risk"

    # -----------------------------
    # Recommendations
    # -----------------------------
    recommendations = []

    if risk_level == "Low Risk":
        recommendations.append(
            "Continue normal monitoring."
        )

    elif risk_level == "Medium Risk":
        recommendations.append(
            "Schedule a maintenance inspection."
        )

    else:
        recommendations.append(
            "Prioritize maintenance inspection before continued operation."
        )

    if torque > 60:
        recommendations.append(
            "Check for excessive mechanical load or abnormal torque."
        )

    if rotational_speed > 1800:
        recommendations.append(
            "Inspect rotational-speed conditions."
        )

    if tool_wear > 200:
        recommendations.append(
            "Inspect tool wear and consider tool replacement."
        )

    # -----------------------------
    # Results
    # -----------------------------
    st.subheader("Prediction Results")

    st.metric(
        "Failure Probability",
        f"{probability:.1%}"
    )

    if risk_level == "Low Risk":
        st.success(f"🟢 {risk_level}")

    elif risk_level == "Medium Risk":
        st.warning(f"🟡 {risk_level}")

    else:
        st.error(f"🔴 {risk_level}")

    if prediction == 1:
        st.error("⚠️ Machine Failure Predicted")
    else:
        st.info("✓ No Failure Predicted")

    # -----------------------------
    # Recommendations
    # -----------------------------
    st.subheader("Maintenance Recommendations")

    for recommendation in recommendations:
        st.write(f"• {recommendation}")