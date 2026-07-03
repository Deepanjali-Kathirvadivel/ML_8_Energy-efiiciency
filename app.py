import streamlit as st
import pandas as pd
import pickle

# -----------------------------
# Load Model
# -----------------------------
with open("model_pickle", "rb") as f:
    model = pickle.load(f)

# -----------------------------
# Page Configuration
# -----------------------------
st.set_page_config(
    page_title="Energy Efficiency Prediction",
    page_icon="🏠",
    layout="centered"
)

st.title("🏠 Building Energy Efficiency Prediction")
st.write("Predict Heating Load (Y1) and Cooling Load (Y2)")

st.divider()

# -----------------------------
# User Inputs
# -----------------------------

relative_compactness = st.number_input(
    "Relative Compactness (X1)",
    min_value=0.50,
    max_value=1.00,
    value=0.98,
    step=0.01
)

surface_area = st.number_input(
    "Surface Area (X2)",
    min_value=400.0,
    max_value=900.0,
    value=514.5
)

wall_area = st.number_input(
    "Wall Area (X3)",
    min_value=200.0,
    max_value=500.0,
    value=294.0
)

roof_area = st.number_input(
    "Roof Area (X4)",
    min_value=100.0,
    max_value=300.0,
    value=110.25
)

overall_height = st.selectbox(
    "Overall Height (X5)",
    [3.5, 7.0]
)

orientation = st.selectbox(
    "Orientation (X6)",
    [2, 3, 4, 5]
)

glazing_area = st.selectbox(
    "Glazing Area (X7)",
    [0.0, 0.10, 0.25, 0.40]
)

glazing_distribution = st.selectbox(
    "Glazing Area Distribution (X8)",
    [0, 1, 2, 3, 4, 5]
)

# -----------------------------
# Prediction
# -----------------------------

if st.button("Predict Energy Loads"):

    input_data = pd.DataFrame({
        "X1":[relative_compactness],
        "X2":[surface_area],
        "X3":[wall_area],
        "X4":[roof_area],
        "X5":[overall_height],
        "X6":[orientation],
        "X7":[glazing_area],
        "X8":[glazing_distribution]
    })

    prediction = model.predict(input_data)

    heating_load = prediction[0][0]
    cooling_load = prediction[0][1]

    st.success(f"🔥 Heating Load (Y1): {heating_load:.2f}")

    st.success(f"❄️ Cooling Load (Y2): {cooling_load:.2f}")

    st.subheader("Input Details")
    st.dataframe(input_data)