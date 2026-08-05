import streamlit as st
import pandas as pd
import plotly.express as px

from src.db import category_distribution, decision_distribution

st.set_page_config(
    page_title="Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("📊 Moderation Analytics")

# -------------------------
# Category Distribution
# -------------------------

category_data = category_distribution()

if category_data:

    df = pd.DataFrame(
        category_data,
        columns=["Category", "Count"]
    )

    fig = px.bar(
        df,
        x="Category",
        y="Count",
        color="Category",
        title="Detected Categories"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No data available.")

st.divider()

# -------------------------
# Review Decision Breakdown
# -------------------------

decision_data = decision_distribution()

if decision_data:

    df = pd.DataFrame(
        decision_data,
        columns=["Decision", "Count"]
    )

    fig = px.pie(
        df,
        names="Decision",
        values="Count",
        title="Moderation Decisions"
    )

    st.plotly_chart(fig, use_container_width=True)

else:
    st.info("No moderation history found.")