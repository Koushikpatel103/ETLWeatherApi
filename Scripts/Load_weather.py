# 4. load_weather.py

import os
import time
import pandas as pd
from supabase import create_client
from dotenv import load_dotenv


# Initialize Supabase
load_dotenv()
supabase = create_client(os.getenv("SUPABASE_URL"), os.getenv("SUPABASE_KEY"))


def load_to_supabase():
    # Load cleaned CSV
    csv_path = "../data/staged/weather_cleaned.csv"
    if not os.path.exists(csv_path):
        raise FileNotFoundError(f"Missing file: {csv_path}")

    df = pd.read_csv(csv_path)

    # Convert timestamps → strings
    df["time"] = pd.to_datetime(df["time"]).dt.strftime("%Y-%m-%dT%H:%M:%S")
    df["extracted_at"] = pd.to_datetime(df["extracted_at"]).dt.strftime("%Y-%m-%dT%H:%M:%S")

    batch_size = 20

    print("\nStarting batch upload to Supabase...\n")

    for i in range(0, len(df), batch_size):

        # Extract batch
        batch_df = df.iloc[i:i + batch_size]

        # Replace NaN → None
        batch = batch_df.where(pd.notnull(batch_df), None).to_dict("records")

        # Insert using safe Supabase API
        response = supabase.table("weather_data").insert(batch).execute()

        if response.data:
            print(f"Inserted rows {i + 1} → {min(i + batch_size, len(df))}")
        else:
            print(f"Failed to insert batch starting at row {i + 1}")
            print("Error:", response)

        time.sleep(0.3)

    print("\nFinished loading weather data.\n")


if __name__ == "__main__":
    load_to_supabase()
