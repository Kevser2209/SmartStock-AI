
import pandas as pd
from pathlib import Path

DATA_DIR = Path("data")
PRODUCT_CODE = "84987"

print("Veri seti hazırlanıyor...")

sheets = pd.read_excel(
    DATA_DIR / "online_retail_II.xlsx",
    sheet_name=None
)

df = pd.concat(sheets.values(), ignore_index=True)

df["StockCode"] = df["StockCode"].astype(str).str.strip()
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Geçerli satışları seç
sales = df[
    (df["StockCode"] == PRODUCT_CODE) &
    (df["Quantity"] > 0) &
    (df["Price"] > 0) &
    (~df["Invoice"].astype(str).str.startswith("C"))
].copy()

# Haftalık satışları hesapla
weekly = (
    sales.set_index("InvoiceDate")["Quantity"]
    .resample("W-SUN")
    .sum()
    .rename("quantity")
    .to_frame()
)
# Eksik başlangıç ve bitiş haftalarını çıkar
weekly = weekly.iloc[1:-1].copy()

print("\nTam haftalar kullanıldı.")
print("İlk hafta:", weekly.index.min())
print("Son hafta:", weekly.index.max())
print("Toplam hafta:", len(weekly))

print("\nİlk 5 hafta:")
print(weekly.head())

print("\nSon 5 hafta:")
print(weekly.tail())

print("\nHaftalık veri aralığı:")
print(weekly.index.min())
print(weekly.index.max())

# Tamamlanan haftanın satışları biliniyor
weekly["lag_1"] = weekly["quantity"]
weekly["lag_2"] = weekly["quantity"].shift(1)
weekly["lag_4"] = weekly["quantity"].shift(3)

# Son 4 tamamlanmış haftanın ortalaması
weekly["rolling_mean_4"] = (
    weekly["quantity"]
    .rolling(window=4)
    .mean()
)

# Tahmin edilecek gelecek hafta
weekly["target_next_week"] = (
    weekly["quantity"].shift(-1)
)

# Model için hedefi bilinen haftaları hazırla
model_data = weekly.dropna().reset_index()
model_data = model_data.rename(
    columns={"InvoiceDate": "week"}
)

# Gelecek hafta tahmini için son tamamlanan haftayı sakla
latest_week = weekly.dropna(
    subset=["lag_1", "lag_2", "lag_4", "rolling_mean_4"]
).tail(1).reset_index()

latest_week = latest_week.rename(
    columns={"InvoiceDate": "week"}
)

latest_week.to_csv(
    DATA_DIR / "smartstock_latest_week.csv",
    index=False
)

# CSV dosyasını kaydet
output = DATA_DIR / "smartstock_model_data.csv"
model_data.to_csv(output, index=False)

print("\nModel veri seti oluşturuldu!")
print("Satır sayısı:", len(model_data))
print("Sütun sayısı:", len(model_data.columns))
print("\nİlk 5 satır:")
print(model_data.head())
print("\nKaydedilen dosya:", output)
