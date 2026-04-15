import joblib

# Load everything once
ridge = joblib.load("models/ridge.pkl")
rf    = joblib.load("models/rf.pkl")
xgb   = joblib.load("models/xgb.pkl")

scaler = joblib.load("models/scaler.pkl")
le     = joblib.load("models/label_encoder.pkl")

# SHAP background
X_sample = joblib.load("models/X_sample.pkl")