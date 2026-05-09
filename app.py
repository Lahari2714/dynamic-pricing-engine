import streamlit as st
import joblib

model = joblib.load("model/pricing_model.pkl")

st.title("Dynamic Pricing Engine")

category = st.selectbox("Category", ["electronics", "clothing", "grocery"])
season = st.selectbox("Season", ["normal", "festival"])

demand = st.slider("Demand", 50, 500)
inventory = st.slider("Inventory", 20, 600)

# 🔹 New inputs
competitor_price = st.number_input("Competitor Price")
discount = st.slider("Discount (%)", 0, 50)
rating = st.slider("Customer Rating", 1.0, 5.0)

if st.button("Predict Price"):
    cat_map = {"electronics":0, "clothing":1, "grocery":2}
    season_map = {"normal":0, "festival":1}

    result = model.predict([[
        cat_map[category], demand, inventory, season_map[season],
        competitor_price, discount, rating
    ]])

    st.success(f"Optimal Price: {result[0]}")