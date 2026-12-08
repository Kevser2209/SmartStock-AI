import joblib
from pathlib import Path
import pandas as pd
import numpy as np

from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

# Hazırladığımız veri setini oku
df = pd.read_csv(
    "data/smartstock_model_data.csv",
    parse_dates=["week"]
).sort_values("week").reset_index(drop=True)

# Modelin kullanacağı özellikler
features = [
    "lag_1",
    "lag_2",
    "lag_4",
    "rolling_mean_4"
]

X = df[features]
y = df["target_next_week"]

# Son %20'yi test için ayır
split = int(len(df) * 0.8)

X_train = X.iloc[:split]
X_test = X.iloc[split:]

y_train = y.iloc[:split]
y_test = y.iloc[split:]

print("Eğitim haftası:", len(X_train))
print("Test haftası:", len(X_test))

# Referans: Son 4 haftanın ortalaması
baseline_predictions = X_test["rolling_mean_4"].to_numpy()

# Random Forest modeli
model = RandomForestRegressor(
    n_estimators=200,
    max_depth=5,
    min_samples_leaf=3,
    random_state=42,
    n_jobs=-1
)

model.fit(X_train, y_train)

predictions = np.maximum(model.predict(X_test), 0)

# Performans karşılaştırması
for name, pred in [
    ("4 Haftalık Ortalama", baseline_predictions),
    ("Random Forest", predictions)
]:
    print(f"\n{name}")
    print("MAE:", round(mean_absolute_error(y_test, pred), 2))
    print("RMSE:", round(np.sqrt(mean_squared_error(y_test, pred)), 2))
    print("R²:", round(r2_score(y_test, pred), 3))



# ==========================================
# GELECEK HAFTA SATIS TAHMINI
# ==========================================

# Tum verilerle nihai modeli egit
final_model = RandomForestRegressor(
    n_estimators=200,
    max_depth=5,
    min_samples_leaf=3,
    random_state=42,
    n_jobs=-1
)

final_model.fit(X, y)

# Eğitilen modeli kaydet
MODEL_DIR = Path("models")
MODEL_DIR.mkdir(exist_ok=True)

joblib.dump(
    final_model,
    MODEL_DIR / "smartstock_random_forest.pkl"
)

print("Random Forest modeli başarıyla kaydedildi!")


# Son tamamlanan haftanın verilerini oku
latest_week = pd.read_csv(
    "data/smartstock_latest_week.csv",
    parse_dates=["week"]
)

# Tahmin için gerekli özellikleri al
latest_features = latest_week[features]

# Tahmin edilecek haftayı hesapla
forecast_week = latest_week["week"].iloc[-1] + pd.Timedelta(weeks=1)

print("Son tamamlanan hafta:", latest_week["week"].iloc[-1].date())
print("Tahmin edilecek hafta:", forecast_week.date())


# Random Forest ile gelecek haftayi tahmin et
rf_forecast = max(
    0,
    final_model.predict(latest_features)[0]
)

# 4 haftalik ortalama tahmini
baseline_forecast = max(
    0,
    latest_features["rolling_mean_4"].iloc[0]
)

# Dogrulamada en iyi MAE sonucunu veren yontem
selected_forecast = baseline_forecast

print("\n========== SMARTSTOCK AI ==========")
print("Urun kodu: 84987")

print(
    "Random Forest tahmini:",
    round(rf_forecast)
)

print(
    "4 haftalik ortalama tahmini:",
    round(baseline_forecast)
)

print(
    "Secilen satis tahmini:",
    round(selected_forecast)
)

print("===================================")


# ==========================================
# STOK PLANLAMA VE SIPARIS ONERISI
# ==========================================

import math

# Ornek senaryo parametreleri
current_stock = 50
safety_stock_rate = 0.20

# Beklenen satis miktari
expected_sales = max(0, math.ceil(selected_forecast))

# Guvenlik stogu
safety_stock = math.ceil(
    expected_sales * safety_stock_rate
)

# Hedef stok miktari
target_stock = expected_sales + safety_stock

# Onerilen siparis miktari
recommended_order = max(
    0,
    target_stock - current_stock
)

print("\n========== STOK PLANLAMA ==========")
print("Urun kodu: 84987")
print("Mevcut stok:", current_stock, "adet")
print("Beklenen satis:", expected_sales, "adet")
print("Guvenlik stogu:", safety_stock, "adet")
print("Hedef stok:", target_stock, "adet")
print("Onerilen siparis:", recommended_order, "adet")
print("===================================")


# ==========================================
# TAHMIN TARIHI KONTROLU
# ==========================================

last_model_week = df["week"].iloc[-1]

print("\n========== TARIH KONTROLU ==========")
print("Son model satirinin haftasi:", last_model_week.date())
print("Bu satirin hedef haftasi:",
      (last_model_week + pd.Timedelta(weeks=1)).date())

print("\nSon model satirinin ozellikleri:")
print(latest_features.to_string(index=False))

print("===================================")

