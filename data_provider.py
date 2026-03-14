import openmeteo_requests
import requests_cache
import pandas as pd
from retry_requests import retry

def get_weather_data(lat, lon):
    # تنظیمات اولیه اتصال
    cache_session = requests_cache.CachedSession('.cache', expire_after=-1)
    retry_session = retry(cache_session, retries=5, backoff_factor=0.2)
    openmeteo = openmeteo_requests.Client(session=retry_session)

    # تعیین پارامترها
    url = "https://archive-api.open-meteo.com/v1/archive"
    params = {
        "latitude": lat,
        "longitude": lon,
        "start_date": "2023-01-01",
        "end_date": "2023-12-31",
        "hourly": ["direct_radiation", "wind_speed_10m","temperature_2m"],
        "timezone": "GMT"
    }

    # دریافت داده‌ها از سایت
    responses = openmeteo.weather_api(url, params=params)
    response = responses[0]

    # تبدیل داده‌های خام به جدول
    hourly = response.Hourly()
    hourly_direct_radiation = hourly.Variables(0).ValuesAsNumpy()
    hourly_wind_speed_10m = hourly.Variables(1).ValuesAsNumpy()
    hourly_temperature_2m = hourly.Variables(2).ValuesAsNumpy()

    hourly_data = {
        "date": pd.date_range(
            start=pd.to_datetime(hourly.Time(), unit="s", utc=True),
            end=pd.to_datetime(hourly.TimeEnd(), unit="s", utc=True),
            freq=pd.Timedelta(seconds=hourly.Interval()),
            inclusive="left"
        ),
        "radiation": hourly_direct_radiation,
        "wind_speed": hourly_wind_speed_10m,
        "temperature_2m": hourly_temperature_2m
    }

    df = pd.DataFrame(data=hourly_data)
    
    # تمیزکاری داده‌ها 
    df.fillna(0, inplace=True)
    df.loc[df['radiation'] < 0, 'radiation'] = 0
    df.loc[df['wind_speed'] < 0, 'wind_speed'] = 0
    
    return df

# دریافت داده برای مختصات تهران
#اگه بخوایم برای شهر دیگه‌ای داده بگیریم کافیه مختصات اون شهر رو اینجا بذاریم
if __name__ == "__main__":
    lat_tehran, lon_tehran = 35.6892, 51.3890
    data = get_weather_data(lat_tehran, lon_tehran)
    data.to_csv("weather_data.csv", index=False)
    print("weather_data.csv has been created successfully.")
    print(data.head())
    