# Lifestyle & Health Risk Prediction Chatbot

An interactive Streamlit app that predicts an individual's overall health risk from lifestyle factors. It features a professional dashboard UI, a synchronized BMI calculator, a chat-style experience with sidebar history, and an ML model trained on a synthetic dataset.

## Features
- Modern neutral-dark theme with teal accents for readability
- Chat-style interface with sidebar conversation history
- BMI calculator synchronized with the main form inputs
- Weight increments of 0.5 kg, height increments of 1 cm
- Random Forest classifier trained on lifestyle/health data

## Repository Contents
- `health_risk_model.py` — Train and save the ML model and encoders
- `health_risk_app.py` — Streamlit application (BMI calculator + predictions)
- `health_risk_rf_model.pkl` — Trained model artifact
- `feature_encoders.pkl` — Encoders for categorical features
- `label_encoder_y.pkl` — Encoder for target labels

## Prerequisites
Install dependencies (choose one):
```bash
pip install streamlit pandas scikit-learn joblib numpy
# or
pip install -r requirements.txt
```

## Dataset
Default path used in `health_risk_model.py`:
```
c:\Users\Harshavardhan\Downloads\Lifestyle_and_Health_Risk_Prediction_Synthetic_Dataset (1).csv
```
If your dataset is elsewhere, update `csv_path` in `health_risk_model.py`.

Expected columns (example):
`age, weight, height, exercise, sleep, sugar_intake, smoking, alcohol, married, profession, bmi, health_risk`

## Train the Model
From the project directory:
```bash
cd "C:\Users\Harshavardhan\OneDrive\Desktop\ML1"
python health_risk_model.py
```
This prints accuracy and creates:
- `health_risk_rf_model.pkl`
- `feature_encoders.pkl`
- `label_encoder_y.pkl`

## Run the App
```bash
cd "C:\Users\Harshavardhan\OneDrive\Desktop\ML1"
streamlit run health_risk_app.py
```
Open the local URL shown in the terminal (e.g., `http://localhost:8501`).

## How to Use
1. In the BMI calculator, enter weight (kg, step 0.5) and height (cm, step 1) and click "Calculate BMI 🩺".
2. BMI and entered weight/height automatically prefill the main form.
3. Fill the remaining fields and click "Submit & Predict 🩺".
4. View the prediction and guidance; previous chats appear in the sidebar.

## Customization
- Theme/colors: edit `dashboard_css` inside `health_risk_app.py`.
- Model tuning: update `RandomForestClassifier` params in `health_risk_model.py`.
- Inputs/logic: modify the Streamlit form or add visualizations.

## Troubleshooting
- Missing modules: `pip install streamlit pandas scikit-learn joblib numpy`
- Model not found: run `python health_risk_model.py`
- Port conflict: `streamlit run health_risk_app.py --server.port 8502`
- CSV mismatch: ensure your dataset columns match the expected schema.

## License
For educational/demo use.
