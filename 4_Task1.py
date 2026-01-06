from transformers import pipeline

sent = pipeline("sentiment-analysis")
print(sent("I love AI!"))