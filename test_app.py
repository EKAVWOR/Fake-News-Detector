import pickle

# Load vectorizer and model
with open("vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)

with open("fake_news_model.pkl", "rb") as f:
    model = pickle.load(f)

def normalize_prediction(raw_pred):
    if isinstance(raw_pred, str):
        return raw_pred
    return "FAKE" if raw_pred == 1 else "REAL"

# Test with sample text
test_text = "This is a real news article about politics."
X = vectorizer.transform([test_text])
raw_pred = model.predict(X)[0]
prediction = normalize_prediction(raw_pred)

print(f"Prediction: {prediction}")

if hasattr(model, "predict_proba"):
    proba = model.predict_proba(X)[0]
    real_prob = round(proba[0] * 100, 2)
    fake_prob = round(proba[1] * 100, 2)
    print(f"Probability REAL: {real_prob}% | FAKE: {fake_prob}%")
else:
    print("Model does not support predict_proba")
