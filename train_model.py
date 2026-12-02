import pandas as pd
import joblib

from sklearn.model_selection import train_test_split
from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder
from sklearn.impute import SimpleImputer
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# 1. Load dataset
df = pd.read_csv("data/zomato_cleaned.csv")

# 2. Select features and target
features = [
    "distance_km",
    "Delivery_person_Age",
    "Delivery_person_Ratings",
    "multiple_deliveries",
    "Vehicle_condition",
    "Weather_conditions",
    "Road_traffic_density",
    "Type_of_order",
    "Type_of_vehicle",
    "Festival",
    "City"
]

target = "Time_taken (min)"

X = df[features]
y = df[target]

# 3. Separate numeric and categorical features
numeric_features = [
    "distance_km",
    "Delivery_person_Age",
    "Delivery_person_Ratings",
    "multiple_deliveries",
    "Vehicle_condition"
]

categorical_features = [
    "Weather_conditions",
    "Road_traffic_density",
    "Type_of_order",
    "Type_of_vehicle",
    "Festival",
    "City"
]

# 4. Preprocess numeric data
numeric_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="median"))
])

# 5. Preprocess categorical data
categorical_transformer = Pipeline(steps=[
    ("imputer", SimpleImputer(strategy="most_frequent")),
    ("encoder", OneHotEncoder(handle_unknown="ignore"))
])

# 6. Combine preprocessing
preprocessor = ColumnTransformer(transformers=[
    ("num", numeric_transformer, numeric_features),
    ("cat", categorical_transformer, categorical_features)
])

# 7. Build model pipeline
model = Pipeline(steps=[
    ("preprocessor", preprocessor),
    ("regressor", RandomForestRegressor(
        n_estimators=100,
        random_state=42,
        n_jobs=-1
    ))
])

# 8. Split dataset
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

# 9. Train model
print("Training model...")
model.fit(X_train, y_train)

# 10. Evaluate model
predictions = model.predict(X_test)

mae = mean_absolute_error(y_test, predictions)
r2 = r2_score(y_test, predictions)

print("\nMODEL EVALUATION")
print(f"Mean Absolute Error: {mae:.2f} minutes")
print(f"R2 Score: {r2:.4f}")

# 11. Save model
joblib.dump(model, "delivery_model.pkl", compress=9)
print("\nModel trained and saved successfully!")