from pathlib import Path

import torch
from transformers import AutoModelForSequenceClassification, AutoTokenizer

from src.scoring import calculate

BASE_DIR = Path(__file__).resolve().parent
MODEL_DIR = BASE_DIR / "safescope-distilbert"

LABELS = [
    "toxicity",
    "severe_toxicity",
    "obscene",
    "threats",
    "hate_speech",
    "harassment",
]

tokenizer = AutoTokenizer.from_pretrained(MODEL_DIR)
model = AutoModelForSequenceClassification.from_pretrained(MODEL_DIR)

model.eval()


def classify(text: str):

    encoded = tokenizer(
        text,
        return_tensors="pt",
        truncation=True,
        max_length=256,
    )

    with torch.no_grad():
        logits = model(**encoded).logits

    probabilities = torch.sigmoid(logits)[0].tolist()

    scores = {
        label: round(score, 4)
        for label, score in zip(LABELS, probabilities)
    }

    result = calculate(scores)

    result["scores"] = scores

    return result


if __name__ == "__main__":

    examples = [
        "Have a nice day!",
        "You are an idiot.",
        "I will kill you.",
        "Congratulations on your promotion!"
    ]

    for text in examples:

        print("\n" + "=" * 60)
        print(text)
        print(classify(text))