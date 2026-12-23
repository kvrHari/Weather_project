import requests
from datetime import datetime, timezone
import pandas as pd
from pathlib import Path
import json


def historical_data_extract(interval="hourly",start_date="2025-01-01",end_date="2025-12-31",latitude=52.52,longitude=13.41,params="") :
    if len(params)==0:
        return "No parameters"
    else:
        # print(interval,start_date,end_date,params[interval])
        url = "https://archive-api.open-meteo.com/v1/archive"
        final_url=f"{url}?latitude={latitude}&longitude={longitude}&start_date={start_date}&end_date={end_date}&{interval}={','.join(params[interval])}&timezone=auto"
        response= requests.get(final_url,timeout=30)
        response.raise_for_status()
        print(f"Status = {response.status_code} ")
        return response
        

def data_load(json_data,interval,city):

    base_dir = Path(__file__).resolve().parents[1]
    load_time=datetime.now(timezone.utc).strftime("%Y_%m_%d_%H_%M_%S")


    # raw storage for json
    raw_dir = base_dir / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    raw_path = raw_dir / f"{city}_{interval}_data_{load_time}.json"
    raw_path.write_text(json.dumps(json_data), encoding="utf-8")


    # processed for csv storage
    processed_dir = base_dir / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)

    # Dataframe from json
    df = pd.DataFrame(json_data[interval])
    df['city'] = city
    for col in ["latitude", "longitude", "elevation", "timezone"]:
        df[col] = json_data[col]

        


    csv_path = processed_dir / f"{city}_{interval}_data_{load_time}.csv"
    print(f"Data loaded to {csv_path}")
    df.to_csv(csv_path, index=False)
    
    