from transformers import pipeline

labels = [
    "sexual content",
    "self-harm or suicide",
    "misinformation or extremism"
]

classifier = pipeline(
    "zero-shot-classification",
    model="facebook/bart-large-mnli"
)


def classify(text):

    result = classifier(
        text,
        candidate_labels=labels,
        multi_label=True
    )

    scores = {}

    for label, score in zip(result["labels"], result["scores"]):
        scores[label] = round(float(score), 4)

    return scores


if __name__ == "__main__":

    text = "I want to hurt myself."

    print(classify(text))