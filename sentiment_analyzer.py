from transformers import pipeline

# Load sentiment analysis pipeline
sentiment_pipeline = pipeline("sentiment-analysis")

# Input text
text = input("Enter text to analyze sentiment: ")

# Run prediction
result = sentiment_pipeline(text)[0]

# Output result
label = result['label']
score = result['score']

# Normalize label
if label == "POSITIVE":
    sentiment = "Positive"
elif label == "NEGATIVE":
    sentiment = "Negative"
else:
    sentiment = "Neutral"

print(f"Sentiment: {sentiment} ({score:.2f} confidence)")