import joblib

# model = joblib.load("fake_news_model.pkl")
# vectorizer = joblib.load("vectorizer.pkl")
model = joblib.load(r"C:\Users\sandh\Desktop\Fake news detection\fake_news_model.pkl")
vectorizer = joblib.load(r"C:\Users\sandh\Desktop\Fake news detection\vectorizer.pkl")

def predict_news(news_text):
    vect = vectorizer.transform([news_text])
    prediction = model.predict(vect)[0]

    if prediction == 1:
        return "Real News"
    else:
        return "Fake News"


# Test input
news = input("Enter news text: ")
print(predict_news(news))