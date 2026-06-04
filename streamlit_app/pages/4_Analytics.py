import streamlit as st
import pandas as pd

st.title("Analytics Dashboard")

df = pd.read_csv("data/employee_data.csv")

st.subheader("Dataset")

st.dataframe(df)

st.subheader("Summary Statistics")

st.write(df.describe())

st.bar_chart(df["performance_score"])