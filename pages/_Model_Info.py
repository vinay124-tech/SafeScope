import streamlit as st
import pandas as pd

st.set_page_config(
    page_title="Model Information",
    page_icon="🤖",
    layout="wide"
)

st.title("🤖 Model Information")

st.markdown("## Model")

st.write("**Architecture:** DistilBERT")

st.write("**Framework:** Hugging Face Transformers")

st.write("**Task:** Multi-label Text Classification")

st.write("**Training Dataset:** Jigsaw Toxic Comment Classification")

st.write("**Epochs:** 3")

st.write("**Tokenizer:** distilbert-base-uncased")

st.divider()

st.markdown("## Categories")

labels = pd.DataFrame(
    {
        "Category": [
            "Toxicity",
            "Severe Toxicity",
            "Obscene",
            "Threats",
            "Hate Speech",
            "Harassment",
        ]
    }
)

st.dataframe(labels, hide_index=True, use_container_width=True)

st.divider()

st.markdown("## Validation Metrics")

metrics = pd.DataFrame(
    {
        "Metric": [
            "F1 Micro",
            "F1 Macro",
            "Epochs",
        ],
        "Value": [
            "0.80",
            "0.56",
            "3",
        ],
    }
)

st.dataframe(metrics, hide_index=True, use_container_width=True)

st.info(
    "The model predicts multiple moderation categories simultaneously "
    "using sigmoid activation over six labels."
)