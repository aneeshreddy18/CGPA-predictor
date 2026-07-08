import streamlit as st
import pickle
import numpy as np

# Load the trained model
with open("linear_regression_model.pkl", "rb") as file:
    model = pickle.load(file)

st.title("Placement Package Predictor")

st.write("Predict package based on CGPA")

cgpa = st.number_input(
    "Enter your CGPA",
    min_value=0.0,
    max_value=10.0,
    value=7.0,
    step=0.01
)

if st.button("Predict"):
    prediction = model.predict([[cgpa]])
    st.success(f"Predicted Package: {prediction[0]:.2f} LPA")