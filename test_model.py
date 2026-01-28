import pickle

# Load vectorizer and model
try:
    with open("vectorizer.pkl", "rb") as f:
        vectorizer = pickle.load(f)
    with open("fake_news_model.pkl", "rb") as f:
        model = pickle.load(f)
    print("Model and vectorizer loaded successfully.")
    
    # Test prediction
    test_text = "This is a real news article about politics."
    X = vectorizer.transform([test_text])
    pred = model.predict(X)[0]
    print(f"Prediction for test text: {pred}")
    
    if hasattr(model, "predict_proba"):
        proba = model.predict_proba(X)[0]
        print(f"Probabilities: {proba}")
    else:
        print("Model does not support predict_proba")
        
except Exception as e:
    print(f"Error loading model: {e}")
