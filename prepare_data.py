import pandas as pd
from sklearn.model_selection import train_test_split
import os

LABELS = [
    "toxic",
    "severe_toxic",
    "obscene",
    "threat",
    "identity_hate",
    "insult"
]

df = pd.read_csv("data/raw/train.csv")

df = df.rename(columns={
    "comment_text": "text",
    "identity_hate": "hate_speech",
    "toxic": "toxicity",
    "severe_toxic": "severe_toxicity",
    "threat": "threats"
})

df["harassment"] = df["insult"]
df["spam"] = 0

columns = [
    "text",
    "toxicity",
    "severe_toxicity",
    "obscene",
    "threats",
    "hate_speech",
    "harassment",
    "spam"
]

df = df[columns]

train, temp = train_test_split(
    df,
    test_size=0.2,
    random_state=42
)

val, test = train_test_split(
    temp,
    test_size=0.5,
    random_state=42
)

os.makedirs("data/processed", exist_ok=True)

train.to_csv("data/processed/train.csv", index=False)
val.to_csv("data/processed/val.csv", index=False)
test.to_csv("data/processed/test.csv", index=False)

print("Train:", train.shape)
print("Validation:", val.shape)
print("Test:", test.shape)