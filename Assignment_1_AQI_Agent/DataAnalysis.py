"""Run original AQI test cases and save analysis outputs."""
from pathlib import Path
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from aqi_agent import calculate_aqi, reflex_agent, predict_aqi

output_dir = Path(__file__).resolve().parent / "outputs"
output_dir.mkdir(exist_ok=True)

# Input pollutant concentrations

pollutants = {
    "PM2.5": 75,
    "PM10": 150,
    "NO2": 60,
    "SO2": 30,
    "CO": 1.5,
    "O3": 80
}

temperature = 30
air_density = 1.2

current_aqi, sub_indices = calculate_aqi(pollutants)

# Test cases for different air quality conditions

test_cases = {
    "Good": [15, 25, 20, 20, 0.5, 25],
    "Satisfactory": [45, 75, 60, 60, 1.5, 75],
    "Moderately Polluted": [75, 150, 100, 100, 5, 120],
    "Poor": [105, 300, 200, 400, 12, 180],
    "Very Poor": [180, 400, 350, 1000, 25, 400],
    "Severe": [350, 500, 450, 1800, 40, 800]
}

pollutant_names = ["PM2.5", "PM10", "NO2", "SO2", "CO", "O3"]

results = []

for expected_category, values in test_cases.items():

    test_pollutants = dict(zip(pollutant_names, values))

    aqi, indices = calculate_aqi(test_pollutants)

    category, action = reflex_agent(aqi)

    predicted = predict_aqi(aqi, 30, 1.2)

    results.append({
        "Expected Category": expected_category,
        "Current AQI": aqi,
        "Actual Category": category,
        "Predicted AQI": predicted,
        "Test Result": "PASS" if category == expected_category else "FAIL"
    })

results_df = pd.DataFrame(results)

print(results_df.to_string(index=False))
results_df.to_csv(output_dir / "test_results.csv", index=False)

# Graph 1: Individual pollutant AQI

plt.figure(figsize=(9, 5))

plt.bar(
    sub_indices.keys(),
    sub_indices.values(),
    color="skyblue",
    edgecolor="black"
)

plt.axhline(
    y=current_aqi,
    color="red",
    linestyle="--",
    label=f"Overall AQI = {current_aqi}"
)

plt.xlabel("Pollutants")
plt.ylabel("AQI Sub-index")
plt.title("Individual Pollutant AQI Analysis")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "pollutant_aqi.png", dpi=150)
plt.close()

# Graph 2: Current AQI vs predicted AQI

plt.figure(figsize=(12, 5))

x = np.arange(len(results_df))
width = 0.35

plt.bar(
    x - width/2,
    results_df["Current AQI"],
    width,
    label="Current AQI",
    color="steelblue"
)

plt.bar(
    x + width/2,
    results_df["Predicted AQI"],
    width,
    label="Predicted AQI",
    color="orange"
)

plt.xticks(
    x,
    results_df["Expected Category"],
    rotation=20
)

plt.xlabel("Air Quality Category")
plt.ylabel("AQI Value")
plt.title("Current AQI vs Predicted Tomorrow's AQI")
plt.legend()
plt.grid(axis="y", alpha=0.3)
plt.tight_layout()
plt.savefig(output_dir / "current_vs_predicted_aqi.png", dpi=150)
plt.close()
