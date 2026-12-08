
import streamlit as st
import pandas as pd
import joblib
import math
import plotly.graph_objects as go

from pathlib import Path

# ==========================================
# SAYFA AYARLARI
# ==========================================

st.set_page_config(
    page_title="SmartStock AI",
    page_icon="📦",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ==========================================
# TASARIM VE CSS
# ==========================================

st.markdown("""
<style>

.stApp {
    background-color: #0E1420;
    color: #F1F5F9;
}

[data-testid="stSidebar"] {
    background-color: #151D2B;
    border-right: 1px solid #293548;
}

[data-testid="stHeader"] {
    background-color: #0E1420;
}

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 2rem;
    max-width: 1500px;
}

h1, h2, h3 {
    color: #F1F5F9 !important;
}

[data-testid="stMetric"] {
    background: linear-gradient(
        135deg, #1B2638, #151D2B
    );
    border: 1px solid #2A374A;
    border-radius: 14px;
    padding: 20px;
    min-height: 115px;
}

[data-testid="stMetricLabel"] {
    color: #A8B8CD;
}

[data-testid="stMetricValue"] {
    color: #F1F5F9;
}

.dashboard-subtitle {
    color: #94A3B8;
    font-size: 16px;
    margin-bottom: 25px;
}

.section-title {
    font-size: 23px;
    font-weight: 650;
    color: #F1F5F9;
    margin-top: 25px;
    margin-bottom: 18px;
}

.summary-panel {
    background-color: #151D2B;
    border: 1px solid #2A374A;
    border-radius: 14px;
    padding: 22px;
    margin-top: 10px;
    overflow-x: auto;
}

.summary-grid {
    display: grid;
    grid-template-columns: repeat(6, minmax(125px, 1fr));
    gap: 15px;
}

.summary-item {
    padding: 12px;
    border-right: 1px solid #2A374A;
}

.summary-label {
    font-size: 13px;
    color: #94A3B8;
    margin-bottom: 10px;
}

.summary-value {
    font-size: 23px;
    font-weight: 700;
    color: #F1F5F9;
}

.order-item {
    background-color: #10352E;
    border: 1px solid #176B53;
    border-radius: 10px;
    padding: 15px;
}

.order-value {
    font-size: 26px;
    font-weight: 700;
    color: #4ADE80;
}

@media (max-width: 1000px) {
    .summary-grid {
        grid-template-columns: repeat(3, 1fr);
    }
}

@media (max-width: 600px) {
    .summary-grid {
        grid-template-columns: repeat(2, 1fr);
    }
}

</style>
""", unsafe_allow_html=True)

# ==========================================
# DOSYA YOLLARI
# ==========================================

BASE_DIR = Path(__file__).parent

DATA_PATH = (
    BASE_DIR / "data" / "smartstock_model_data.csv"
)

LATEST_PATH = (
    BASE_DIR / "data" / "smartstock_latest_week.csv"
)

MODEL_PATH = (
    BASE_DIR / "models" / "smartstock_random_forest.pkl"
)

# ==========================================
# VERİ VE MODEL YÜKLEME
# ==========================================

@st.cache_resource
def load_model(file_version):
    return joblib.load(MODEL_PATH)


@st.cache_data
def load_data(file_version):
    return pd.read_csv(
        DATA_PATH,
        parse_dates=["week"]
    )


@st.cache_data
def load_latest_week(file_version):
    return pd.read_csv(
        LATEST_PATH,
        parse_dates=["week"]
    )


try:
    df = load_data(DATA_PATH.stat().st_mtime)

    latest_df = load_latest_week(
        LATEST_PATH.stat().st_mtime
    )

    model = load_model(
        MODEL_PATH.stat().st_mtime
    )

except Exception as error:
    st.error(f"Veri veya model yüklenemedi: {error}")
    st.stop()


df = df.sort_values("week").reset_index(drop=True)

latest_week = (
    latest_df.sort_values("week").iloc[-1]
)

# ==========================================
# SOL MENÜ
# ==========================================

st.sidebar.title("📦 SmartStock AI")

st.sidebar.caption(
    "Akıllı Stok Yönetim Sistemi"
)

st.sidebar.divider()

st.sidebar.header("⚙️ Stok Ayarları")

st.sidebar.write("**Ürün Kodu:** 84987")

current_stock = st.sidebar.number_input(
    "Mevcut Stok",
    min_value=0,
    value=50,
    step=1
)

safety_ratio = st.sidebar.slider(
    "Güvenlik Stoku Oranı (%)",
    min_value=0,
    max_value=100,
    value=20
)

st.sidebar.divider()

st.sidebar.success("Tahmin modelleri yüklendi.")

st.sidebar.caption(
    "Model: Random Forest Regressor"
)

st.sidebar.caption(
    "Veri seti: Online Retail II"
)

# ==========================================
# SATIŞ TAHMİNLERİ
# ==========================================

features = [
    "lag_1",
    "lag_2",
    "lag_4",
    "rolling_mean_4"
]

X_next = pd.DataFrame(
    [[latest_week[col] for col in features]],
    columns=features
)

rf_prediction = max(
    0,
    round(float(model.predict(X_next)[0]))
)

baseline_prediction = max(
    0,
    round(float(latest_week["rolling_mean_4"]))
)

expected_sales = baseline_prediction

forecast_date = (
    latest_week["week"] + pd.Timedelta(weeks=1)
)

# ==========================================
# STOK PLANLAMA HESAPLAMALARI
# ==========================================

safety_stock = math.ceil(
    expected_sales * safety_ratio / 100
)

target_stock = expected_sales + safety_stock

recommended_order = max(
    0,
    target_stock - current_stock
)

# ==========================================
# ANA BAŞLIK
# ==========================================

st.title("📦 SmartStock AI")

st.markdown("""
<div class="dashboard-subtitle">
    Yapay Zeka Destekli Satış Tahmini
    ve Akıllı Stok Yönetimi
</div>
""", unsafe_allow_html=True)

st.caption(
    f"Tahmin haftası: {forecast_date.strftime('%d.%m.%Y')}"
)

# ==========================================
# TAHMİN KARTLARI
# ==========================================

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "🤖 Random Forest",
    f"{rf_prediction} adet"
)

col2.metric(
    "📈 4 Haftalık Ortalama",
    f"{baseline_prediction} adet"
)

col3.metric(
    "📦 Mevcut Stok",
    f"{current_stock} adet"
)

col4.metric(
    "🛒 Sipariş Önerisi",
    f"{recommended_order} adet"
)

# ==========================================
# HAFTALIK SATIŞ VERİLERİ
# ==========================================

sales_data = pd.concat(
    [
        df[["week", "quantity"]],
        latest_df[["week", "quantity"]]
    ],
    ignore_index=True
)

sales_data = (
    sales_data
    .drop_duplicates(subset=["week"])
    .sort_values("week")
    .reset_index(drop=True)
)

sales_data["rolling_average"] = (
    sales_data["quantity"]
    .rolling(window=4)
    .mean()
)

# ==========================================
# İNTERAKTİF SATIŞ GRAFİĞİ
# ==========================================

st.markdown(
    '<div class="section-title">'
    '📊 Haftalık Satış Analizi</div>',
    unsafe_allow_html=True
)

chart_type = st.radio(
    "Grafik Türü",
    [
        "Çizgi Grafik",
        "Sütun Grafik",
        "Trend Grafiği"
    ],
    horizontal=True,
    label_visibility="collapsed"
)

fig = go.Figure()

if chart_type == "Çizgi Grafik":

    fig.add_trace(
        go.Scatter(
            x=sales_data["week"],
            y=sales_data["quantity"],
            mode="lines",
            name="Haftalık Satış",
            line=dict(
                color="#60A5FA",
                width=2.5
            ),
            fill="tozeroy",
            fillcolor="rgba(96,165,250,0.09)",
            hovertemplate=(
                "%{x|%d.%m.%Y}<br>"
                "Satış: %{y} adet<extra></extra>"
            )
        )
    )

elif chart_type == "Sütun Grafik":

    fig.add_trace(
        go.Bar(
            x=sales_data["week"],
            y=sales_data["quantity"],
            name="Haftalık Satış",
            marker_color="#60A5FA",
            hovertemplate=(
                "%{x|%d.%m.%Y}<br>"
                "Satış: %{y} adet<extra></extra>"
            )
        )
    )

else:

    fig.add_trace(
        go.Scatter(
            x=sales_data["week"],
            y=sales_data["quantity"],
            mode="lines",
            name="Haftalık Satış",
            line=dict(
                color="#60A5FA",
                width=1.5
            ),
            opacity=0.45
        )
    )

    fig.add_trace(
        go.Scatter(
            x=sales_data["week"],
            y=sales_data["rolling_average"],
            mode="lines",
            name="4 Haftalık Ortalama",
            line=dict(
                color="#FBBF24",
                width=3
            )
        )
    )

fig.update_layout(
    height=400,
    paper_bgcolor="#151D2B",
    plot_bgcolor="#151D2B",
    font=dict(
        color="#CBD5E1",
        size=12
    ),
    margin=dict(
        l=55,
        r=25,
        t=45,
        b=45
    ),
    hovermode="x unified",
    legend=dict(
        orientation="h",
        y=1.12,
        x=0
    ),
    xaxis=dict(
        title="Tarih",
        tickformat="%m.%Y",
        gridcolor="#263244",
        showgrid=False
    ),
    yaxis=dict(
        title="Satış Miktarı (Adet)",
        gridcolor="#263244",
        zeroline=False
    )
)

st.plotly_chart(
    fig,
    use_container_width=True,
    config={"displaylogo": False}
)

# ==========================================
# SATIŞ İSTATİSTİKLERİ
# ==========================================

total_sales = int(
    sales_data["quantity"].sum()
)

average_sales = sales_data["quantity"].mean()

median_sales = sales_data["quantity"].median()

std_sales = sales_data["quantity"].std()

stat1, stat2, stat3, stat4 = st.columns(4)

stat1.metric(
    "🛒 Toplam Satış",
    f"{total_sales:,}".replace(",", ".")
)

stat2.metric(
    "📈 Haftalık Ortalama",
    f"{average_sales:.2f}".replace(".", ",")
)

stat3.metric(
    "🎯 Medyan Satış",
    f"{median_sales:g}"
)

stat4.metric(
    "📊 Standart Sapma",
    f"{std_sales:.2f}".replace(".", ",")
)

# ==========================================
# STOK PLANLAMA ÖZETİ
# ==========================================

st.markdown(
    '<div class="section-title">'
    '📋 Stok Planlama Özeti</div>',
    unsafe_allow_html=True
)

st.markdown(f"""
<div class="summary-panel">

<div class="summary-grid">

<div class="summary-item">
    <div class="summary-label">Ürün Kodu</div>
    <div class="summary-value">84987</div>
</div>

<div class="summary-item">
    <div class="summary-label">Beklenen Satış</div>
    <div class="summary-value">
        {expected_sales} adet
    </div>
</div>

<div class="summary-item">
    <div class="summary-label">Mevcut Stok</div>
    <div class="summary-value">
        {current_stock} adet
    </div>
</div>

<div class="summary-item">
    <div class="summary-label">Güvenlik Stoku</div>
    <div class="summary-value">
        {safety_stock} adet
    </div>
</div>

<div class="summary-item">
    <div class="summary-label">Hedef Stok</div>
    <div class="summary-value">
        {target_stock} adet
    </div>
</div>

<div class="order-item">
    <div class="summary-label">Önerilen Sipariş</div>
    <div class="order-value">
        {recommended_order} adet
    </div>
</div>

</div>
</div>
""", unsafe_allow_html=True)

# ==========================================
# STOK DURUMU
# ==========================================

st.markdown("")

if recommended_order > 0:

    st.warning(
        f"Stok ihtiyacı tespit edildi. "
        f"Hedef stok seviyesine ulaşmak için "
        f"{recommended_order} adet ürün "
        f"sipariş edilmesi önerilmektedir."
    )

else:

    st.success(
        "Mevcut stok seviyesi yeterlidir. "
        "Yeni sipariş gerekmemektedir."
    )

# ==========================================
# MODEL BİLGİLERİ
# ==========================================

with st.expander("ℹ️ Tahmin Sistemi Hakkında"):

    st.write(
        "SmartStock AI, Random Forest makine "
        "öğrenmesi modeli ve 4 haftalık hareketli "
        "ortalama yöntemini kullanarak satış "
        "tahminleri oluşturur."
    )

    st.write(
        "Stok planlamasında daha düşük MAE "
        "değerine sahip olan 4 haftalık ortalama "
        "yöntemi esas alınmaktadır."
    )

    st.write(
        "Güvenlik stoku, kullanıcının belirlediği "
        "oran üzerinden hesaplanmaktadır."
    )

    st.caption(
        "Satış istatistikleri, model veri setindeki "
        "haftalar ve son tamamlanan hafta üzerinden "
        "hesaplanmaktadır."
    )

st.divider()

st.caption(
    "SmartStock AI © 2026 | "
    "Yapay Zeka Destekli Stok Yönetim Projesi"
)
