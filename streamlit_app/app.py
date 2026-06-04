import streamlit as st

st.set_page_config(
    page_title="Employee Performance System",
    page_icon="📊",
    layout="wide"
)

st.title("Employee Performance Prediction System")

st.write("""
Welcome to Employee Performance Prediction System

Use the sidebar to navigate:
- Add Employee
- View Employees
- Predict Performance
- Analytics
""")