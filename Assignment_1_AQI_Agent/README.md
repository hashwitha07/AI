# Assignment 1 – AQI Reflex Agent

## Aim
Design and implement a Simple Reflex Agent for Air Quality Index (AQI) calculation and prediction using pollutant concentrations, temperature and air density.

## Methodology
1. Accept sample concentrations of PM2.5, PM10, NO2, SO2, CO and O3.
2. Calculate pollutant sub-indices using breakpoint interpolation (with an approximate severe-category calculation).
3. Select the maximum sub-index as the overall AQI.
4. Apply condition-action rules to classify air quality and provide recommendations.
5. Estimate tomorrow's AQI using the heuristic `0.8 × current AQI + 0.5 × temperature + 20 × air density`, bounded between 0 and 500.
6. Evaluate six sample air quality scenarios and visualize the results.

## Project files
- `aqi_agent.py`: AQI calculation, classification and prediction functions.
- `app.py`: Main program using sample inputs.
- `DataAnalysis.py`: Test cases and graph generation.
- `Data/sample_pollutant_data.csv`: Reference sample inputs (the scripts use hard-coded values).
- `outputs/`: Generated graphs and test results.
- `Assignment_1_AQI_Reflex_Agent.ipynb`: Original Colab notebook.
- `requirements.txt`: Python dependencies.

## How to run
Open a terminal in this assignment folder and run:

```bash
python -m pip install -r requirements.txt
python app.py
python DataAnalysis.py
```

## Results
| Parameter | Value |
|---|---|
| Current AQI | 150 |
| Air quality | Moderately Polluted |
| Dominant pollutant | PM2.5 |
| Temperature | 30°C |
| Air density | 1.2 kg/m³ |
| Predicted tomorrow's AQI | 159 |

All six sample classification test cases passed. This does not establish forecasting accuracy.

### Individual pollutant AQI
![Pollutant AQI](outputs/pollutant_aqi.png)

### Current vs predicted AQI
![Current vs predicted AQI](outputs/current_vs_predicted_aqi.png)

[View test results](outputs/test_results.csv)

## Limitations
The assignment uses sample data, approximate breakpoints and a simple prediction heuristic rather than a trained or validated forecasting model. It is an educational demonstration, not an official AQI calculator or health advisory system.

## Conclusion
The implementation demonstrates how a Simple Reflex Agent can calculate and classify AQI using predefined rules and estimate future AQI using a basic heuristic.
