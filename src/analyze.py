from pathlib import Path 
import duckdb


db = Path(__file__).resolve().parents[1] / "data" / "weather.duckdb"
conn = duckdb.connect(str(db), read_only = True)

conn.sql(
    """
    SELECT city,
            month(CAST(time AS DATE)) as month,
            round(avg(temperature_2m_max),1) AS avg_max_temp,
            round(sum(precipitation_sum),1) AS total_rain_mm,
    FROM daily_weather
    GROUP BY city,month
    ORDER BY vity,month
    """).show(max_rows=30)

conn.close()