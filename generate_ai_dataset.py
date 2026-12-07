"""
Dataset Generator for Artificial Intelligence Lab (ADS 0613-214)
Project 17: Municipal Water Pipeline Leak Detection & Repair
Student: Shommo Khastagir (ID: 251035026)
Course Instructor: Md. Maruful Islam Maruf
Department of Artificial Intelligence and Data Science, Green University of Bangladesh
"""

import os
import numpy as np
import pandas as pd

np.random.seed(251035026) # Seeded with student ID for exact reproducibility

os.makedirs("data", exist_ok=True)
os.makedirs("figures", exist_ok=True)

# 1. Generate Supervised Learning Dataset: Pipe Burst Risk Prediction (600 instances)
n_samples = 600

# Feature synthesis reflecting realistic urban water hydraulics
inlet_pressure = np.random.normal(loc=4.8, scale=0.8, size=n_samples) # bar (nominally 3.5 - 6.5)
inlet_pressure = np.clip(inlet_pressure, 2.5, 7.0)

pressure_drop = np.random.exponential(scale=0.45, size=n_samples) + 0.15 # bar (high drop indicates leak/rupture)
pressure_drop = np.clip(pressure_drop, 0.1, 2.8)

flow_velocity = np.random.normal(loc=1.8, scale=0.5, size=n_samples) # m/s
flow_velocity = np.clip(flow_velocity, 0.5, 3.8)

pipe_age = np.random.uniform(low=2, high=52, size=n_samples) # years

acoustic_vibration = 25.0 + (pipe_age / 50.0) * 20.0 + (pressure_drop / 2.0) * 35.0 + np.random.normal(0, 6, n_samples)
acoustic_vibration = np.clip(acoustic_vibration, 18.0, 98.0) # dB (acoustic sensors pick up cavitation and rupture sound)

soil_corrosion = np.random.uniform(low=1.0, high=10.0, size=n_samples) # 1.0 (benign sandy soil) to 10.0 (aggressive saline/acidic)

diameter_mm = np.random.choice([150, 200, 250, 300, 400, 500, 600, 800], size=n_samples)

# Ground truth label: 'Burst_Risk' vs 'Normal'
# Physical risk score calculation with balanced calibration
risk_score = (
    0.40 * (pressure_drop / 1.2) +
    0.35 * (acoustic_vibration / 60.0) +
    0.15 * (pipe_age / 35.0) +
    0.10 * (soil_corrosion / 6.0)
)
# Balanced assignment: approx 35% Burst_Risk and 65% Normal
threshold = np.percentile(risk_score, 65)
labels = ["Burst_Risk" if s >= threshold else "Normal" for s in risk_score]

df_telemetry = pd.DataFrame({
    "Inlet_Pressure": np.round(inlet_pressure, 2),
    "Pressure_Drop": np.round(pressure_drop, 3),
    "Flow_Velocity": np.round(flow_velocity, 2),
    "Pipe_Age": np.round(pipe_age, 1),
    "Acoustic_Vibration": np.round(acoustic_vibration, 1),
    "Soil_Corrosion": np.round(soil_corrosion, 1),
    "Pipe_Diameter": diameter_mm,
    "Burst_Risk": labels
})

# Save to CSV
csv_path = "data/water_pipeline_data.csv"
df_telemetry.to_csv(csv_path, index=False)
print(f"Saved CSV dataset to {csv_path} ({len(df_telemetry)} records)")
print("Class distribution:")
print(df_telemetry["Burst_Risk"].value_counts())

# Save to WEKA ARFF format
arff_path = "data/water_pipeline.arff"
with open(arff_path, "w") as f:
    f.write("% WEKA ARFF Dataset for Municipal Water Pipeline Burst Risk Classification\n")
    f.write("% Course: ADS 0613-214 Artificial Intelligence Lab (Fall 2026)\n")
    f.write("% Student: Shommo Khastagir (Roll: 251035026)\n")
    f.write("% Project 17: Water Pipeline Leak Repair\n\n")
    f.write("@relation water_pipeline_burst_risk\n\n")
    f.write("@attribute Inlet_Pressure numeric\n")
    f.write("@attribute Pressure_Drop numeric\n")
    f.write("@attribute Flow_Velocity numeric\n")
    f.write("@attribute Pipe_Age numeric\n")
    f.write("@attribute Acoustic_Vibration numeric\n")
    f.write("@attribute Soil_Corrosion numeric\n")
    f.write("@attribute Pipe_Diameter {150, 200, 250, 300, 400, 500, 600, 800}\n")
    f.write("@attribute Burst_Risk {Normal, Burst_Risk}\n\n")
    f.write("@data\n")
    
    for _, row in df_telemetry.iterrows():
        f.write(f"{row['Inlet_Pressure']},{row['Pressure_Drop']},{row['Flow_Velocity']},{row['Pipe_Age']},{row['Acoustic_Vibration']},{row['Soil_Corrosion']},{row['Pipe_Diameter']},{row['Burst_Risk']}\n")

print(f"Saved WEKA ARFF dataset to {arff_path}")

# 2. Generate Sensor Node Spatial Data for K-Means Clustering (Stage 4)
# 120 Pressure sensor nodes distributed across 4 geographic municipal sectors in Dhaka
n_sensors = 120
sector_centers = [
    (23.750, 90.375, 4.2), # Sector 1: Dhanmondi (Lat, Lon, Baseline Head)
    (23.795, 90.410, 4.9), # Sector 2: Gulshan-Banani
    (23.715, 90.405, 3.8), # Sector 3: Old Dhaka
    (23.810, 90.365, 4.5)  # Sector 4: Mirpur
]

sensor_records = []
for i in range(n_sensors):
    sec_idx = i % 4
    c_lat, c_lon, c_p = sector_centers[sec_idx]
    s_lat = c_lat + np.random.normal(0, 0.012)
    s_lon = c_lon + np.random.normal(0, 0.012)
    mean_p = c_p + np.random.normal(0, 0.25)
    p_var = np.random.exponential(scale=0.18) + 0.05
    sensor_records.append({
        "sensor_id": f"SNS-{i+1:03d}",
        "latitude": round(s_lat, 5),
        "longitude": round(s_lon, 5),
        "mean_pressure_bar": round(mean_p, 2),
        "pressure_variance": round(p_var, 3),
        "nominal_sector": f"Sector_{sec_idx+1}"
    })

sensor_df = pd.DataFrame(sensor_records)
sensor_df.to_csv("data/pipeline_sensor_nodes.csv", index=False)
print(f"Saved 120 pipeline sensor nodes to data/pipeline_sensor_nodes.csv")
print("Dataset generation complete!")
