
import pandas as pd
import numpy as np

from sklearn.model_selection import TimeSeriesSplit
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.metrics import mean_absolute_error

df = pd.read_csv(
    "data/smartstock_model_data.csv",
    parse_dates=["week"]
).sort_values("week").reset_index(drop=True)

features = [
    "lag_1",
    "lag_2",
    "lag_4",
    "rolling_mean_4"
]

X = df[features]
y = df["target_next_week"]

# İlk %80: model seçimi
# Son %20: dokunulmamış nihai test dönemi
split = int(len(df) * 0.8)

X_dev = X.iloc[:split]
y_dev = y.iloc[:split]

tscv = TimeSeriesSplit(n_splits=4)

results = []

for fold, (train_idx, val_idx) in enumerate(
    tscv.split(X_dev), start=1
):
    X_train = X_dev.iloc[train_idx]
    X_val = X_dev.iloc[val_idx]

    y_train = y_dev.iloc[train_idx]
    y_val = y_dev.iloc[val_idx]

    models = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(
            n_estimators=200,
            max_depth=5,
            min_samples_leaf=3,
            random_state=42,
            n_jobs=-1
        )
    }

    # Basit referans yöntem
    baseline = X_val["rolling_mean_4"].to_numpy()

    results.append({
        "fold": fold,
        "model": "4 Haftalık Ortalama",
        "MAE": mean_absolute_error(y_val, baseline)
    })

    for name, model in models.items():
        model.fit(X_train, y_train)

        predictions = np.maximum(
            model.predict(X_val), 0
        )

        results.append({
            "fold": fold,
            "model": name,
            "MAE": mean_absolute_error(
                y_val, predictions
            )
        })

results_df = pd.DataFrame(results)

print("\nDönem bazında sonuçlar:")
print(
    results_df.pivot(
        index="fold",
        columns="model",
        values="MAE"
    ).round(2)
)

print("\nOrtalama doğrulama MAE:")
print(
    results_df.groupby("model")["MAE"]
    .mean()
    .sort_values()
    .round(2)
)
