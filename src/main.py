from operations import historical_data_extract,data_load

cities = {
    "Berlin": (52.52, 13.41),
    "Bengaluru": (12.97, 77.59),
}
# latitude = 52.52
# longitude = 13.41
start_date = "2025-01-01"
end_date = "2025-12-31"
params = {"hourly":["temperature_2m","relative_humidity_2m","precipitation","wind_speed_10m","cloud_cover"],
          "daily" : ["temperature_2m_max","temperature_2m_min","precipitation_sum","wind_speed_10m_max"]}


for city,(latitude,longitude) in cities.items():
    # hourly_response = historical_data_extract("hourly",start_date,end_date,latitude,longitude,params)
    # hourly_json_data=hourly_response.json()
    # data_load(hourly_json_data,"hourly",city)
    for interval in ['hourly','daily']:
        response = historical_data_extract(interval,start_date,end_date,latitude,longitude,params) 
        data_load(response.json(),interval,city)

    


    