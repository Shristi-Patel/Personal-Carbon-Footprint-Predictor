"""
load_to_sql.py

Loads the Carbon Footprint Predictor dataset into a normalized SQLite
database and runs a few analytical queries against it.

Schema:
    diet_types(diet_id INTEGER PK, diet_name TEXT)
    footprint_records(
        record_id INTEGER PK,
        personal_vehicle_km REAL,
        public_vehicle_km REAL,
        plane_journey_count INTEGER,
        train_journey_count INTEGER,
        electricity_kwh REAL,
        water_usage_liters REAL,
        waste_kg REAL,
        carbon_footprint_kg REAL,
        diet_id INTEGER REFERENCES diet_types(diet_id)
    )

Run:
    python load_to_sql.py
"""

import sqlite3
import pandas as pd

CSV_PATH = "Carbon FootPrint - Regression .csv"
DB_PATH = "carbon_footprint.db"


def build_database():
    df = pd.read_csv(CSV_PATH)

    # Normalize Diet_Type into its own lookup table so records reference it
    # by foreign key instead of repeating the string on every row.
    diet_types = (
        df["Diet_Type"]
        .drop_duplicates()
        .reset_index(drop=True)
        .to_frame(name="diet_name")
    )
    diet_types.index += 1
    diet_types.index.name = "diet_id"

    diet_name_to_id = {name: idx for idx, name in diet_types["diet_name"].items()}
    df["diet_id"] = df["Diet_Type"].map(diet_name_to_id)

    records = df.rename(
        columns={
            "Personal_Vehicle_Km": "personal_vehicle_km",
            "Public_Vehicle_Km": "public_vehicle_km",
            "Plane_Journey_Count": "plane_journey_count",
            "Train_Journey_Count": "train_journey_count",
            "Electricity_Kwh": "electricity_kwh",
            "Water_Usage_Liters": "water_usage_liters",
            "Waste_Kg": "waste_kg",
            "Carbon_Footprint_Kg": "carbon_footprint_kg",
        }
    ).drop(columns=["Diet_Type"])
    records.index += 1
    records.index.name = "record_id"

    conn = sqlite3.connect(DB_PATH)
    diet_types.to_sql("diet_types", conn, if_exists="replace")
    records.to_sql("footprint_records", conn, if_exists="replace")
    conn.commit()
    return conn


def run_queries(conn):
    cur = conn.cursor()

    print("\n1) FILTER — high flyers with an above-average footprint")
    cur.execute(
        """
        SELECT record_id, plane_journey_count, carbon_footprint_kg
        FROM footprint_records
        WHERE plane_journey_count >= 5
          AND carbon_footprint_kg > (SELECT AVG(carbon_footprint_kg) FROM footprint_records)
        ORDER BY carbon_footprint_kg DESC
        LIMIT 5;
        """
    )
    for row in cur.fetchall():
        print(row)

    print("\n2) AGGREGATE — average footprint and record count per diet type")
    cur.execute(
        """
        SELECT d.diet_name,
               COUNT(*) AS n_records,
               ROUND(AVG(r.carbon_footprint_kg), 2) AS avg_footprint_kg
        FROM footprint_records r
        JOIN diet_types d ON r.diet_id = d.diet_id
        GROUP BY d.diet_name
        ORDER BY avg_footprint_kg DESC;
        """
    )
    for row in cur.fetchall():
        print(row)

    print("\n3) JOIN — top 5 highest-footprint records with their diet type")
    cur.execute(
        """
        SELECT r.record_id, d.diet_name, r.electricity_kwh, r.carbon_footprint_kg
        FROM footprint_records r
        JOIN diet_types d ON r.diet_id = d.diet_id
        ORDER BY r.carbon_footprint_kg DESC
        LIMIT 5;
        """
    )
    for row in cur.fetchall():
        print(row)


if __name__ == "__main__":
    connection = build_database()
    run_queries(connection)
    connection.close()
    print(f"\nDatabase written to {DB_PATH}")
