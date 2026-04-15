import streamlit as st
from predict import predict_output
from explain import get_shap_values, FEATURE_COLS
from utils import get_category
import plotly.graph_objects as go

# PAGE CONFIG

st.set_page_config(page_title="Carbon Footprint Predictor", layout="wide")

# SIDEBAR (INPUTS)

st.sidebar.header("Input Parameters")
st.sidebar.markdown("---")

st.sidebar.info("Adjust values to estimate your carbon footprint ")

# Transportation
st.sidebar.subheader("Transportation")
vehicle = st.sidebar.slider("Vehicle (km)", 0, 150, 30)
public  = st.sidebar.slider("Public Transport (km)", 0, 150, 20)
plane   = st.sidebar.slider("Flights", 0, 30, 2)
train   = st.sidebar.slider("Train Trips", 0, 50, 5)

# Lifestyle
st.sidebar.subheader("Lifestyle")
elec    = st.sidebar.slider("Electricity (kWh)", 0.0, 20.0, 3.0)
water   = st.sidebar.slider("Water Usage (L)", 0, 50, 10)
waste   = st.sidebar.slider("Waste (kg)", 0.34, 0.50, 0.42)
diet    = st.sidebar.selectbox("Diet Type", ['Veg', 'MostlyVeg', 'Both', 'MostlyNonVeg', 'NonVeg'])

# TOP SECTION (TITLE + MODEL)

top1, top2 = st.columns([3, 2])

with top1:
    st.title("Carbon Footprint Predictor")

with top2:
    st.markdown("### Select Model")
    model_name = st.radio(
        "",
        ["Ridge", "Random Forest", "XGBoost"],
        horizontal=True
    )

# INPUT DICTIONARY

inputs = {
    "vehicle": vehicle,
    "public": public,
    "plane": plane,
    "train": train,
    "elec": elec,
    "water": water,
    "waste": waste,
    "diet": diet
}

pred, scaled = predict_output(inputs, model_name)

# TOP SECTION — Environmental Impact
trees_needed = pred / 21 # 1 tree absorbs ~21 kg CO2/year 

col1, col2 = st.columns([1, 2], vertical_alignment="center")  # ← add this

with col1:
    st.markdown("### Environmental Impact")
with col2:
    st.write(f"Equivalent to planting **{trees_needed:.0f} trees/year**")

# MIDDLE SECTION (Prediction + SHAP)
col1, col2 = st.columns([1, 2])

# LEFT - Prediction + Gauge
with col1:
    st.subheader("Prediction")

    st.metric("Carbon Footprint", f"{pred:.2f} kg CO₂e")

    # Gauge Chart
    gauge = go.Figure(go.Indicator(
        mode="gauge+number",
        value=pred,
        title={'text': "CO₂ Level"},
        gauge={
            'axis': {'range': [0, 10]},
            'bar': {'color': "black"},
            'steps': [
                {'range': [0, 3], 'color': "green"},
                {'range': [3, 6], 'color': "yellow"},
                {'range': [6, 10], 'color': "red"},
            ]
        }
    ))

    gauge.update_layout(height=300)
    st.plotly_chart(gauge, use_container_width=True)

# RIGHT - SHAP

with col2:
    st.subheader("Feature Contributions")

    sv, base = get_shap_values(model_name, scaled)
    contrib = sorted(zip(FEATURE_COLS, sv), key=lambda x: abs(x[1]), reverse=True)

    top_contrib = contrib[:5]
    features = [f for f, v in top_contrib]
    values   = [v for f, v in top_contrib]

    colors = ['green' if v < 0 else 'red' for v in values]

    fig = go.Figure(go.Bar(
        x=values,
        y=features,
        orientation='h',
        marker_color=colors,
        text=[f"{v:.2f}" for v in values],
        textposition='auto'
    ))

    fig.update_layout(
        title="Top Feature Impact (SHAP)",
        height=400
    )

    st.plotly_chart(fig, use_container_width=True)

# EXPLANATION SUMMARY

st.markdown("---")
st.subheader("Explanation Summary")

positive = [(f, v) for f, v in contrib if v > 0][:2]
negative = [(f, v) for f, v in contrib if v < 0][:2]

colA, colB = st.columns(2)

with colA:
    st.markdown("### Increasing Impact")
    for f, v in positive:
        st.write(f"• {f.replace('_',' ')}")

with colB:
    st.markdown("### Reducing Impact")
    for f, v in negative:
        st.write(f"• {f.replace('_',' ')}")

# CATEGORY BAR

st.markdown("---")

category = get_category(pred)

if "Low" in category:
    st.success(f" {category}")
elif "Moderate" in category:
    st.warning(f" {category}")
else:
    st.error(f" {category}")

# SUGGESTIONS (3 COLUMN STYLE)

st.markdown("---")
st.subheader("Personalized Suggestions")

tips_dict = {
    "Plane_Journey_Count": [
        "Reduce flights by using trains",
        "Choose direct flights",
        "Combine multiple trips"
    ],
    "Personal_Vehicle_Km": [
        "Try carpooling",
        "Use bicycle",
        "Work remotely"
    ],
    "Public_Vehicle_Km": [
        "Use electric transport",
        "Walk short distances"
    ],
    "Electricity_Kwh": [
        "Switch to LED bulbs",
        "Turn off appliances",
        "Use solar panels"
    ],
    "Water_Usage_Liters": [
        "Take shorter showers",
        "Fix leaks",
        "Use efficient appliances"
    ],
    "Waste_Kg": [
        "Recycle waste",
        "Avoid plastics",
        "Reduce food waste"
    ],
    "Diet_Type": [
        "Eat more plant-based food",
        "Reduce meat",
        "Try meat-free days"
    ]
}

top_features = [f for f, v in contrib if v > 0][:3]

cols = st.columns(3)

for i, feature in enumerate(top_features):
    with cols[i]:
        st.markdown(f"### {feature.replace('_',' ')}")
        if feature in tips_dict:
            for tip in tips_dict[feature][:2]:
                st.write(f"{tip}")