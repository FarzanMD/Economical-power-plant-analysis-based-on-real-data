import pandas as pd
import numpy as np

# محاسبه توان خورشیدی 
def calculate_solar_power(ghi, temp, area=10, efficiency=0.17):
    #  P = A * n * GHI * (1 - 0.005 * (T - 25))
    power = area * efficiency * ghi * (1 - 0.005 * (temp - 25))
    
    # صفر کردن در صورت منفی
    return max(0, power)

# محاسبه توان بادی
def calculate_wind_power(wind_speed):
    rho = 1.225     # چگالی ۱.۲۲۵
    radius = 50 #شعاع ۵۰ متر
    area = np.pi * (radius ** 2)
    cp = 0.4 #ضریب توان ۰.۴
    
    if wind_speed < 3 or wind_speed >= 25:
        return 0 # ترمز
    else:
        # P = 0.5 * rho * A * Cp * V^3
        return 0.5 * rho * area * cp * (wind_speed ** 3)

def generate_production_file(input_csv):
    df = pd.read_csv(input_csv)
    
    # ایجاد لیست برای ذخیره
    solar_results = []
    wind_results = []
    
    # اعمال فرمول
    for index, row in df.iterrows():
        # خورشیدی با دما
        p_solar = calculate_solar_power(row['radiation'], row['temperature_2m'])
        solar_results.append(p_solar)
        
        # بادی با سرعت
        p_wind = calculate_wind_power(row['wind_speed'])
        wind_results.append(p_wind)
    
    # ساخت فایل نهایی 
    production_df = pd.DataFrame()
    production_df['timestamp'] = df['date']
    production_df['solar_power_w'] = solar_results
    production_df['wind_power_w'] = wind_results
    
    production_df.to_csv("energy_production.csv", index=False)
    print("energy_production.csv has been created successfully.")

if __name__ == "__main__":
    generate_production_file("weather_data.csv")