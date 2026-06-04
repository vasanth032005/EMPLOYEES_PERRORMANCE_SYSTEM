import joblib

model = joblib.load("models/model.pkl")

prediction = model.predict(
    [[5, 10, 95, 20]]
)

print(
    "Predicted Performance:",
    prediction[0]
)