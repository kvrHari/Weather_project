from pathlib import Path
import duckdb


base_dir = Path(__file__).resolve().parents[1]
conn = duckdb.connect(str(base_dir / "data" / "weather.duckdb"))

for interval in ["hourly","daily"]:
    files = str(base_dir / "data" / "processed" / f"*_{interval}_data_*.csv" )
    conn.execute(f"""
        CREATE OR REPLACE TABLE {interval}_weather AS
        SELECT DISTINCT * FROM read_csv_auto('{files}') 
    """)
    count = conn.execute(f"SELECT COUNT(*) FROM {interval}_weather").fetchone()[0]
    print(f"{interval}: {count} rows")

conn.close()