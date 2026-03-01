import streamlit as st
import pandas as pd

st.title("AI Marketing Analytics & Revenue Optimization Dashboard")

# Load your processed data
rfm = pd.read_csv("rfm_final.csv")

st.header("Key Metrics")

col1, col2, col3 = st.columns(3)

col1.metric("Total Customers", rfm.shape[0])
col2.metric("Average CLV", round(rfm['CLV'].mean(), 2))
col3.metric("High Risk Customers", (rfm['Churn_Label'] == 1).sum())

st.header("Customer Segments")

segment_counts = rfm['Segment'].value_counts()
st.bar_chart(segment_counts)

st.header("Churn Risk Distribution")

risk_counts = rfm['Churn_Risk'].value_counts()
st.bar_chart(risk_counts)

st.header("Top Customers by CLV")

top_clv = rfm.sort_values(by='CLV', ascending=False).head(10)
st.dataframe(top_clv)
