import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer, TfidfVectorizer
from sklearn.naive_bayes import MultinomialNB
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score

texts = [
    "A great game was over",
    "The election was over",
    "A clean but forgettable game",
    "It was a close election"
]
labels = ['Sport', 'Not sport', 'Sport', 'Not sport']

bow_vectorizer = CountVectorizer()
X_bow = bow_vectorizer.fit_transform(texts)
print("Bag of Words Vocabulary:", bow_vectorizer.get_feature_names_out())
print("Bag of Words Matrix:\n", X_bow.toarray())

tfidf_vectorizer = TfidfVectorizer()
X_tfidf = tfidf_vectorizer.fit_transform(texts)

model_bow = MultinomialNB()
model_bow.fit(X_bow, labels)
model_tfidf = MultinomialNB()
model_tfidf.fit(X_tfidf, labels)

test_text = "A very close game"

test_bow = bow_vectorizer.transform([test_text])
pred_bow = model_bow.predict(test_bow)
print(f"\nBag of Words Prediction: {pred_bow[0]}")
test_tfidf = tfidf_vectorizer.transform([test_text])
pred_tfidf = model_tfidf.predict(test_tfidf)
print(f"TF-IDF Prediction: {pred_tfidf[0]}")