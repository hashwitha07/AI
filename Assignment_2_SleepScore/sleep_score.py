def calculate_sleep_score(row):

    duration = row["Sleep Duration"]

    # Sleep duration score
    if 7 <= duration <= 9:
        duration_score = 100
    elif duration < 7:
        duration_score = (duration / 7) * 100
    else:
        duration_score = (9 / duration) * 100

    # Sleep quality score
    quality_score = row["Quality of Sleep"] * 10

    # Stress score (lower stress is better)
    stress_score = (10 - row["Stress Level"]) * 10

    # Physical activity score
    activity_score = min(
        row["Physical Activity Level"] / 60 * 100, 100
    )

    # Sleep disorder score
    if row["Sleep Disorder"] == "None":
        disorder_score = 100
    else:
        disorder_score = 0

    # Weighted Sleep Score
    sleep_score = (
        0.30 * duration_score
        + 0.25 * quality_score
        + 0.20 * stress_score
        + 0.15 * activity_score
        + 0.10 * disorder_score
    )

    return round(sleep_score, 2)

def categorize_sleep(score):

    if score >= 80:
        return "Excellent"

    elif score >= 65:
        return "Good"

    elif score >= 50:
        return "Average"

    else:
        return "Poor"

def wellbeing_interpretation(row):

    score = row["Sleep Score"]
    stress = row["Stress Level"]

    if score >= 80 and stress <= 3:
        return "Excellent wellbeing"

    elif score >= 65 and stress <= 5:
        return "Good wellbeing"

    elif score < 50 and stress >= 7:
        return "Poor sleep and high stress"

    elif stress >= 7:
        return "High stress - needs attention"

    elif score < 65:
        return "Sleep improvement needed"

    else:
        return "Moderate wellbeing"
