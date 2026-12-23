import requests
from datetime import datetime, timezone
import pandas as pd
from pathlib import Path
import json


def historical_data_extract(interval="hourly",start_date="2025-01-01",end_date="2025-12-01",latitude=52.52,longitude=13.41,params="") :
    if len(params)==0:
        return "No parameters"
    else:
        # print(interval,start_date,end_date,params[interval])
        url = "https://archive-api.open-meteo.com/v1/archive"
        final_url=f"{url}?latitude={latitude}&longitude={longitude}&start_date={start_date}&end_date={end_date}&{interval}={','.join(params[interval])}"
        response= requests.get(final_url)
        # print(final_url)
        if response.status_code!=200:
            return f"Invalid response please try again! {response}"
        else:
            print(f"Status = {response.status_code} ")
            return response
        

def data_load(json_data,interval="hourly"):

    base_dir = Path(__file__).resolve().parents[1]
    # raw storage for json
    raw_dir = base_dir / "data" / "raw"
    raw_dir.mkdir(parents=True, exist_ok=True)
    raw_path.write_text(json.dumps(json_data), encoding="utf-8")


    # processed for csv storage
    processed_dir = base_dir / "data" / "processed"
    processed_dir.mkdir(parents=True, exist_ok=True)

    # Data to json
    df = pd.DataFrame(json_data[interval])
    
    

    for col in ["latitude", "longitude", "elevation", "timezone"]:
        df[col] = json_data[col]    
        

    load_time=datetime.now(timezone.utc).strftime("%Y_%m_%d_%H_%M_%S")

    csv_path = processed_dir / f"{interval}_data_{load_time}.csv"

    print(f"Data loaded to {csv_path}")
    df.to_csv(csv_path, index=False)
    
    