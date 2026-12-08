
import pandas as pd

file_path = "data/online_retail_II.xlsx"
product_code = "84987"

print("Veriler okunuyor...")

sheets = pd.read_excel(file_path, sheet_name=None)
df = pd.concat(sheets.values(), ignore_index=True)

# Ürün kodlarını metne dönüştür
df["StockCode"] = df["StockCode"].astype(str).str.strip()

# Seçilen ürünün bütün kayıtları
product = df[df["StockCode"] == product_code].copy()

# Ürün açıklamalarını incele
print("\nÜrün açıklamaları:")
print(product["Description"].value_counts().head(10))

# Geçerli satışları ayır
sales = product[
    (product["Quantity"] > 0) &
    (product["Price"] > 0) &
    (~product["Invoice"].astype(str).str.startswith("C"))
].copy()

sales["InvoiceDate"] = pd.to_datetime(
    sales["InvoiceDate"]
)

# Haftalık satış miktarlarını hesapla
weekly = (
    sales.set_index("InvoiceDate")["Quantity"]
    .resample("W-SUN")
    .sum()
)

print("\nToplam satış miktarı:", sales["Quantity"].sum())
print("Haftalık gözlem sayısı:", len(weekly))
print("Ortalama haftalık satış:", round(weekly.mean(), 2))
print("En düşük haftalık satış:", weekly.min())
print("En yüksek haftalık satış:", weekly.max())
print("Satış olmayan hafta sayısı:", (weekly == 0).sum())

print("\nİlk 10 hafta:")
print(weekly.head(10))

import matplotlib.pyplot as plt
from pathlib import Path

# Grafiklerin kaydedileceği klasör
Path("outputs").mkdir(exist_ok=True)

plt.figure(figsize=(14, 6))

plt.plot(
    weekly.index,
    weekly.values,
    color="royalblue",
    linewidth=1.8,
    label="Haftalık Satış"
)

plt.axhline(
    weekly.mean(),
    color="red",
    linestyle="--",
    label=f"Ortalama: {weekly.mean():.2f}"
)

plt.title("SmartStock AI - Haftalık Ürün Satış Analizi")
plt.xlabel("Tarih")
plt.ylabel("Satış Miktarı (Adet)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()

plt.savefig(
    "outputs/weekly_sales.png",
    dpi=300
)

plt.show()
