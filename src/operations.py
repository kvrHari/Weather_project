import requests
from datetime import datetime, timezone
import pandas as pd
from pathlib import Path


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
    df = pd.DataFrame(json_data[interval])
    df['latitude']  = json_data['latitude']
    df['longitude'] = json_data['longitude']
    df['elevation'] = json_data['elevation']
    df['timezone']  = json_data['timezone']
    load_time=datetime.now(timezone.utc).strftime("%Y_%m_%d_%H_%M_%S")
    print(f"Data loaded {base_dir}/data/raw/{interval}_data_{load_time}.csv")
    df.to_csv(f"{base_dir}/data/raw/{interval}_data_{load_time}.csv")
    
    