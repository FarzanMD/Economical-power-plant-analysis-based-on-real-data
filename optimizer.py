def optimize_system(production_file, budget_limit=20000):
    best_profit = -float('inf')
    best_config = None
    
    # با بروتفورس میایم محدوده گشتن رو مینویسیم
    # فرض حداکثر 100پنل و 10توربین
    for solar_area in range(0, 501, 10): # از ۰ تا ۵۰۰ متر مربع، ۱۰ متر ۱۰ متر جلو برو
        for num_turbines in range(0, 11): # از ۰ تا ۱۰ عدد توربین
            
            # محاسبه سود و هزینه
            results = analyze_financials(production_file, solar_area, num_turbines)
            
            # بررسی محدودیت بودجه
            if results["Initial Investment ($)"] <= budget_limit:
                # ذخیره بهترین گزینه
                if results["Total 20-Year Profit ($)"] > best_profit:
                    best_profit = results["Total 20-Year Profit ($)"]
                    best_config = {
                        "Solar Area": solar_area,
                        "Number of Turbines": num_turbines,
                        "Investment": results["Initial Investment ($)"],
                        "20-Year Profit": best_profit,
                        "ROI": results["ROI (Years)"]
                    }
                    
    return best_config

# اجرای بهینه‌ساز
if __name__ == "__main__":
    print("searching for best combination")
    best_option = optimize_system("energy_production.csv", budget_limit=20000)
    
    if best_option:
        print("\nbest strategy gound")
        for key, value in best_option.items():
            print(f"{key}: {value:,.2f}")
    else:
        print("no available option found.")