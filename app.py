import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("delivery_model.pkl")

st.set_page_config(
    page_title="Delivery Time Estimator",
    page_icon="🚴",
    layout="centered"
)

st.title("🚴 Delivery Time Estimator")
st.write("Predict how long your food delivery will take.")

st.divider()

st.subheader("Enter Delivery Details")

col1, col2 = st.columns(2)

with col1:
    distance = st.number_input(
        "Distance (km)",
        min_value=0.1,
        max_value=100.0,
        value=5.0,
        step=0.1
    )

    age = st.number_input(
        "Delivery Person's Age",
        min_value=18,
        max_value=70,
        value=25
    )

    rating = st.number_input(
        "Delivery Person's Rating",
        min_value=1.0,
        max_value=5.0,
        value=4.5,
        step=0.1
    )

    multiple_deliveries = st.selectbox(
        "Multiple Deliveries",
        [0, 1, 2, 3]
    )

    vehicle_condition = st.selectbox(
        "Vehicle Condition",
        [0, 1, 2, 3]
    )

with col2:
    weather = st.selectbox(
        "Weather Conditions",
        ["Sunny", "Cloudy", "Fog", "Stormy", "Sandstorms", "Windy"]
    )

    traffic = st.selectbox(
        "Road Traffic Density",
        ["Low", "Medium", "High", "Jam"]
    )

    order_type = st.selectbox(
        "Type of Order",
        ["Snack", "Meal", "Drinks", "Buffet"]
    )

    vehicle_type = st.selectbox(
        "Type of Vehicle",
        ["motorcycle", "scooter", "electric_scooter"]
    )

    festival = st.selectbox(
        "Festival",
        ["No", "Yes"]
    )

    city = st.selectbox(
        "City",
        ["Metropolitian", "Urban", "Semi-Urban"]
    )

st.divider()

if st.button("Estimate Delivery Time", use_container_width=True):

    input_data = pd.DataFrame([{
        "distance_km": distance,
        "Delivery_person_Age": age,
        "Delivery_person_Ratings": rating,
        "multiple_deliveries": multiple_deliveries,
        "Vehicle_condition": vehicle_condition,
        "Weather_conditions": weather,
        "Road_traffic_density": traffic,
        "Type_of_order": order_type,
        "Type_of_vehicle": vehicle_type,
        "Festival": festival,
        "City": city
    }])

    prediction = model.predict(input_data)[0]

    st.success("Prediction Completed!")

    st.metric(
        label="Estimated Delivery Time",
        value=f"{prediction:.1f} minutes"
    )

    st.caption("This is a machine-learning estimate, not a guaranteed delivery time.")