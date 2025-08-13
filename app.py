import streamlit as st
import pickle

# Load model
with open("student_score_model.pkl", "rb") as file:
    model = pickle.load(file)

# Title
st.title("📚 Student Score Predictor")
st.write("Predict exam score based on study hours.")

# Input hours
hours = st.number_input("Enter study hours:", min_value=0.0, max_value=24.0, step=0.5)

# Predict button
if st.button("Predict"):
    predicted_score = model.predict([[hours]])
    st.success(f"Predicted Score for {hours} hours: {predicted_score[0]:.2f}")
