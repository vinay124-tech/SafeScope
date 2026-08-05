import streamlit as st
import pandas as pd
import plotly.express as px

from model.inference import classify
from src.db import initialize, save, fetch_recent

st.set_page_config(
    page_title="SafeScope",
    page_icon="🛡️",
    layout="wide",
)

initialize()

st.title("🛡️ SafeScope")
st.caption("AI-powered content moderation system")

text = st.text_area(
    "Content",
    height=180,
    placeholder="Paste or type content here..."
)

if st.button("Analyze", use_container_width=True):

    if not text.strip():
        st.warning("Please enter some content.")
        st.stop()

    result = classify(text)
    save(text, result)

    left, right = st.columns([3, 1])

    with left:

        st.subheader("Category Confidence")

        scores = (
            pd.DataFrame(
                result["scores"].items(),
                columns=["Category", "Confidence"]
            )
            .sort_values("Confidence", ascending=True)
        )

        fig = px.bar(
            scores,
            x="Confidence",
            y="Category",
            orientation="h",
            text="Confidence",
        )

        fig.update_layout(
            height=350,
            showlegend=False,
            margin=dict(l=20, r=20, t=20, b=20),
            xaxis_title=None,
            yaxis_title=None,
        )

        fig.update_traces(texttemplate="%{text:.2f}")

        st.plotly_chart(fig, use_container_width=True)

    with right:

        st.subheader("Summary")

        st.metric(
            "Risk Score",
            f"{result['risk_score']:.2%}"
        )

        st.metric(
            "Top Category",
            result["top_category"].replace("_", " ").title()
        )

        if result["decision"] == "Safe":
            st.success(result["decision"])

        elif result["decision"] == "Needs Human Review":
            st.warning(result["decision"])

        else:
            st.error(result["decision"])

st.divider()

st.subheader("Recent Analyses")

history = fetch_recent()

if history:

    history = pd.DataFrame(
        history,
        columns=[
            "Content",
            "Top Category",
            "Risk",
            "Decision",
            "Time"
        ]
    )

    st.dataframe(
        history,
        hide_index=True,
        use_container_width=True
    )

else:
    st.info("No analyses yet.")