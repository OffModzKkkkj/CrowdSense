
import pandas as pd
import numpy as np
import random
from datetime import datetime, timedelta

def simulate_crowd_data(num_samples=1000):
    locations = ["park_central", "market_square", "train_station_main", "shopping_mall_west", "city_library"]
    weather_conditions = ["sunny", "cloudy", "rainy", "snowy"]
    time_of_day_categories = ["morning", "afternoon", "evening", "night"]

    data = []
    start_date = datetime(2023, 1, 1)

    for i in range(num_samples):
        timestamp = start_date + timedelta(hours=random.randint(0, 24*365))
        location_id = random.choice(locations)
        event_present = random.choice([True, False])
        weather_condition = random.choice(weather_conditions)
        temperature = random.uniform(-5, 35) # Celsius
        is_holiday = random.choice([True, False])
        time_of_day_category = time_of_day_categories[timestamp.hour // 6]

        # Simulate crowd level based on factors
        crowd_score = 0
        if event_present: crowd_score += 3
        if weather_condition == "sunny": crowd_score += 2
        if weather_condition == "rainy": crowd_score -= 2
        if is_holiday: crowd_score += 2
        if time_of_day_category == "evening": crowd_score += 1
        if location_id == "market_square" and time_of_day_category == "morning": crowd_score += 2
        if location_id == "train_station_main": crowd_score += 1

        if crowd_score >= 5:
            crowd_level = "overcrowded"
        elif crowd_score >= 3:
            crowd_level = "high"
        elif crowd_score >= 1:
            crowd_level = "medium"
        else:
            crowd_level = "low"

        data.append({
            "timestamp": timestamp.isoformat(),
            "location_id": location_id,
            "event_present": event_present,
            "weather_condition": weather_condition,
            "temperature": temperature,
            "is_holiday": is_holiday,
            "time_of_day_category": time_of_day_category,
            "crowd_level": crowd_level
        })
    
    return pd.DataFrame(data)

if __name__ == "__main__":
    df = simulate_crowd_data(num_samples=2000)
    df.to_csv("crowd_data.csv", index=False)
    print("Simulated crowd_data.csv created with 2000 samples.")
    print(df.head())
