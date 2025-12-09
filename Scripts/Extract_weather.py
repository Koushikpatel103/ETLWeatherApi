import json
from pathlib import Path
from datetime import datetime
import os
import dotenv

import requests

DATA_DIR=Path(__file__).resolve().parents[1]/"Data"/"Raw"

DATA_DIR.mkdir(parents=True,exist_ok=True)

def extract_weather_data(lat=17.3850,lon=78.4867,days=1):
    url="https://api.open-meteo.com/v1/forecast"
    params={
        "latitude":lat,
        "longitude":lon,
        "hourly":"temperature_2m,relative_humidity_2m,windspeed_10m",
        "forecast_days":days,
        "timezone":"auto",
    }

    resp=requests.get(url,params=params)
    resp.raise_for_status()
    data=resp.json()
    
    filename=DATA_DIR/f"weather_{datetime.now().strftime('%Y%m%d_%H%M%S')}.json"
    filename.write_text(json.dumps(data,indent=2))

    print(f"Extracted weather data saved to :{filename}")
    return data
from dotenv import load_dotenv

load_dotenv()
print(os.getenv("SUPABASE_URL"))
print(os.getenv("SUPABASE_KEY"))

if __name__=="__main__":
    extract_weather_data()
