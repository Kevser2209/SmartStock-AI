
import pandas as pd

file_path = "data/online_retail_II.xlsx"

# Excel dosyasındaki iki yılı oku
print("Veri seti okunuyor, lütfen bekleyin...")

sheets = pd.read_excel(
    file_path,
    sheet_name=None
)

df = pd.concat(
    sheets.values(),
    ignore_index=True
)

print("\nToplam satır:", len(df))
print("Toplam sütun:", len(df.columns))

print("\nSütun isimleri:")
print(df.columns.tolist())

print("\nEksik değerler:")
print(df.isnull().sum())

print("\nFarklı ürün sayısı:")
print(df["StockCode"].nunique())

print("\nTarih aralığı:")
print(df["InvoiceDate"].min())
print(df["InvoiceDate"].max())

print("\nNegatif veya sıfır miktarlı kayıt:")
print((df["Quantity"] <= 0).sum())

print("\nNegatif veya sıfır fiyatlı kayıt:")
print((df["Price"] <= 0).sum())

print("\nTekrarlanan satır sayısı:")
print(df.duplicated().sum())

