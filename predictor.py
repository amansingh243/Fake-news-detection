# import joblib

# model = joblib.load(r"C:\Users\sandh\Desktop\Fake news detection\models\fake_news_model.pkl")
# vectorizer = joblib.load(r"C:\Users\sandh\Desktop\Fake news detection\models\vectorizer.pkl")


# def predict_news(text):

#     vect = vectorizer.transform([text])
#     prediction = model.predict(vect)[0]
#     proba = model.predict_proba(vect)[0]

#     confidence = max(proba) * 100

#     label = "Real News" if prediction == 1 else "Fake News"

#     return label, confidence
import joblib
import os

# Get current project directory
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

MODEL_PATH = os.path.join(BASE_DIR, "models", "fake_news_model.pkl")
VECTORIZER_PATH = os.path.join(BASE_DIR, "models", "vectorizer.pkl")

model = joblib.load(MODEL_PATH)
vectorizer = joblib.load(VECTORIZER_PATH)


def predict_news(text):

    vect = vectorizer.transform([text])

    prediction = model.predict(vect)[0]
    proba = model.predict_proba(vect)[0]

    fake_prob = proba[0] * 100
    real_prob = proba[1] * 100

    confidence = max(fake_prob, real_prob)

    label = "Real News" if prediction == 1 else "Fake News"

    return label, confidence, fake_prob, real_prob