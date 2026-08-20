import streamlit as st
import pandas as pd
import pickle

@st.cache_resource
def load_artifacts():

    with open("models/label_encoders.pkl", "rb") as f:
        encoders = pickle.load(f)

    with open("models/xgboost_demand_model.pkl", "rb") as f:
        model = pickle.load(f)

    return model, encoders


# Load model and encoders
model, label_encoders = load_artifacts()

st.title("Demand Forecasting Application")
st.write(
    "Predict product demand using a trained XGBoost model based on various input features."
)

st.divider()

st.header("Input Features")

price = st.number_input(
    "Price",
    min_value=0.0,
    value=50.0
)

discount = st.number_input(
    "Discount (%)",
    min_value=0,
    value=10
)

inventory_level = st.number_input(
    "Inventory Level",
    min_value=0,
    value=100
)

promotion = st.selectbox(
    "Promotion",
    [0, 1]
)

competitor_pricing = st.number_input(
    "Competitor Price",
    min_value=0.0,
    value=45.0
)

category = st.selectbox(
    "Category",
    label_encoders["Category"].classes_.tolist()
)


input_data = pd.DataFrame({
    "Price": [price],
    "Discount": [discount],
    "Inventory Level": [inventory_level],
    "Promotion": [promotion],
    "Competitor Pricing": [competitor_pricing],
    "Category": [category]
})


for col, encoder in label_encoders.items():
    if col in input_data.columns:
        input_data[col] = encoder.transform(input_data[col])


st.divider()

if st.button("Predict Demand"):

    st.write("Features being sent to model:")
    st.write(input_data.columns.tolist())

    prediction = model.predict(input_data)[0]

    st.success(
        f"Predicted Demand: {int(prediction)} units"
    )