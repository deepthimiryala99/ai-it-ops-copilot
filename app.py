import streamlit as st
import pandas as pd

st.set_page_config(page_title="AI IT Operations Copilot", layout="wide")

st.title("AI IT Operations Copilot")
st.write("Analyze IT support tickets, identify trends, and generate operational insights.")

uploaded_file = st.file_uploader("Upload IT Support Tickets CSV", type=["csv"])

if uploaded_file:
    df = pd.read_csv(uploaded_file)

    st.subheader("Ticket Data")
    st.dataframe(df)

    st.subheader("Operational Metrics")

    col1, col2, col3 = st.columns(3)

    col1.metric("Total Tickets", len(df))
    col2.metric("Open Tickets", len(df[df["status"] == "Open"]))
    col3.metric("High Priority Tickets", len(df[df["priority"] == "High"]))

    st.subheader("Tickets by Category")
    st.bar_chart(df["category"].value_counts())

    st.subheader("Priority Distribution")
    st.bar_chart(df["priority"].value_counts())

    st.subheader("Average Resolution Time")
    avg_time = df["resolution_time_hours"].mean()
    st.metric("Avg Resolution Hours", round(avg_time, 2))

    st.subheader("High Priority Incidents")
    st.dataframe(df[df["priority"] == "High"])

else:
    st.info("Upload a CSV ticket file to begin analysis.")