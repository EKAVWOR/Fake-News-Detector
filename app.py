# import pickle

# from flask import Flask, render_template, request

# # Load vectorizer and model
# try:
#     with open("vectorizer.pkl", "rb") as f:
#         vectorizer = pickle.load(f)
#     with open("fake_news_model.pkl", "rb") as f:
#         model = pickle.load(f)
# except FileNotFoundError:
#     raise FileNotFoundError("Model files not found. Please run fake_news_model.py to train the model first.")
# except Exception as e:
#     raise Exception(f"Error loading model files: {e}")

# app = Flask(__name__)


# def normalize_prediction(raw_pred):
#     """
#     Convert model output to 'FAKE' / 'REAL' string.
#     Works if your labels are:
#     - strings: 'FAKE' / 'REAL'
#     - numbers: 0 / 1  (0=REAL, 1=FAKE, adjust if needed)
#     """
#     if isinstance(raw_pred, str):
#         return raw_pred

#     # numeric label
#     return "FAKE" if raw_pred == 1 else "REAL"


# @app.route("/", methods=["GET", "POST"])
# def index():
#     prediction = None
#     probability = None
#     input_text = ""
#     error = None

#     if request.method == "POST":
#         input_text = request.form.get("news_text", "").strip()

#         if not input_text:
#             error = "Please paste some news text."
#         else:
#             try:
#                 X = vectorizer.transform([input_text])
#                 raw_pred = model.predict(X)[0]
#                 prediction = normalize_prediction(raw_pred)

#                 # Show probabilities for both classes if model supports it
#                 if hasattr(model, "predict_proba"):
#                     proba = model.predict_proba(X)[0]
#                     # Assuming proba[0] is REAL, proba[1] is FAKE
#                     real_prob = round(proba[0] * 100, 2)
#                     fake_prob = round(proba[1] * 100, 2)
#                 else:
#                     real_prob = None
#                     fake_prob = None

#             except Exception as e:
#                 error = f"Error while making prediction: {e}"

#     return render_template(
#         "index.html",
#         prediction=prediction,
#         real_prob=real_prob,
#         fake_prob=fake_prob,
#         input_text=input_text,
#         error=error,
#     )


# if __name__ == "__main__":
#     app.run(debug=True)

import os
import pickle
from flask import Flask, render_template, request

# Paths to pickles relative to this file
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
VECTORIZER_PATH = os.path.join(BASE_DIR, "vectorizer.pkl")
MODEL_PATH = os.path.join(BASE_DIR, "fake_news_model.pkl")

# Load vectorizer and model
with open(VECTORIZER_PATH, "rb") as f:
    vectorizer = pickle.load(f)

with open(MODEL_PATH, "rb") as f:
    model = pickle.load(f)

app = Flask(__name__)


def normalize_prediction(raw_pred):
    """
    Convert model output into 'FAKE' or 'REAL'.
    Adjust this mapping to match your labels.
    """
    if isinstance(raw_pred, str):
        return raw_pred.upper()

    # numeric labels: assume 0 = REAL, 1 = FAKE
    try:
        raw_int = int(raw_pred)
    except Exception:
        return str(raw_pred)
    return "FAKE" if raw_int == 1 else "REAL"


@app.route("/", methods=["GET", "POST"])
def index():
    prediction = None
    fake_prob = None       # <-- defined for all code paths
    real_prob = None       # <-- defined for all code paths
    input_text = ""
    error = None

    if request.method == "POST":
        input_text = request.form.get("news_text", "").strip()

        if not input_text:
            error = "Please enter some news text."
        else:
            try:
                X = vectorizer.transform([input_text])
                raw_pred = model.predict(X)[0]
                prediction = normalize_prediction(raw_pred)

                # Only try probabilities if the model supports it
                if hasattr(model, "predict_proba"):
                    proba = model.predict_proba(X)[0]
                    classes = list(model.classes_)

                    # Support string labels 'FAKE' / 'REAL'
                    if isinstance(classes[0], str):
                        upper = [c.upper() for c in classes]
                        idx_fake = upper.index("FAKE")
                        idx_real = upper.index("REAL")
                    else:
                        # numeric: assume 0 = REAL, 1 = FAKE
                        idx_fake = classes.index(1)
                        idx_real = classes.index(0)

                    fake_prob = round(proba[idx_fake] * 100, 2)
                    real_prob = round(proba[idx_real] * 100, 2)

            except Exception as e:
                error = f"Error while making prediction: {e}"

    return render_template(
        "index.html",
        prediction=prediction,
        fake_prob=fake_prob,
        real_prob=real_prob,
        input_text=input_text,
        error=error,
    )


if __name__ == "__main__":
    app.run(debug=True)