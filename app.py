import joblib
import os
import streamlit as st
import pandas as pd

# ----------------------------
# Page Style (Light-Dark Theme)
# ----------------------------
st.set_page_config(layout="wide")

st.markdown("""
    <style>
        /* Light-dark background */
        .stApp {
            background-color: #2f3136; /* Discord-like grey */
            color: white;
        }

        /* Make ALL text white */
        h1, h2, h3, h4, h5, h6, label, p, span, div {
            color: white !important;
        }

        /* Input fields */
        .stNumberInput input {
            background-color: #1e1f22 !important;
            color: white !important;
            border-radius: 6px;
            padding: 6px;
        }

        /* Prediction card */
        .prediction-card {
            background: #1e1f22;
            border-radius: 15px;
            padding: 30px;
            box-shadow: 0px 4px 12px rgba(0,0,0,0.25);
            text-align: center;
            border: 1px solid #3a3b3f;
        }

        .prediction-title {
            font-size: 22px;
            font-weight: 600;
            color: #f1f1f1;
        }

        .prediction-value {
            font-size: 36px;
            font-weight: 700;
            color: #4da3ff;
            margin-top: 12px;




        
        }
    </style>
""", unsafe_allow_html=True)





# ----------------------------
# Load Model
# ----------------------------
model_path = "model.pkl"
model = None

st.title("My ML Model App")

st.markdown("""
###  Model Description
This application uses a trained machine learning regression model to **predict house prices**.
The model takes into account several important housing and demographic features such as:
location coordinates (longitude and latitude), housing age, room counts, population, and
median income in the neighborhood.  
Enter the housing details on the left, and the model will estimate a **predicted house price**
on the right.
""")

if os.path.exists(model_path):
    try:
        model = joblib.load(model_path)
        st.success("Model loaded successfully.")
    except Exception as e:
        st.error(f"Failed to load model: {e}")
else:
    st.warning("model.pkl not found in this folder!")

# ----------------------------
# Left / Right Layout
# ----------------------------
left, right = st.columns([2, 1])

with left:
    st.subheader("Enter Model Input")

    longitude = st.number_input("Longitude")
    latitude = st.number_input("Latitude")
    housing_age = st.number_input("Housing Median Age")
    rooms = st.number_input("Total Rooms")
    bedrooms = st.number_input("Total Bedrooms")
    population = st.number_input("Population")
    households = st.number_input("Households")
    income = st.number_input("Median Income")

with right:
    st.subheader("Prediction")

    prediction_box = st.empty()

    if st.button("Predict"):
        if model is None:
            st.error("Model not loaded! Put model.pkl in the same folder.")
        else:
            data = pd.DataFrame([[
                longitude, latitude, housing_age,
                rooms, bedrooms, population,
                households, income
            ]], columns=[
                'longitude','latitude','housing_median_age',
                'total_rooms','total_bedrooms','population',
                'households','median_income'
            ])

            prediction = model.predict(data)[0]

            prediction_box.markdown(f"""
                <div class="prediction-card">
                    <div class="prediction-title">Predicted Price</div>
                    <div class="prediction-value">${prediction:,.2f}</div>
                </div>
            """, unsafe_allow_html=True)
