import streamlit as st

st.title("Add Employee")

name = st.text_input("Employee Name")
experience = st.number_input("Experience", 0, 50)
projects = st.number_input("Projects Completed", 0, 100)
attendance = st.number_input("Attendance", 0, 100)
training = st.number_input("Training Hours", 0, 500)

if st.button("Save"):
    st.success("Employee Saved Successfully")