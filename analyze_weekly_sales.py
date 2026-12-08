
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")
OUTPUT_DIR = Path("outputs")

OUTPUT_DIR.mkdir(exist_ok=True)

# Haftalık satış verilerini oku
df = pd.read_csv(
    DATA_DIR / "smartstock_model_data.csv",
    parse_dates=["week"]
)

# Son tamamlanan haftayı da analize dahil et
latest_week = pd.read_csv(
    DATA_DIR / "smartstock_latest_week.csv",
    parse_dates=["week"]
)

df = pd.concat(
    [df, latest_week],
    ignore_index=True
)

df = (
    df.drop_duplicates(subset=["week"])
    .sort_values("week")
    .reset_index(drop=True)
)

sales = df["quantity"]

print("\n========== SMARTSTOCK AI ==========")
print("Ürün kodu: 84987")
print("HAFTALIK SATIŞ ANALİZİ")

# Temel istatistikler
print("\n--- Temel İstatistikler ---")
print("İncelenen hafta:", len(df))
print("Ortalama satış:", round(sales.mean(), 2))
print("Medyan satış:", sales.median())
print("Standart sapma:", round(sales.std(), 2))
print("En düşük satış:", sales.min())
print("En yüksek satış:", sales.max())
print("Toplam satış:", sales.sum())
print("Sıfır satış yapılan hafta:", (sales == 0).sum())

# En yüksek satış yapılan haftalar
print("\n--- En Yüksek Satış Yapılan 10 Hafta ---")
print(
    df.nlargest(10, "quantity")[
        ["week", "quantity"]
    ].to_string(index=False)
)

# IQR yöntemi ile uç değer analizi
Q1 = sales.quantile(0.25)
Q3 = sales.quantile(0.75)
IQR = Q3 - Q1

lower_bound = Q1 - 1.5 * IQR
upper_bound = Q3 + 1.5 * IQR

outliers = df[
    (sales < lower_bound) |
    (sales > upper_bound)
]

print("\n--- Uç Değer Analizi ---")
print("Alt sınır:", round(lower_bound, 2))
print("Üst sınır:", round(upper_bound, 2))
print("Uç değer sayısı:", len(outliers))

print(
    outliers[["week", "quantity"]]
    .to_string(index=False)
)

# Analiz sonuçlarını kaydet
output_path = OUTPUT_DIR / "weekly_sales_outliers.csv"

outliers[["week", "quantity"]].to_csv(
    output_path,
    index=False
)

print("\nAnaliz tamamlandı!")
print("Rapor kaydedildi:", output_path)
