<h1 align="center">📦 SmartStock AI</h1>

<p align="center">
  <strong>AI-Powered Sales Forecasting & Inventory Management System</strong>
</p>

<p align="center">
  Yapay zeka destekli satış tahmini ve akıllı stok yönetim sistemi.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white">
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white">
  <img src="https://img.shields.io/badge/Machine_Learning-2563EB?style=for-the-badge">
</p>

---

## 📌 Proje Hakkında

SmartStock AI, geçmiş satış verilerini analiz ederek gelecek haftanın satış miktarını tahmin eden ve işletmelerin stok planlama süreçlerini destekleyen bir karar destek uygulamasıdır.

Proje, TNC Python ve Yapay Zeka eğitimi kapsamında uçtan uca bir veri analizi ve makine öğrenmesi uygulaması olarak geliştirilmiştir.

Temel amaç, geçmiş satış hareketlerinden yararlanarak stok yetersizliği ve gereksiz stok birikimi risklerini azaltmaya yönelik sipariş önerileri oluşturmaktır.

---

## 🖥️ Uygulama Arayüzü

Streamlit ile geliştirilen modern ve interaktif stok yönetim paneli, satış tahminlerini ve stok planlama sonuçlarını kullanıcıya sunmaktadır.

### Ana Kontrol Paneli

Satış tahminleri, mevcut stok bilgisi ve önerilen sipariş miktarı.

<p align="center">
  <img src="screenshots/dashboard.png" alt="SmartStock AI Dashboard" width="100%">
</p>

### Haftalık Satış ve Trend Analizi

<table>
  <tr>
    <th width="50%">Haftalık Satış Analizi</th>
    <th width="50%">Satış Trend Analizi</th>
  </tr>
  <tr>
    <td>
      <img src="screenshots/sales_analysis.png" alt="Sütun Grafiği" width="100%">
    </td>
    <td>
      <img src="screenshots/trend_analysis.png" alt="Trend Grafiği" width="100%">
    </td>
  </tr>
  <tr>
    <td>Geçmiş haftalara ait satış miktarlarının sütun grafik ile gösterimi.</td>
    <td>Haftalık satış miktarları ve 4 haftalık hareketli ortalamanın karşılaştırılması.</td>
  </tr>
</table>

### Stok Planlama Özeti

Beklenen satış, mevcut stok, güvenlik stoku, hedef stok ve önerilen sipariş miktarının hesaplanması.

<p align="center">
  <img src="screenshots/stock_planning.png" alt="Stok Planlama Özeti" width="100%">
</p>

### Dashboard Özellikleri

- Random Forest satış tahmini
- Hareketli ortalama satış tahmini
- Mevcut stok bilgisi
- Dinamik güvenlik stoku oranı
- Otomatik sipariş önerisi
- İnteraktif çizgi, sütun ve trend grafikleri
- Satış istatistikleri
- Stok planlama özeti
- Stok yeterlilik uyarıları

---

## 🎯 Projenin Amaçları

- Gerçek satış verilerinin analiz edilmesi
- Haftalık ürün talebinin tahmin edilmesi
- Makine öğrenmesi modellerinin uygulanması
- Tahmin yöntemlerinin performans karşılaştırması
- Güvenlik stoku hesaplanması
- Optimum stok seviyesine yönelik öneriler oluşturulması
- Kullanıcı dostu bir karar destek paneli geliştirilmesi

## ✨ Temel Özellikler

| Özellik | Açıklama |
|---|---|
| Veri Ön İşleme | Satış verilerinin temizlenmesi ve hazırlanması |
| Keşifsel Veri Analizi | Satış hareketlerinin ve istatistiklerin incelenmesi |
| Uç Değer Analizi | IQR yöntemi ile olağan dışı satışların tespit edilmesi |
| Feature Engineering | Geçmiş satışlardan model özelliklerinin oluşturulması |
| Makine Öğrenmesi | Random Forest ile haftalık satış tahmini |
| Hareketli Ortalama | Geçmiş dört haftaya dayalı satış tahmini |
| Model Karşılaştırması | MAE, RMSE ve R² metrikleri ile değerlendirme |
| Stok Planlama | Güvenlik stoku ve hedef stok hesaplama |
| Sipariş Önerisi | İhtiyaç duyulan sipariş miktarının hesaplanması |
| Veri Görselleştirme | İnteraktif satış grafikleri |
| Dashboard | Modern Streamlit kullanıcı arayüzü |

---

## 🛠️ Kullanılan Teknolojiler

| Teknoloji | Kullanım Amacı |
|---|---|
| Python | Uygulama geliştirme |
| Pandas | Veri işleme ve analiz |
| NumPy | Sayısal hesaplamalar |
| Scikit-learn | Makine öğrenmesi |
| Random Forest | Satış tahmini |
| Streamlit | Kullanıcı arayüzü |
| Plotly | İnteraktif veri görselleştirme |
| Joblib | Model kaydetme ve yükleme |
| OpenPyXL | Excel dosyalarını okuma |
| Jupyter Notebook | Veri analizi çalışmaları |

---

## 📊 Veri Seti

Projede UCI Machine Learning Repository tarafından sunulan Online Retail II veri seti kullanılmıştır.

| Veri Seti Bilgisi | Açıklama |
|---|---|
| Veri seti | Online Retail II |
| Kaynak | UCI Machine Learning Repository |
| Dönem | 2009–2011 |
| Veri türü | Gerçek perakende işlem kayıtları |
| Analiz edilen ürün kodu | 84987 |
| Tahmin sıklığı | Haftalık |

### License and Citation

| | |
|---|---|
| Dataset | Online Retail II |
| Creator | Daqing Chen |
| License | [Creative Commons Attribution 4.0 International (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/) |
| Source | [UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/502/online+retail+ii) |
| DOI | [10.24432/C5CG6D](https://doi.org/10.24432/C5CG6D) |

**Official citation**

Chen, D. (2012). Online Retail II [Dataset]. UCI Machine Learning Repository. https://doi.org/10.24432/C5CG6D

This license applies to the Online Retail II dataset. It is not a license for the SmartStock AI source code.

Ham `data/online_retail_II.xlsx` dosyası bu repository içinde yer almaz. Paylaşılan `data/smartstock_model_data.csv` ve `data/smartstock_latest_week.csv` dosyaları, ürün kodu 84987 için filtreleme, haftalık toplulaştırma ve feature engineering sonrasında üretilmiştir. Temizlik adımları aşağıda, özellik tanımları Feature Engineering bölümündedir.

### Veri Temizleme

Model geliştirme öncesinde aşağıdaki işlemler uygulanmıştır:

- Eksik değerlerin incelenmesi
- Negatif ve sıfır miktarlı kayıtların filtrelenmesi
- Negatif ve sıfır fiyatlı kayıtların filtrelenmesi
- İptal edilen faturaların çıkarılması
- Ürün kodlarının standartlaştırılması
- Tarih bilgilerinin düzenlenmesi
- Satışların haftalık olarak gruplandırılması
- Uç değerlerin tespit edilmesi

Tespit edilen yüksek satış değerleri, gerçek talep hareketlerini temsil edebileceği için otomatik olarak veri setinden çıkarılmamıştır.

---

## 🔍 Haftalık Satış Analizi

Model verisindeki haftalar ve son tamamlanan hafta üzerinden elde edilen istatistikler:

| İstatistik | Değer |
|---|---:|
| İncelenen hafta | 101 |
| Toplam satış | 7.915 adet |
| Haftalık ortalama | 78,37 adet |
| Medyan satış | 50 adet |
| Standart sapma | 80,26 |
| En düşük haftalık satış | 0 adet |
| En yüksek haftalık satış | 493 adet |
| Sıfır satış yapılan hafta | 2 |
| Tespit edilen uç değer | 10 |

Satış miktarlarındaki yüksek değişkenlik, talep tahminini zorlaştıran temel faktörlerden biridir.

---

## 🧠 Makine Öğrenmesi

### Random Forest Regressor

Random Forest algoritması, geçmiş haftaların satış miktarlarından yararlanarak bir sonraki haftanın satış miktarını tahmin etmek amacıyla kullanılmıştır.

### Feature Engineering

| Özellik | Açıklama |
|---|---|
| `lag_1` | Tahminden önceki son haftanın satışı |
| `lag_2` | İki hafta önceki satış |
| `lag_4` | Dört hafta önceki satış |
| `rolling_mean_4` | Son dört haftanın satış ortalaması |
| `target_next_week` | Tahmin edilecek haftanın satışı |

Model eğitiminde hedef değişken olarak `target_next_week` kullanılmıştır.

### Eğitim ve Test Ayrımı

Veriler zaman serisi yapısına uygun olarak kronolojik biçimde ayrılmıştır.

| Veri Grubu | Hafta Sayısı | Oran |
|---|---:|---:|
| Toplam model kaydı | 100 | %100 |
| Eğitim verisi | 80 | %80 |
| Test verisi | 20 | %20 |

Veriler rastgele karıştırılmamıştır.

---

## 📈 Model Performansı

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| 4 Haftalık Hareketli Ortalama | **34,01** | 55,06 | -0,038 |
| Random Forest Regressor | 36,76 | **52,49** | **0,056** |

### Performans Metrikleri

| Metrik | Açıklama |
|---|---|
| MAE | Ortalama mutlak tahmin hatası |
| RMSE | Hata kareleri ortalamasının karekökü |
| R² | Modelin verideki değişkenliği açıklama düzeyi |

### Değerlendirme

Random Forest modeli RMSE ve R² metriklerinde daha iyi sonuç vermiştir.

Ancak dört haftalık hareketli ortalama yöntemi, MAE metriğinde daha düşük tahmin hatası göstermiştir.

Stok planlamasında ortalama mutlak tahmin hatası önceliklendirildiği için mevcut uygulamada dört haftalık hareketli ortalama esas alınmaktadır.

Random Forest tahmini alternatif bir tahmin yöntemi olarak kullanıcıya sunulmaktadır.

Her iki yöntemin de R² değerlerinin düşük olması, satış miktarlarındaki değişkenliğin tahmin edilmesinde sınırlılıklar bulunduğunu göstermektedir.

---

## 📦 Stok Planlama Algoritması

Uygulama, tahmin edilen satış miktarı ve kullanıcının belirlediği güvenlik stoku oranına göre sipariş ihtiyacını hesaplamaktadır.

### 1. Güvenlik Stoku

```text
Güvenlik Stoku = Beklenen Satış × Güvenlik Oranı / 100
```

Sonuç bir üst tam sayıya yuvarlanır.

### 2. Hedef Stok

```text
Hedef Stok = Beklenen Satış + Güvenlik Stoku
```

### 3. Önerilen Sipariş

```text
Önerilen Sipariş = max(0, Hedef Stok - Mevcut Stok)
```

### Örnek Uygulama Sonucu

**Tahmin haftası:** 11.12.2011

| Parametre | Sonuç |
|---|---:|
| Ürün kodu | 84987 |
| Random Forest tahmini | 68 adet |
| 4 haftalık ortalama tahmini | 90 adet |
| Beklenen satış | 90 adet |
| Mevcut stok | 50 adet |
| Güvenlik stoku oranı | %20 |
| Güvenlik stoku | 18 adet |
| Hedef stok | 108 adet |
| Önerilen sipariş | **58 adet** |

---

## 🔄 Proje İş Akışı

```mermaid
flowchart TD
    A[Online Retail II Veri Seti] --> B[Veri Temizleme]
    B --> C[Haftalık Satış Analizi]
    C --> D[Feature Engineering]
    D --> E[Model Eğitimi]
    E --> F[Model Değerlendirme]
    F --> G[Satış Tahmini]
    G --> H[Stok Planlama]
    H --> I[Streamlit Dashboard]
```

---

## 📁 Proje Dosya Yapısı

```text
SmartStock-AI/
│
├── data/
│   ├── online_retail_II.xlsx
│   ├── smartstock_model_data.csv
│   ├── smartstock_latest_week.csv
│   └── warehouse_demand_weekly.csv
│
├── models/
│   └── smartstock_random_forest.pkl
│
├── notebooks/
│
├── outputs/
│   └── weekly_sales_outliers.csv
│
├── screenshots/
│   ├── dashboard.png
│   ├── sales_analysis.png
│   ├── trend_analysis.png
│   └── stock_planning.png
│
├── analyze_data.py
├── analyze_weekly_sales.py
├── inspect_data.py
├── select_product.py
├── product_analysis.py
├── prepare_model_data.py
├── train_model.py
├── train_random_forest.py
├── evaluate_models.py
├── final_model.py
├── app.py
├── requirements.txt
└── README.md
```

### Dosya Açıklamaları

| Dosya | Görevi |
|---|---|
| `inspect_data.py` | Ham veri setinin incelenmesi |
| `analyze_data.py` | Veri analizi ve veri kalitesi kontrolü |
| `select_product.py` | Analiz edilecek ürünün seçilmesi |
| `product_analysis.py` | Ürün bazlı satış analizi |
| `analyze_weekly_sales.py` | Haftalık satış ve uç değer analizi |
| `prepare_model_data.py` | Model verisinin hazırlanması |
| `train_model.py` | Model geliştirme çalışmaları |
| `train_random_forest.py` | Random Forest model eğitimi |
| `evaluate_models.py` | Tahmin yöntemlerinin değerlendirilmesi |
| `final_model.py` | Nihai tahmin ve stok planlama işlemleri |
| `app.py` | Streamlit kullanıcı arayüzü |
| `requirements.txt` | Proje bağımlılıkları |
| `data/warehouse_demand_weekly.csv` | Eğitim amaçlı sentetik veri; gerçek işletme verisi içermez |

---

## ⚙️ Kurulum ve Çalıştırma

### 1. Sanal Ortam Oluşturma

```bash
python3 -m venv .venv
```

**macOS / Linux:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 2. Gerekli Kütüphaneleri Yükleme

```bash
pip install -r requirements.txt
```

### 3. Veri Setini Hazırlama

Online Retail II veri setini indirerek `data` klasörüne `online_retail_II.xlsx` adıyla ekleyin.

```bash
python prepare_model_data.py
```

### 4. Modeli Eğitme

```bash
python final_model.py
```

### 5. Uygulamayı Başlatma

```bash
python -m streamlit run app.py
```

Uygulama tarayıcı üzerinden kullanılabilir.

---

## 🧪 Fonksiyon Testleri

| Test Senaryosu | Mevcut Stok | Güvenlik Oranı | Sipariş Önerisi |
|---|---:|---:|---:|
| Normal stok senaryosu | 50 | %20 | 58 adet |
| Hedefe yakın stok | 100 | %20 | 8 adet |
| Yeterli stok | 150 | %20 | 0 adet |
| Artırılmış güvenlik oranı | 50 | %30 | 67 adet |

Stok miktarı ve güvenlik oranı değiştirildiğinde sipariş önerisi dinamik olarak güncellenmektedir.

---

## ⚠️ Projenin Sınırlamaları

- Model tek bir ürün üzerinden geliştirilmiştir.
- Tahminler geçmiş satış verilerine dayanmaktadır.
- Kampanya, tedarik süresi ve dış talep faktörleri modele dahil edilmemiştir.
- Performans değerlendirmesi 20 haftalık test dönemi üzerinden gerçekleştirilmiştir.
- Güvenlik stoku kullanıcı tarafından belirlenen sabit bir yüzdeye göre hesaplanmaktadır.
- Tahminler güncel satışları değil, tarihsel veri setinin devamındaki haftayı temsil etmektedir.
- Uygulama eğitim amaçlı bir karar destek prototipidir.

---

## 🚀 Gelecekteki Geliştirmeler

- [ ] Çoklu ürün desteği
- [ ] Ürün bazlı dinamik tahmin modelleri
- [ ] Tedarik süresine dayalı stok planlama
- [ ] ERP sistemleri ile entegrasyon
- [ ] Satın alma siparişi oluşturma
- [ ] Gerçek zamanlı veri entegrasyonu
- [ ] Gelişmiş talep tahmin algoritmaları

---

## 👩‍💻 Geliştirici

**Kevser Ünaldı**

Software Engineer

**İlgi Alanları**

- Artificial Intelligence
- Machine Learning
- Python Development
- ERP Systems
- SAP ABAP
- Business Process Management

[![GitHub](https://img.shields.io/badge/GitHub-Kevser2209-181717?style=for-the-badge&logo=github)](https://github.com/Kevser2209)

---

## 🎓 Eğitim

**TNC — Python ve Yapay Zeka Eğitimi**

Uçtan Uca Yapay Zeka Projesi: Veriden Tahmine

---

<p align="center">
  <strong>SmartStock AI | 2026</strong>
</p>

<p align="center">
  AI-Powered Sales Forecasting & Inventory Management System
</p> 