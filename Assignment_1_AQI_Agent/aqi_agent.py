"""AQI reflex agent and heuristic prediction."""

# Pollutant concentration breakpoints

breakpoints = {
    "PM2.5": [0, 30, 60, 90, 120, 250],
    "PM10":  [0, 50, 100, 250, 350, 430],
    "NO2":   [0, 40, 80, 180, 280, 400],
    "SO2":   [0, 40, 80, 380, 800, 1600],
    "CO":    [0, 1, 2, 10, 17, 34],
    "O3":    [0, 50, 100, 168, 208, 748]
}

# Corresponding AQI breakpoints
aqi_breakpoints = [0, 50, 100, 200, 300, 400]

# Function to calculate individual pollutant AQI

def calculate_sub_index(pollutant, concentration):
    bp = breakpoints[pollutant]

    if concentration < 0:
        raise ValueError("Concentration cannot be negative")

    if concentration > bp[-1]:
        # Approximate severe category
        aqi = 400 + 100 * (concentration - bp[-1]) / bp[-1]
        return min(500, max(401, round(aqi)))

    for i in range(len(bp) - 1):
        if bp[i] <= concentration <= bp[i + 1]:
            aqi = (
                (aqi_breakpoints[i + 1] - aqi_breakpoints[i])
                / (bp[i + 1] - bp[i])
                * (concentration - bp[i])
                + aqi_breakpoints[i]
            )
            return round(aqi)


# Function to calculate overall AQI

def calculate_aqi(pollutants):
    sub_indices = {}

    for pollutant, concentration in pollutants.items():
        sub_indices[pollutant] = calculate_sub_index(
            pollutant, concentration
        )

    overall_aqi = max(sub_indices.values())

    return overall_aqi, sub_indices

# Simple Reflex Agent using condition-action rules

def reflex_agent(aqi):

    if aqi <= 50:
        category = "Good"
        action = "Normal outdoor activities."

    elif aqi <= 100:
        category = "Satisfactory"
        action = "Sensitive individuals should monitor symptoms."

    elif aqi <= 200:
        category = "Moderately Polluted"
        action = "Sensitive individuals should reduce outdoor exertion."

    elif aqi <= 300:
        category = "Poor"
        action = "Limit prolonged outdoor activities."

    elif aqi <= 400:
        category = "Very Poor"
        action = "Avoid strenuous outdoor activities."

    else:
        category = "Severe"
        action = "Avoid outdoor exertion as much as possible."

    return category, action

# Function to predict tomorrow's AQI

def predict_aqi(current_aqi, temperature, air_density):

    predicted_aqi = (
        0.8 * current_aqi
        + 0.5 * temperature
        + 20 * air_density
    )

    predicted_aqi = max(0, min(500, predicted_aqi))

    return round(predicted_aqi, 2)
