import shap
from model import ridge, rf, xgb, X_sample

# Preload explainers (IMPORTANT)
ridge_explainer = shap.LinearExplainer(ridge, X_sample)
rf_explainer    = shap.TreeExplainer(rf)
xgb_explainer   = shap.TreeExplainer(xgb)

FEATURE_COLS = [
    'Personal_Vehicle_Km', 'Public_Vehicle_Km', 'Plane_Journey_Count',
    'Train_Journey_Count', 'Electricity_Kwh', 'Water_Usage_Liters',
    'Diet_Type', 'Waste_Kg'
]

def get_shap_values(model_name, scaled_input):
    if model_name == "Ridge":
        sv   = ridge_explainer.shap_values(scaled_input)[0]
        base = ridge_explainer.expected_value

    elif model_name == "Random Forest":
        sv   = rf_explainer.shap_values(scaled_input)[0]
        base = rf_explainer.expected_value

    else:
        sv   = xgb_explainer.shap_values(scaled_input)[0]
        base = xgb_explainer.expected_value

    return sv, base