import streamlit as st
import joblib

from database.insert_prediction import save_employee

model = joblib.load("models/model.pkl")

st.title("Employee Performance Prediction")

name = st.text_input("Employee Name")

experience = st.number_input("Experience", 0, 50)
projects = st.number_input("Projects Completed", 0, 100)
attendance = st.number_input("Attendance", 0, 100)
training = st.number_input("Training Hours", 0, 500)

if st.button("Predict and Save"):

    prediction = model.predict(
        [[experience, projects, attendance, training]]
    )[0]

    save_employee(
        name,
        experience,
        projects,
        attendance,
        training,
        float(prediction)
    )

    st.success(
        f"Employee Saved. Predicted Score = {prediction:.2f}"
    )