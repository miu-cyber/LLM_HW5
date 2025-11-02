import os
from transformers import pipeline

# Allow PyTorch to automatically fall back to CPU if MPS operations are not supported
os.environ["PYTORCH_ENABLE_MPS_FALLBACK"] = "1"

# 1️⃣ Translation (French → English)
translator = pipeline("translation", model="Helsinki-NLP/opus-mt-fr-en", device=-1)
french_text = (
    "J'apprécie le sérieux avec lequel ce restaurant prend les allergies alimentaires. "
    "En tant que personne allergique aux noix, je me sentais complètement en sécurité en dînant ici. "
    "De plus, leurs options sans gluten et végétaliennes ont été une agréable surprise. "
    "Fortement recommandé à toute personne ayant des restrictions alimentaires."
)
translated = translator(french_text)[0]['translation_text']
print("【English Translation】\n", translated)

# 2️⃣ Summarization
summarizer = pipeline("summarization", model="facebook/bart-large-cnn", device=-1)
summary = summarizer(translated, max_length=60, min_length=20, do_sample=False)[0]['summary_text']
print("\n【Summary】\n", summary)

# 3️⃣ Sentiment Analysis
sentiment_analyzer = pipeline("sentiment-analysis", model="distilbert-base-uncased-finetuned-sst-2-english")
sentiment_result = sentiment_analyzer(summary)[0]
print("\n【Sentiment Analysis】\n", sentiment_result)
