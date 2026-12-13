import matplotlib.pyplot as plt
import seaborn as sns
from pathlib import Path

def analyze(sleep_data, output_dir):
    output_dir = Path(output_dir)
    output_dir.mkdir(exist_ok=True, parents=True)
    print(sleep_data["Sleep Score"].describe())
    print(sleep_data.groupby("Sleep Disorder")["Sleep Score"].mean())
    print(sleep_data.groupby("Stress Level")["Sleep Score"].mean())
    plt.figure(figsize=(8, 5))
    
    sns.histplot(
        sleep_data["Sleep Score"],
        bins=15,
        kde=True,
        color="skyblue"
    )
    
    plt.title("Distribution of Sleep Scores")
    plt.xlabel("Sleep Score")
    plt.ylabel("Number of Individuals")
    plt.savefig(output_dir / "sleep_distribution.png", bbox_inches="tight")
    plt.close()
    plt.figure(figsize=(8, 5))
    
    sleep_data["Sleep Category"].value_counts().reindex(
        ["Excellent", "Good", "Average", "Poor"],
        fill_value=0
    ).plot(
        kind="bar",
        color=["green", "lightgreen", "orange", "red"],
        edgecolor="black"
    )
    
    plt.title("Sleep Category Distribution")
    plt.xlabel("Sleep Category")
    plt.ylabel("Number of Individuals")
    plt.xticks(rotation=0)
    plt.savefig(output_dir / "sleep_categories.png", bbox_inches="tight")
    plt.close()
    plt.figure(figsize=(8, 5))
    
    sns.scatterplot(
        data=sleep_data,
        x="Stress Level",
        y="Sleep Score",
        hue="Sleep Category"
    )
    
    plt.title("Relationship Between Stress Level and Sleep Score")
    plt.xlabel("Stress Level")
    plt.ylabel("Sleep Score")
    plt.savefig(output_dir / "stress_vs_sleep.png", bbox_inches="tight")
    plt.close()
    # Select numerical features
    
    features = sleep_data[[
        "Sleep Duration",
        "Quality of Sleep",
        "Stress Level",
        "Physical Activity Level",
        "Sleep Score"
    ]]
    
    plt.figure(figsize=(9, 6))
    
    sns.heatmap(
        features.corr(),
        annot=True,
        cmap="coolwarm",
        fmt=".2f",
        vmin=-1,
        vmax=1
    )
    
    plt.title("Correlation Heatmap of Sleep and Lifestyle Factors")
    plt.tight_layout()
    plt.savefig(output_dir / "correlation_heatmap.png", bbox_inches="tight")
    plt.close()
