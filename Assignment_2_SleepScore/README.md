# Sleep Score Analysis

## **Aim**

To analyze the Sleep Health and Lifestyle Dataset and develop a Sleep Score based on sleep duration, quality of sleep, stress level, physical activity and sleep disorders.

## **Objectives**

- To understand and analyze the Sleep Health and Lifestyle Dataset.
- To perform data preprocessing.
- To develop a mathematical model for Sleep Score calculation.
- To categorize individuals based on their Sleep Score.
- To provide wellbeing interpretations using Sleep Score and stress level.
- To visualize the relationship between sleep health and lifestyle factors.

## **Introduction**

Sleep plays an important role in maintaining physical and mental wellbeing. Factors such as sleep duration, sleep quality, stress, physical activity and sleep disorders influence an individual's sleep health.

In this assignment, a Sleep Score is developed using multiple health and lifestyle parameters. The calculated score is used to categorize individuals and provide a rule-based wellbeing interpretation.

## Run locally
Use the supplied original dataset in `Data/Sleep_health_and_lifestyle_dataset.csv` (374 rows, 13 columns). The program selects six input fields and calculates scores, categories and interpretations. Run `pip install -r requirements.txt`, then `python app.py`. Run `python test_sleep_score.py` for the four original tests.

## Recorded results
The notebook reports 374 records, mean score 74.82, minimum 46.79 and maximum 91.50. Three of four tests pass. Test 2 expects Good but scores 80.75, which is Excellent under the original threshold. This mismatch is preserved for review. The graphs can be regenerated using the supplied original dataset.

## **Result and Discussion**

The Sleep Health and Lifestyle Dataset was analyzed using Python. A weighted Sleep Score model was developed using sleep duration, quality of sleep, stress level, physical activity and sleep disorders.

The Sleep Score was calculated on a scale of 0 to 100. Individuals were classified into four categories: Excellent, Good, Average and Poor.

A rule-based wellbeing interpretation was developed using Sleep Score and stress level.

Statistical analysis and visualization were performed using histograms, bar graphs, scatter plots and correlation heatmaps. Test cases were designed to verify the Sleep Score calculation and classification rules.

## **Advantages**

- Simple and easy to implement.
- Considers multiple sleep and lifestyle factors.
- Automatically categorizes individuals based on Sleep Score.
- Provides rule-based wellbeing interpretations.
- Supports statistical analysis and visualization.

## **Limitations**

- The weights assigned to each factor are manually defined.
- The Sleep Score model is not clinically validated.
- The model does not consider all medical and environmental factors.
- The wellbeing interpretation depends on predefined rules.
- Correlations between Sleep Score and its input features are partly determined by the scoring formula.

## **Future Scope**

- Implement machine learning models for sleep quality prediction.
- Include additional health and environmental parameters.
- Integrate real-time data from wearable devices.
- Validate the scoring model using clinical sleep data.

## **Conclusion**

The Sleep Health and Lifestyle Dataset was analyzed to develop a weighted Sleep Score model. The model considers five important sleep and lifestyle factors to calculate Sleep Scores and categorize individuals.

Condition-action rules were implemented to provide wellbeing interpretations based on Sleep Score and stress level.

This assignment demonstrates the application of data analysis, mathematical modelling and rule-based artificial intelligence in sleep health assessment.

## Graphs
![correlation_heatmap](outputs/correlation_heatmap.png)

![sleep_categories](outputs/sleep_categories.png)

![sleep_distribution](outputs/sleep_distribution.png)

![stress_vs_sleep](outputs/stress_vs_sleep.png)
