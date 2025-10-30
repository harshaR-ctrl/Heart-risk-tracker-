import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import joblib

# Load data
csv_path = r"c:\Users\Harshavardhan\Downloads\Lifestyle_and_Health_Risk_Prediction_Synthetic_Dataset (1).csv"
df = pd.read_csv(csv_path)

# Features and target
y = df['health_risk']
X = df.drop(['health_risk'], axis=1)

# Find categorical columns
cat_cols = X.select_dtypes(include=['object']).columns.tolist()

encoders = {}
for col in cat_cols:
    enc = LabelEncoder()
    X[col] = enc.fit_transform(X[col])
    encoders[col] = enc

# Encode y
y_enc = LabelEncoder().fit_transform(y)
joblib.dump(LabelEncoder().fit(y), 'label_encoder_y.pkl')

# Split data
X_train, X_test, y_train, y_test = train_test_split(X, y_enc, test_size=0.2, random_state=42)

# Train model
clf = RandomForestClassifier(n_estimators=100, random_state=42)
clf.fit(X_train, y_train)

# Evaluate
acc = clf.score(X_test, y_test)
print(f"Test accuracy: {acc:.2f}")

# Save model and encoders
joblib.dump(clf, "health_risk_rf_model.pkl")
joblib.dump(encoders, "feature_encoders.pkl")
