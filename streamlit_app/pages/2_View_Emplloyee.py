import streamlit as st
import pandas as pd

st.title("View Employees")

try:
    df = pd.read_csv("data/employee_data.csv")
    st.dataframe(df)
except:
    st.error("Dataset not found")