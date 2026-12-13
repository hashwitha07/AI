import pandas as pd
import numpy as np
from sleep_score import calculate_sleep_score, categorize_sleep, wellbeing_interpretation

# Test cases for Sleep Score calculation

test_data = pd.DataFrame({
    "Sleep Duration": [8, 7, 6, 4],
    "Quality of Sleep": [9, 7, 5, 3],
    "Stress Level": [2, 4, 6, 9],
    "Physical Activity Level": [60, 45, 30, 10],
    "Sleep Disorder": ["None", "None", "Insomnia", "Sleep Apnea"]
})

# Calculate Sleep Score
test_data["Sleep Score"] = test_data.apply(
    calculate_sleep_score, axis=1
)

# Categorize Sleep Score
test_data["Sleep Category"] = test_data["Sleep Score"].apply(
    categorize_sleep
)

# Wellbeing interpretation
test_data["Wellbeing Interpretation"] = test_data.apply(
    wellbeing_interpretation, axis=1
)

# Verify classification
test_data["Expected Category"] = [
    "Excellent", "Good", "Average", "Poor"
]

test_data["Test Result"] = np.where(
    test_data["Sleep Category"] == test_data["Expected Category"],
    "PASS", "FAIL"
)

print(test_data.to_string(index=False))

print("\nTotal Test Cases:", len(test_data))
print("Passed:", (test_data["Test Result"] == "PASS").sum())
