import streamlit as st
import pandas as pd
import plotly.express as px

# Load dataset
df = pd.read_csv("campaign_data.csv")

st.title("📊 Ad Campaign Optimization Dashboard")

# Dropdown filter
channel = st.selectbox("Select a Channel:", df["Channel"].unique())
filtered = df[df["Channel"] == channel]

# KPI metrics
st.subheader(f"Performance Summary for {channel}")
st.write(filtered[["CTR", "Conversion_Rate", "CPA", "ROAS"]].mean().round(2))

# CTR by Audience
fig1 = px.bar(filtered, x="Audience", y="CTR", title=f"CTR by Audience ({channel})")
st.plotly_chart(fig1)

# CPA over time
fig2 = px.line(filtered, x="Date", y="CPA", title=f"CPA Trend Over Time ({channel})")
st.plotly_chart(fig2)

# Spend vs Conversions
fig3 = px.scatter(filtered, x="Spend", y="Conversions",
                  size="Impressions", color="Audience",
                  title=f"Spend vs Conversions ({channel})")
st.plotly_chart(fig3)
