import pandas as pd

def preprocess(df):
    # Handle missing sleep disorder values
    df["Sleep Disorder"] = df["Sleep Disorder"].fillna("None")
    
    # Remove duplicate records
    df = df.drop_duplicates().copy()
    
    # Select required features
    sleep_data = df[[
        "Person ID",
        "Sleep Duration",
        "Quality of Sleep",
        "Stress Level",
        "Physical Activity Level",
        "Sleep Disorder"
    ]].copy()
    return sleep_data
