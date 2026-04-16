import streamlit as st
from main import load_and_process_data
from llm import generate_insights

st.title("📊 Renewal Risk Intelligence Dashboard")

df = load_and_process_data()

# Metrics
st.metric("Total Customers", len(df))
st.metric("High Risk Customers", len(df[df["risk"] == "High"]))

st.subheader("All Customers")
st.dataframe(df)

# High risk customers
st.subheader("🚨 High Risk Customers")
high_risk = df[df["risk"] == "High"]
st.dataframe(high_risk)

# AI Insights (Auto)
st.subheader("🤖 AI Insights (Top 3 High Risk Customers)")

for _, row in high_risk.head(3).iterrows():
    st.write(f"### Customer: {row['customer_id']}")
    insight = generate_insights(row.to_dict())
    st.write(insight)