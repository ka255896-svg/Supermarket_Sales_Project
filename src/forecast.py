
import pandas as pd
import numpy as np
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, r2_score

# Load real supermarket data
df = pd.read_csv("supermarket_sales.csv")
df["date"] = pd.to_datetime(df["date"])

# Calculate daily sales
daily = df.groupby("date")["sales"].sum().sort_index()

# Create forecasting features
data = pd.DataFrame({"sales": daily})

data["day_of_week"] = data.index.dayofweek
data["month"] = data.index.month
data["day_of_year"] = data.index.dayofyear

data["lag_1"] = data["sales"].shift(1)
data["lag_7"] = data["sales"].shift(7)
data["rolling_7"] = data["sales"].shift(1).rolling(7).mean()

data = data.dropna()

features = [
    "day_of_week",
    "month",
    "day_of_year",
    "lag_1",
    "lag_7",
    "rolling_7"
]

X = data[features]
y = data["sales"]

# Chronological 80/20 split
split = int(len(data) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]
y_train = y.iloc[:split]
y_test = y.iloc[split:]

# Train Random Forest model
model = RandomForestRegressor(
    n_estimators=100,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

# Evaluate model
predictions = model.predict(X_test)

print("IMPROVED SALES FORECASTING")
print("==========================")
print("MAE:", mean_absolute_error(y_test, predictions))
print("R2 Score:", r2_score(y_test, predictions))

# Forecast the next 30 days recursively
history = list(daily.values)
last_date = daily.index[-1]
future_predictions = []

for i in range(1, 31):
    next_date = last_date + pd.Timedelta(days=i)

    row = pd.DataFrame([{
        "day_of_week": next_date.dayofweek,
        "month": next_date.month,
        "day_of_year": next_date.dayofyear,
        "lag_1": history[-1],
        "lag_7": history[-7],
        "rolling_7": np.mean(history[-7:])
    }])

    prediction = model.predict(row[features])[0]

    future_predictions.append(prediction)
    history.append(prediction)

print("\nNEXT 30 DAYS SALES FORECAST")
forecast_df = pd.DataFrame({
    "Date": pd.date_range(
        start=last_date + pd.Timedelta(days=1),
        periods=30
    ),
    "Predicted_Sales": future_predictions
})

forecast_df.to_csv("sales_forecast.csv", index=False)

print(forecast_df)
print("\nForecast saved as sales_forecast.csv!")

print("\nForecasting completed successfully!")
