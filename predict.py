import numpy as np
from model import scaler, le, ridge, rf, xgb

def predict_output(inputs, model_name):
    diet_enc = le.transform([inputs["diet"]])[0]

    raw = np.array([[inputs["vehicle"], inputs["public"], inputs["plane"],
                     inputs["train"], inputs["elec"], inputs["water"],
                     diet_enc, inputs["waste"]]])

    scaled = scaler.transform(raw)

    if model_name == "Ridge":
        return ridge.predict(scaled)[0], scaled
    elif model_name == "Random Forest":
        return rf.predict(scaled)[0], scaled
    else:
        return xgb.predict(scaled)[0], scaled
    