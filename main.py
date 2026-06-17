
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import LabelEncoder, StandardScaler
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report
import numpy as np

# Placeholder for data loading and preprocessing
def load_and_preprocess_data(filepath="crowd_data.csv"):
    df = pd.read_csv(filepath)
    
    # Encode categorical features
    categorical_cols = ["location_id", "weather_condition", "time_of_day_category"]
    for col in categorical_cols:
        le = LabelEncoder()
        df[col] = le.fit_transform(df[col])
    
    # Features (X) and Target (y)
    X = df[["location_id", "event_present", "weather_condition", "temperature", "is_holiday", "time_of_day_category"]].values
    y = df["crowd_level"].values
    
    # Encode target variable
    label_encoder_crowd = LabelEncoder()
    y_encoded = label_encoder_crowd.fit_transform(y)
    
    # Standardize numerical features (temperature)
    scaler = StandardScaler()
    X[:, 3] = scaler.fit_transform(X[:, 3].reshape(-1, 1)).flatten()
    
    return X, y_encoded, label_encoder_crowd, scaler

# Placeholder for model training
def train_model(X_train, y_train):
    model = RandomForestClassifier(n_estimators=100, random_state=42)
    model.fit(X_train, y_train)
    return model

if __name__ == "__main__":
    print("CrowdSense: AI for Predicting Public Place Overcrowding")
    print("--------------------------------------------------")
    print("1. Simulating data...")
    try:
        from data_simulator import simulate_crowd_data
        simulate_crowd_data(num_samples=2000).to_csv("crowd_data.csv", index=False)
        print("Simulated data generated: crowd_data.csv")
    except FileNotFoundError:
        print("Error: crowd_data.csv not found. Please run data_simulator.py first.")
        exit()
    except Exception as e:
        print(f"Could not simulate data: {e}. Attempting to load existing data.")

    print("2. Loading and preprocessing data...")
    X, y_encoded, label_encoder_crowd, scaler = load_and_preprocess_data()
    print(f"Data loaded. X shape: {X.shape}, y shape: {y_encoded.shape}")

    # Split data
    X_train, X_test, y_train, y_test = train_test_split(X, y_encoded, test_size=0.2, random_state=42)
    print(f"Data split. Train samples: {len(X_train)}, Test samples: {len(X_test)}")

    print("3. Training model...")
    model = train_model(X_train, y_train)

    print("4. Evaluating model...")
    y_pred = model.predict(X_test)
    accuracy = accuracy_score(y_test, y_pred)
    print(f"Test Accuracy: {accuracy*100:.2f}%")
    print("Classification Report:")
    print(classification_report(y_test, y_pred, target_names=label_encoder_crowd.classes_))

    print("5. Making a sample prediction...")
    # Example: Predict for a sunny afternoon at market_square with an event and 25C
    # location_id: market_square (encoded value will depend on LabelEncoder fit)
    # event_present: True (1)
    # weather_condition: sunny (encoded value will depend on LabelEncoder fit)
    # temperature: 25
    # is_holiday: False (0)
    # time_of_day_category: afternoon (encoded value will depend on LabelEncoder fit)

    # To make a robust sample prediction, we need to know the exact encoding of categories.
    # For demonstration, let's assume some common encodings based on the simulator's choices.
    # In a real application, these encoders would be saved and loaded.
    
    # Let's create a dummy encoder to get the values for demonstration
    dummy_df = pd.DataFrame({
        "location_id": ["park_central", "market_square", "train_station_main", "shopping_mall_west", "city_library"],
        "weather_condition": ["sunny", "cloudy", "rainy", "snowy"],
        "time_of_day_category": ["morning", "afternoon", "evening", "night"]
    })
    le_loc = LabelEncoder().fit(dummy_df["location_id"])
    le_weather = LabelEncoder().fit(dummy_df["weather_condition"])
    le_time = LabelEncoder().fit(dummy_df["time_of_day_category"])

    sample_data = np.array([[
        le_loc.transform(["market_square"])[0], # location_id
        1, # event_present (True)
        le_weather.transform(["sunny"])[0], # weather_condition
        25, # temperature
        0, # is_holiday (False)
        le_time.transform(["afternoon"])[0] # time_of_day_category
    ]])

    # Scale temperature for sample data
    sample_data[:, 3] = scaler.transform(sample_data[:, 3].reshape(-1, 1)).flatten()

    prediction = model.predict(sample_data)
    predicted_crowd_level = label_encoder_crowd.inverse_transform(prediction)[0]
    print(f"Sample input: {sample_data[0]}")
    print(f"Predicted crowd level: {predicted_crowd_level}")

    print("CrowdSense project setup complete. Further development is required for real-time data integration and a user interface.")
