import streamlit as st
import pandas as pd
import joblib

# Load trained model
model = joblib.load("credit_card_fraud_detection_model.pkl")

st.set_page_config(page_title="Credit Card Fraud Detection", page_icon="💳")

st.title("💳 Credit Card Fraud Detection")
st.write("Enter transaction details to check whether the transaction is Fraud or Genuine.")

# Input fields
amount = st.number_input("Transaction Amount (₹)", min_value=1.0, value=1000.0)
time_hour = st.slider("Transaction Time (Hour)", 0, 23, 12)
location = st.selectbox(
    "Location",
    ["Ahmedabad", "Bangalore", "Delhi", "Mumbai", "Pune", "Surat"]
)
transaction_type = st.selectbox(
    "Transaction Type",
    ["Online", "POS", "ATM"]
)
merchant_category = st.selectbox(
    "Merchant Category",
    ["Shopping", "Food", "Travel", "Electronics", "Grocery", "Entertainment"]
)
transaction_frequency = st.number_input(
    "Transaction Frequency",
    min_value=1,
    max_value=100,
    value=5
)
international = st.selectbox("International Transaction", ["No", "Yes"])

if st.button("🔍 Predict"):
    # Create input with the exact columns used during model training
    input_data = pd.DataFrame([{
        "Transaction_ID": 501,
        "Amount": amount,
        "Time_Hour": time_hour,
        "Transaction_Frequency": transaction_frequency,

        "Location_Bangalore": int(location == "Bangalore"),
        "Location_Delhi": int(location == "Delhi"),
        "Location_Mumbai": int(location == "Mumbai"),
        "Location_Pune": int(location == "Pune"),
        "Location_Surat": int(location == "Surat"),

        "Transaction_Type_Online": int(transaction_type == "Online"),
        "Transaction_Type_POS": int(transaction_type == "POS"),

        "Merchant_Category_Entertainment": int(merchant_category == "Entertainment"),
        "Merchant_Category_Food": int(merchant_category == "Food"),
        "Merchant_Category_Grocery": int(merchant_category == "Grocery"),
        "Merchant_Category_Shopping": int(merchant_category == "Shopping"),
        "Merchant_Category_Travel": int(merchant_category == "Travel"),

        "International_Yes": int(international == "Yes")
    }])

    # Keep the same feature order as training
    input_data = input_data[model.feature_names_in_]

    prediction = model.predict(input_data)[0]

    if prediction == 1:
        st.error("⚠️ Fraud Transaction Detected!")
    else:
        st.success("✅ Genuine Transaction")
