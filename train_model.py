from sklearn.ensemble import RandomForestClassifier
import joblib


data = [

["https://google.com",0],
["https://github.com",0],
["http://verify-login-account.com",1],
["http://update-bank-password.com",1]

]


X=[]
y=[]


for url,label in data:

    features=[
    len(url),
    url.count("."),
    url.count("-"),
    url.count("@"),
    int("login" in url),
    int("verify" in url),
    int("update" in url)
    ]


    X.append(features)
    y.append(label)


model=RandomForestClassifier()

model.fit(X,y)


joblib.dump(
model,
"models/phishing_model.pkl"
)


print("AI Model Created")
