import streamlit as st
import pandas as pd
import numpy as np

st.set_page_config(page_title="Hotel Dashboard", layout="wide")

# Generate fake hotel data
days = ["Mon","Tue","Wed","Thu","Fri","Sat","Sun"]

occupancy = np.random.uniform(50, 95, len(days)).round(1)
adr = np.random.uniform(80, 160, len(days)).round(1)
revenue = (occupancy * adr).round(0)

df = pd.DataFrame({
    "Day": days,
    "Occupancy (%)": occupancy,
    "ADR (€)": adr,
    "Revenue": revenue
})

# Title
st.title("🏨 Hotel Performance Dashboard")

# KPIs
col1, col2, col3 = st.columns(3)
col1.metric("Avg Occupancy", f"{df['Occupancy (%)'].mean():.1f}%")
col2.metric("Avg ADR", f"€{df['ADR (€)'].mean():.1f}")
col3.metric("Total Revenue", f"€{df['Revenue'].sum():,.0f}")

# Charts
st.subheader("Performance Trends")
st.line_chart(df.set_index("Day"))

# Table
st.subheader("Raw Data")
st.dataframe(df)