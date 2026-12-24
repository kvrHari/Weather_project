import os
from pathlib import Path
import pandas as pd 
from sqlalchemy import create_engine

processed = Path(__file__).resolve().parents[1] / "data" / "processed"
engine = create_engine(os.environ["DATABASE_URL"])

for interval in ["hourly","daily"]:
    files = sorted(processed.glob(f"*_{interval}_data_*.csv"))
    df=pd.concat([pd.read_csv(f,parse_dates=["time"]) for f in files])
    df = df.drop_duplicates(subset=["city","time"],keep="last")
    df.to_sql(f"{interval}_weather",engine, if_exists="replace",index=False,chunksize=5000)
    print(f"{interval}: {len(df)} rows")