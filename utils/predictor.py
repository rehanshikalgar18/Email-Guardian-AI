import joblib

# Load saved files
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")


def predict_email(text):

    text_vector = vectorizer.transform([text])

    prediction = model.predict(text_vector)[0]

    confidence = max(
        model.predict_proba(text_vector)[0]
    )

    return prediction, confidence