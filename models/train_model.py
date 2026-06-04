import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestRegressor
import joblib

df = pd.read_csv("data/employee_data.csv")

X = df[
    [
        "experience",
        "projects_completed",
        "attendance",
        "training_hours"
    ]
]

y = df["performance_score"]

X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)

model = RandomForestRegressor()

model.fit(X_train, y_train)

joblib.dump(model, "models/model.pkl")

print("Model Saved")