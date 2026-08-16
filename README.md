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

* **SQL Data Querying**

  * Loads the dataset into a normalized SQLite database
  * Filter, aggregate, and join queries for exploratory analysis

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

## SQL Data Layer

`load_to_sql.py` loads the raw CSV into a normalized SQLite database (`carbon_footprint.db`) with two tables:

* `diet_types(diet_id, diet_name)` — lookup table for the diet categories
* `footprint_records(record_id, personal_vehicle_km, public_vehicle_km, plane_journey_count, train_journey_count, electricity_kwh, water_usage_liters, waste_kg, carbon_footprint_kg, diet_id)` — references `diet_types` by foreign key

It then runs three example queries against the database:

1. **Filter** — records with high flight counts and an above-average carbon footprint
2. **Aggregate** — average footprint and record count grouped by diet type
3. **Join** — top 5 highest-footprint records joined against their diet type

Run it with:

```
python load_to_sql.py
```

---

## Project Structure

```
carbon-footprint-app/
│── app.py                # Streamlit UI
│── predict.py            # Prediction logic
│── explain.py            # SHAP explainability
│── model.py               # Model loading
│── utils.py                # Helper functions
│── load_to_sql.py         # Loads data into SQLite and runs example SQL queries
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

### 5️. (Optional) Build the SQLite database and run example queries

```
python load_to_sql.py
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
