from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression

vectorizer = TfidfVectorizer()
model = LogisticRegression()

# Example dummy data
texts = ["This is real news", "Fake shocking news!!!"]
labels = [1, 0]

X = vectorizer.fit_transform(texts)
model.fit(X, labels)

def detect_fake_news(text):
    X_test = vectorizer.transform([text])
    pred = model.predict(X_test)
    return "Real News" if pred[0] == 1 else "Fake News"