# Carbon-Footprint-Predictor

An interactive Machine Learning web application that estimates a user's carbon footprint based on lifestyle and transportation habits, provides explainability using SHAP, and suggests personalized sustainability improvements.

---

## Demo

https://personal-carbon-footprint-predictor.streamlit.app/

---

##  Features

* **Carbon Footprint Prediction**

  * Predicts CO₂ emissions (kg CO₂e) using ML models

* **Multiple ML Models**

  * Ridge Regression
  * Random Forest
  * XGBoost

* **Interactive Dashboard (Streamlit)**

  * Clean and responsive UI
  * Real-time predictions

* **Explainability (SHAP)**

  * Feature contribution visualization
  * Top factors affecting emissions

* **Gauge Visualization**

  * Speedometer-style CO₂ level indicator

* **Environmental Impact**

  * Converts emissions into **“Trees Needed” equivalent**

* **Personalized Suggestions**

  * Smart recommendations based on user behavior

---

## Machine Learning Pipeline

* Data preprocessing:

  * Label Encoding (Diet Type)
  * StandardScaler
* Train-test split: 70/15/15 (Stratified)
* Models trained:

  * Ridge Regression
  * Random Forest Regressor
  * XGBoost Regressor
* Evaluation:

  * RMSE, R² Score
  * Residual analysis

---

## Project Structure

```
carbon-footprint-app/
│── app.py                # Streamlit UI
│── predict.py            # Prediction logic
│── explain.py            # SHAP explainability
│── model.py              # Model loading
│── utils.py              # Helper functions
│── models/
│     ├── ridge.pkl
│     ├── rf.pkl
│     ├── xgb.pkl
│     ├── scaler.pkl
│     ├── label_encoder.pkl
│     ├── X_sample.pkl
```

---

## Installation & Setup

### 1️. Clone the repository

```
git clone https://github.com/your-username/carbon-footprint-app.git
cd carbon-footprint-app
```

### 2️. Create virtual environment (recommended)

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3️. Install dependencies

```
pip install -r requirements.txt
```

### 4️. Run the app

```
streamlit run app.py
```

---

## Requirements

* Python 3.11
* Streamlit
* Scikit-learn
* XGBoost
* SHAP
* Plotly
* Pandas
* NumPy

