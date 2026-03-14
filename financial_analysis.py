import pandas as pd

# تنظیمات دقیقا طبق عکس‌ها
ASSUMPTIONS = {
    "price_per_kwh": 0.1,
    "project_life": 20,
    "solar": {
        "install_cost_kw": 800,
        "maintenance_year": 10,
        "area": 10
    },
    "wind": {
        "install_cost_kw": 1200,
        "maintenance_year": 40,
        "safety_area": 4000
    }
}

def financial_calculator(production_file, num_panels, num_turbines):
    df = pd.read_csv(production_file)
    
    # محاسبه تولید کل 
    # تبدیل به کیلووات
    total_solar_kwh_per_panel = df['solar_power_w'].sum() / 1000
    total_wind_kwh_per_turbine = df['wind_power_w'].sum() / 1000
    
    # کل انرژی برای تعداد مشخص شده
    annual_energy_kwh = (total_solar_kwh_per_panel * num_panels) + (total_wind_kwh_per_turbine * num_turbines)
    
    # درآمد سالانه
    annual_revenue = annual_energy_kwh * ASSUMPTIONS["price_per_kwh"]
    
    # هزینه اولیه 
    capex = (num_panels * ASSUMPTIONS["solar"]["install_cost_kw"]) + \
            (num_turbines * ASSUMPTIONS["wind"]["install_cost_kw"])
            
    # هزینه نگهداری ۲۰ ساله
    annual_opex = (num_panels * ASSUMPTIONS["solar"]["maintenance_year"]) + \
                  (num_turbines * ASSUMPTIONS["wind"]["maintenance_year"])
    total_opex = annual_opex * ASSUMPTIONS["project_life"]
    
    # محاسبه ROI
    total_revenue_20_years = annual_revenue * ASSUMPTIONS["project_life"]
    net_profit = total_revenue_20_years - (total_opex + capex)
    
    roi = (net_profit / capex) * 100 if capex > 0 else 0
    
    # قیمت تمام شده
    total_energy_20_years = annual_energy_kwh * ASSUMPTIONS["project_life"]
    lcoe = (capex + total_opex) / total_energy_20_years if total_energy_20_years > 0 else 0
    
    return {
        "initial_cost": capex,
        "yearly_revenue": annual_revenue,
        "roi_percent": roi,
        "lcoe": lcoe
    }

def run_optimization(production_file):
    best_roi = -float('inf')
    best_config = None
    scenarios = []

    # محدودیت زمین
    for n_turbines in range(6): # ۰ تا ۵ توربین
        remaining_area = 20000 - (n_turbines * 4000)
        max_panels = int(remaining_area // 10)
        
        # برای تست سریع‌تر، پله‌های ۵۰ تایی می‌ریم
        for n_panels in range(0, max_panels + 1, 50):
            res = financial_calculator(production_file, n_panels, n_turbines)
            
            # ذخیره بهترین حالت برای خروجی
            if res["roi_percent"] > best_roi:
                best_roi = res["roi_percent"]
                best_config = {
                    "name_scenario": "Best_Hybrid",
                    "panels_n": n_panels,
                    "turbines_n": n_turbines,
                    "cost_initial": res["initial_cost"],
                    "revenue_yearly": res["yearly_revenue"],
                    "percent_roi": res["roi_percent"]
                }
    
    # ساخت فایل نهایی برای داشبورد
    if best_config:
        final_df = pd.DataFrame([best_config])
        final_df.to_csv("financial_analysis.csv", index=False)
        print("Financial analysis file created successfully!")

if __name__ == "__main__":
    run_optimization("energy_production.csv")