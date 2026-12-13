# Notebook cell 56
# Overall Assignment Test Summary

overall_summary = pd.DataFrame({
    "Module": [
        "Adversarial Search Algorithms",
        "AI Travel Planner",
        "Bayesian Networks"
    ],

    "Total Tests": [
        len(final_test_df),
        len(travel_test_df),
        len(bayesian_test_df)
    ],

    "Passed": [
        (final_test_df["Result"] == "PASS").sum(),
        (travel_test_df["Result"] == "PASS").sum(),
        (bayesian_test_df["Result"] == "PASS").sum()
    ]
})

overall_summary["Failed"] = (
    overall_summary["Total Tests"]
    - overall_summary["Passed"]
)

display(overall_summary)

print("Total Tests:", overall_summary["Total Tests"].sum())
print("Total Passed:", overall_summary["Passed"].sum())
print("Total Failed:", overall_summary["Failed"].sum())
