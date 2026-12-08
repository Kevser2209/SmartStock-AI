
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path

from sklearn.linear_model import LinearRegression
from sklearn.metrics import (
    mean_absolute_error,
    mean_squared_error,
    r2_score
)

# Veri setini oku
df = pd.read_csv(
    "data/smartstock_model_data.csv",
    parse_dates=["week"]
)

df = df.sort_values("week").reset_index(drop=True)

# Modelin kullanacağı özellikler
features = [
    "lag_1",
    "lag_2",
    "lag_4",
    "rolling_mean_4"
]

X = df[features]
y = df["target_next_week"]

# Zaman sırasını koruyarak %80 eğitim, %20 test
split = int(len(df) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

# Linear Regression modelini eğit
model = LinearRegression()
model.fit(X_train, y_train)

# Test verileri üzerinde tahmin yap
predictions = model.predict(X_test)

# Negatif stok talebi tahminlerini sıfıra çek
predictions = np.maximum(predictions, 0)

# Basit karşılaştırma modeli:
# Gelecek hafta = son 4 haftanın ortalaması
baseline = X_test["rolling_mean_4"].to_numpy()

def evaluate(name, actual, predicted):
    mae = mean_absolute_error(actual, predicted)
    rmse = np.sqrt(
        mean_squared_error(actual, predicted)
    )
    r2 = r2_score(actual, predicted)

    print(f"\n{name}")
    print(f"MAE: {mae:.2f}")
    print(f"RMSE: {rmse:.2f}")
    print(f"R²: {r2:.3f}")

evaluate("Linear Regression", y_test, predictions)
evaluate("4 Haftalık Ortalama", y_test, baseline)

# Tahminleri kaydet
Path("outputs").mkdir(exist_ok=True)

results = pd.DataFrame({
    "week": df["week"].iloc[split:].values,
    "actual": y_test.values,
    "prediction": predictions,
    "baseline": baseline
})

results["target_week"] = (
    results["week"] + pd.Timedelta(days=7)
)

results.to_csv(
    "outputs/model_predictions.csv",
    index=False
)

# Gerçek ve tahmin edilen satışları çiz
plt.figure(figsize=(12, 5))

plt.plot(
    results["target_week"],
    results["actual"],
    label="Gerçek Satış",
    marker="o"
)

plt.plot(
    results["target_week"],
    results["prediction"],
    label="Linear Regression Tahmini",
    marker="x"
)

plt.title("SmartStock AI - Gerçek ve Tahmin Edilen Satışlar")
plt.xlabel("Hafta")
plt.ylabel("Satış Miktarı")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "outputs/model_comparison.png",
    dpi=300
)

plt.show()
