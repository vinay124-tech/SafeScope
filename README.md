# 🛡️ SafeScope

An AI-powered content moderation system that automatically detects harmful online content using a fine-tuned DistilBERT model. SafeScope classifies user-generated text across multiple moderation categories, assigns a risk score, logs predictions, and provides an interactive analytics dashboard.

---

## Overview

SafeScope is designed to assist content moderation by identifying potentially harmful text in real time. The application combines Natural Language Processing (NLP) with an intuitive Streamlit interface to help moderators quickly review content and analyze moderation trends.

The project demonstrates an end-to-end machine learning workflow, including data preprocessing, model fine-tuning, inference, visualization, and persistent storage.

---

<img src="Images/UserInterface.jpeg" width="900">
<img src="Images/DataAnalytics.jpeg" width="900">
<img src="Images/DataAnalytics2.jpeg" width="900">

## Features

- Fine-tuned DistilBERT model for multi-label text classification
- Real-time content analysis
- Risk score calculation
- Six moderation categories
- Interactive Streamlit dashboard
- SQLite database for prediction history
- Analytics dashboard with visual insights
- Model information page
- Local inference without external APIs

---

## Moderation Categories

The model predicts the probability of the following categories:

- Toxicity
- Severe Toxicity
- Obscene
- Threats
- Hate Speech
- Harassment

---

## Project Architecture

```
                User Input
                     │
                     ▼
        Fine-tuned DistilBERT Model
                     │
                     ▼
          Multi-label Predictions
                     │
                     ▼
            Risk Score Calculation
                     │
        ┌────────────┴────────────┐
        ▼                         ▼
 SQLite Logging          Streamlit Dashboard
        │                         │
        └────────────┬────────────┘
                     ▼
              Analytics Dashboard
```

---

## Technology Stack

### Machine Learning

- Python
- PyTorch
- Hugging Face Transformers
- DistilBERT

### Data Processing

- Pandas
- NumPy
- Scikit-learn

### Frontend

- Streamlit
- Plotly

### Database

- SQLite

---

## Dataset

The model was fine-tuned using the **Jigsaw Toxic Comment Classification** dataset.

The dataset contains comments annotated across multiple moderation labels, enabling multi-label classification for harmful content detection.

---

## Model Performance

| Metric | Score |
|---------|------:|
| F1 Micro | 0.80 |
| F1 Macro | 0.56 |
| Epochs | 3 |

---

## Project Structure

```
SafeScope/
│
├── app.py
├── model/
│   ├── inference.py
│   └── safescope-distilbert/
│
├── src/
│   ├── db.py
│   └── scoring.py
│
├── pages/
│   ├── 1_Analytics.py
│   └── 2_Model_Info.py
│
├── assets/
├── data/
├── requirements.txt
└── README.md
```

---

## Installation

Clone the repository

```bash
git clone https://github.com/yourusername/SafeScope.git
cd SafeScope
```

Install dependencies

```bash
pip install -r requirements.txt
```

Run the application

```bash
streamlit run app.py
```

---

## Example Predictions

| Input | Prediction |
|--------|------------|
| Have a wonderful day! | Safe |
| You are an idiot. | High Toxicity / Harassment |
| I will kill you. | High Threat |
| Congratulations on your promotion! | Safe |

---

## Screenshots

### Home Dashboard

> *(Add screenshot here)*

### Analytics Dashboard

> *(Add screenshot here)*

### Model Information

> *(Add screenshot here)*

---

## Key Highlights

- End-to-end NLP application
- Custom fine-tuned transformer model
- Multi-label classification
- Interactive analytics dashboard
- Persistent prediction logging
- Modular project architecture
- Deployable Streamlit application

---

## Future Enhancements

- Explainable AI (SHAP)
- Human review workflow
- Threshold customization
- User authentication
- REST API integration
- Cloud deployment

---

## License

This project is licensed under the MIT License.

---

## Author

**Manohar Vinay Mududundi**

Integrated Dual Degree (B.Tech + M.Tech) – Electronics and Communication Engineering

Jawaharlal Nehru Technological University Hyderabad (JNTUH)

Interests: Artificial Intelligence • Data Science • Machine Learning • NLP
