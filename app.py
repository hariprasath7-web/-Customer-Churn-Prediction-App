import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("churn_model.pkl")

# Page configuration
st.set_page_config(
    page_title="Customer Churn Prediction",
    page_icon="📊",
    layout="centered"
)

st.title("📊 Customer Churn Prediction")
st.write("AI-powered customer churn prediction system")

st.divider()

# Customer details
st.subheader("Enter Customer Details")

age = st.number_input("Customer Age", min_value=18, max_value=100, value=25)
monthly_charges = st.number_input(
    "Monthly Charges", min_value=0.0, value=50.0
)
tenure = st.number_input("Tenure (Months)", min_value=0, value=12)

contract = st.selectbox(
    "Contract Type",
    ["Month-to-month", "One year"]
)

if st.button("Predict Churn"):

    contract_one_year = 1 if contract == "One year" else 0

    input_data = pd.DataFrame([{
        "Age": age,
        "MonthlyCharges": monthly_charges,
        "Tenure": tenure,
        "Contract_Yearly": contract_one_year
    }])

    prediction = model.predict(input_data)[0]
    probability = model.predict_proba(input_data)[0][1]

    st.divider()
    st.subheader("Prediction Result")

    st.metric("Churn Probability", f"{probability * 100:.2f}%")

    if prediction == 1:
        st.error("⚠️ Customer is predicted to churn.")
    else:
        st.success("✅ Customer is predicted to stay.")

    st.progress(float(probability))

st.caption("Educational project – predictions are not guaranteed.")