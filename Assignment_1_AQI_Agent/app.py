"""Run the AQI reflex agent with the original sample inputs."""
from aqi_agent import calculate_aqi, reflex_agent, predict_aqi


def main():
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

    # Calculate current AQI
    current_aqi, sub_indices = calculate_aqi(pollutants)

    # Apply Simple Reflex Agent
    category, action = reflex_agent(current_aqi)

    # Predict tomorrow's AQI
    tomorrow_aqi = predict_aqi(
        current_aqi, temperature, air_density
    )

    tomorrow_category, tomorrow_action = reflex_agent(tomorrow_aqi)

    # Display results
    print("===== AQI REFLEX AGENT =====")

    print("\nIndividual Pollutant AQI:")
    for pollutant, value in sub_indices.items():
        print(pollutant, ":", value)

    print("\nCurrent AQI:", current_aqi)
    print("Air Quality:", category)
    print("Recommendation:", action)

    print("\nTemperature:", temperature, "°C")
    print("Air Density:", air_density, "kg/m³")

    print("\nPredicted Tomorrow's AQI:", tomorrow_aqi)
    print("Predicted Air Quality:", tomorrow_category)
    print("Recommendation:", tomorrow_action)


if __name__ == "__main__":
    main()
