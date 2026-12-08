
import pandas as pd

file_path = "data/online_retail_II.xlsx"

print("Veriler okunuyor...")

sheets = pd.read_excel(file_path, sheet_name=None)
df = pd.concat(sheets.values(), ignore_index=True)

# Tarihleri düzenle
df["InvoiceDate"] = pd.to_datetime(df["InvoiceDate"])

# Geçerli satışları ayır
sales = df[
    (df["Quantity"] > 0) &
    (df["Price"] > 0) &
    (~df["Invoice"].astype(str).str.startswith("C")) &
    (df["Description"].notna())
].copy()

# Ürün bazında haftalık satışları hesapla
sales["week"] = sales["InvoiceDate"].dt.to_period("W-SUN")

weekly = (
    sales.groupby(["StockCode", "week"])["Quantity"]
    .sum()
    .reset_index()
)

# Ürünlerin satış görülen hafta sayısı
product_weeks = (
    weekly.groupby("StockCode")["week"]
    .nunique()
    .sort_values(ascending=False)
)

print("\nEn fazla haftada satış görülen 15 ürün:")
print(product_weeks.head(15))

print("\nEn az 80 farklı haftada satılan ürün sayısı:")
print((product_weeks >= 80).sum())
