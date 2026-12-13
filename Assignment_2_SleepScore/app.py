from pathlib import Path
import pandas as pd
from Preprocessing import preprocess
from sleep_score import calculate_sleep_score, categorize_sleep, wellbeing_interpretation
from DataAnalysis import analyze

BASE = Path(__file__).resolve().parent

def main():
    path = BASE / "Data" / "Sleep_health_and_lifestyle_dataset.csv"
    if not path.exists():
        raise SystemExit(f"Place the input dataset at {path}")
    sleep_data = preprocess(pd.read_csv(path))
    sleep_data["Sleep Score"] = sleep_data.apply(calculate_sleep_score, axis=1)
    sleep_data["Sleep Category"] = sleep_data["Sleep Score"].apply(categorize_sleep)
    sleep_data["Wellbeing Interpretation"] = sleep_data.apply(wellbeing_interpretation, axis=1)
    analyze(sleep_data, BASE / "outputs")
    sleep_data.to_csv(BASE / "outputs" / "Sleep_Score_Analysis_Results.csv", index=False)

if __name__ == "__main__":
    main()
