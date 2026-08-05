import pandas as pd

jigsaw = pd.read_csv("data/raw/train.csv")

print("Shape:", jigsaw.shape)
print("\nColumns:")
print(jigsaw.columns.tolist())

print("\nFirst 5 rows:")
print(jigsaw.head())

print("\nMissing values:")
print(jigsaw.isnull().sum())

print("\nLabel counts:")
labels = [
    "toxic",
    "severe_toxic",
    "obscene",
    "threat",
    "insult",
    "identity_hate"
]

print(jigsaw[labels].sum())