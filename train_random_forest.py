
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Hazırladığımız veri setini oku
df = pd.read_csv(
    "data/smartstock_model_data.csv",
    parse_dates=["week"]
)

df = df.sort_values("week").reset_index(drop=True)

features = [
    "lag_1",
    "lag_2",
    "lag_4",
    "rolling_mean_4"
]

X = df[features]
y = df["target_next_week"]

# Önceki modelle aynı eğitim/test ayrımı
split = int(len(df) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

# Random Forest modelini oluştur
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=5,
    min_samples_leaf=3,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = model.predict(X_test)
predictions = np.maximum(predictions, 0)

mae = mean_absolute_error(y_test, predictions)
rmse = np.sqrt(
    mean_squared_error(y_test, predictions)
)
r2 = r2_score(y_test, predictions)

print("\nRandom Forest Sonuçları")
print(f"MAE: {mae:.2f}")
print(f"RMSE: {rmse:.2f}")
print(f"R²: {r2:.3f}")

print("\nÖzelliklerin önem düzeyleri:")
for feature, importance in zip(
    features, model.feature_importances_
):
    print(f"{feature}: {importance:.3f}")

