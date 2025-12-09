import pandas as pd
import json
import glob
import os

def transform_weather_data():
    # Ensure output folder exists
    os.makedirs("../Data/Staged", exist_ok=True)

   
    latest_file = sorted(glob.glob("../Data/Raw/weather_*.json"))[-1]

    # Load JSON
    with open(latest_file, "r") as f:
        data = json.load(f)

    hourly = data["hourly"]

    # Create DataFrame
    df = pd.DataFrame({
        "time": hourly["time"],
        "temperature_c": hourly["temperature_2m"],
        "humidity_percent": hourly["relative_humidity_2m"],
        "wind_speed_kmph": hourly["windspeed_10m"],  # fixed key
    })

    df["city"] = "Hyderabad"
    df["extracted_at"] = pd.Timestamp.now()

    # Correct output path
    output_path = "../Data/Staged/weather_cleaned.csv"
    df.to_csv(output_path, index=False)

    print(f"Transformed {len(df)} weather records saved to {output_path}")
    return df



if __name__ == "__main__":
    transform_weather_data()
