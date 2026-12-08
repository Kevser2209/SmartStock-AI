
import pandas as pd

# Veri setimizin dosya yolu
file_path = "data/online_retail_II.xlsx"

# Excel dosyasındaki sayfaları kontrol et
excel = pd.ExcelFile(file_path)

print("Excel sayfaları:", excel.sheet_names)

# İlk sayfadan 5 satır oku
df = pd.read_excel(file_path, sheet_name=0, nrows=5)

print("\nSütun isimleri:")
print(df.columns.tolist())

print("\nİlk 5 kayıt:")
print(df.to_string(index=False))

print("\nVeri tipleri:")
print(df.dtypes)
