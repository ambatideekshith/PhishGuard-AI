import joblib


def extract_features(url):

    return [
        len(url),
        url.count("."),
        url.count("-"),
        url.count("@"),
        int("login" in url),
        int("verify" in url),
        int("update" in url)
    ]


def predict_url(url):

    model = joblib.load(
        "models/phishing_model.pkl"
    )

    prediction = model.predict(
        [extract_features(url)]
    )


    if prediction[0] == 1:
        return "PHISHING"

    return "SAFE"
