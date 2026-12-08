<h1 align="center">📦 SmartStock AI</h1>

<p align="center">
  <strong>AI-Powered Sales Forecasting & Inventory Management System</strong>
</p>

<p align="center">
  AI-supported sales forecasting and intelligent inventory management.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/Python-3776AB?style=for-the-badge&logo=python&logoColor=white">
  <img src="https://img.shields.io/badge/Streamlit-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white">
  <img src="https://img.shields.io/badge/Scikit--learn-F7931E?style=for-the-badge&logo=scikitlearn&logoColor=white">
  <img src="https://img.shields.io/badge/Pandas-150458?style=for-the-badge&logo=pandas&logoColor=white">
  <img src="https://img.shields.io/badge/Machine_Learning-2563EB?style=for-the-badge">
</p>

---

## 📌 About the Project

SmartStock AI is a decision-support application that forecasts next-week sales from historical sales data and supports inventory planning.

The project was developed as an end-to-end data analysis and machine learning application within the TNC Python and Artificial Intelligence training program.

Its purpose is to recommend order quantities that reduce the risk of stockouts and excess inventory, based on past sales movements.

---

## 🖥️ Application Interface

The Streamlit dashboard presents sales forecasts and inventory planning results in an interactive interface.

### Main Dashboard

Sales forecasts, current stock, and the recommended order quantity.

<p align="center">
  <img src="screenshots/dashboard.png" alt="SmartStock AI Dashboard" width="100%">
</p>

### Weekly Sales and Trend Analysis

<table>
  <tr>
    <th width="50%">Weekly Sales Analysis</th>
    <th width="50%">Sales Trend Analysis</th>
  </tr>
  <tr>
    <td>
      <img src="screenshots/sales_analysis.png" alt="Bar Chart" width="100%">
    </td>
    <td>
      <img src="screenshots/trend_analysis.png" alt="Trend Chart" width="100%">
    </td>
  </tr>
  <tr>
    <td>Bar chart of sales quantities from previous weeks.</td>
    <td>Comparison of weekly sales quantities and the 4-week moving average.</td>
  </tr>
</table>

### Inventory Planning Summary

Calculation of expected sales, current stock, safety stock, target stock, and the recommended order quantity.

<p align="center">
  <img src="screenshots/stock_planning.png" alt="Inventory Planning Summary" width="100%">
</p>

### Dashboard Features

- Random Forest sales forecast
- Moving-average sales forecast
- Current stock
- Adjustable safety-stock rate
- Automatic order recommendation
- Interactive line, bar, and trend charts
- Sales statistics
- Inventory planning summary
- Stock sufficiency warnings

---

## 🎯 Project Objectives

- Analyze real sales data
- Forecast weekly product demand
- Apply machine learning models
- Compare the performance of forecasting methods
- Calculate safety stock
- Produce recommendations toward a target stock level
- Provide a decision-support dashboard

## ✨ Key Features

| Feature | Description |
|---|---|
| Data Preprocessing | Cleaning and preparation of sales data |
| Exploratory Data Analysis | Review of sales movements and statistics |
| Outlier Analysis | Detection of unusual sales with the IQR method |
| Feature Engineering | Creation of model features from past sales |
| Machine Learning | Weekly sales forecasting with Random Forest |
| Moving Average | Sales forecast based on the previous four weeks |
| Model Comparison | Evaluation with MAE, RMSE, and R² |
| Inventory Planning | Calculation of safety stock and target stock |
| Order Recommendation | Calculation of the required order quantity |
| Data Visualization | Interactive sales charts |
| Dashboard | Streamlit user interface |

---

## 🛠️ Technologies

| Technology | Purpose |
|---|---|
| Python | Application development |
| Pandas | Data processing and analysis |
| NumPy | Numerical computation |
| Scikit-learn | Machine learning |
| Random Forest | Sales forecasting |
| Streamlit | User interface |
| Plotly | Interactive data visualization |
| Joblib | Model saving and loading |
| OpenPyXL | Reading Excel files |
| Jupyter Notebook | Data analysis work |

---

## 📊 Dataset

The project uses the Online Retail II dataset published by the UCI Machine Learning Repository.

| Dataset Detail | Description |
|---|---|
| Dataset | Online Retail II |
| Source | UCI Machine Learning Repository |
| Period | 2009–2011 |
| Data type | Real retail transaction records |
| Product code analyzed | 84987 |
| Forecast frequency | Weekly |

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

The raw `data/online_retail_II.xlsx` file is not included in this repository. The published `data/smartstock_model_data.csv` and `data/smartstock_latest_week.csv` files were produced for product code 84987 after filtering, weekly aggregation, and feature engineering. The cleaning steps are listed below, and the feature definitions are in the Feature Engineering section.

### Data Cleaning

The following steps were applied before model development:

- Inspection of missing values
- Filtering of records with negative or zero quantity
- Filtering of records with negative or zero price
- Removal of cancelled invoices
- Standardization of product codes
- Preparation of date fields
- Aggregation of sales by week
- Detection of outliers

Detected high sales values were not removed automatically, because they may represent real demand movements.

---

## 🔍 Weekly Sales Analysis

Statistics computed from the weeks in the model dataset and the latest completed week:

| Statistic | Value |
|---|---:|
| Weeks reviewed | 101 |
| Total sales | 7,915 units |
| Weekly average | 78.37 units |
| Median sales | 50 units |
| Standard deviation | 80.26 |
| Lowest weekly sales | 0 units |
| Highest weekly sales | 493 units |
| Weeks with zero sales | 2 |
| Outliers detected | 10 |

High variability in sales quantities is a primary factor that makes demand forecasting difficult.

---

## 🧠 Machine Learning

### Random Forest Regressor

Random Forest is used to forecast the next week's sales quantity from the sales quantities of previous weeks.

### Feature Engineering

| Feature | Description |
|---|---|
| `lag_1` | Sales in the most recent week before the forecast |
| `lag_2` | Sales two weeks earlier |
| `lag_4` | Sales four weeks earlier |
| `rolling_mean_4` | Average sales over the last four weeks |
| `target_next_week` | Sales in the week to be forecast |

`target_next_week` is the target variable used to train the model.

### Training and Test Split

The records were split in chronological order, consistent with the time-series structure.

| Data Group | Number of Weeks | Share |
|---|---:|---:|
| Total model records | 100 | 100% |
| Training data | 80 | 80% |
| Test data | 20 | 20% |

The records were not shuffled.

---

## 📈 Model Performance

| Model | MAE | RMSE | R² |
|---|---:|---:|---:|
| 4-Week Moving Average | **34.01** | 55.06 | -0.038 |
| Random Forest Regressor | 36.76 | **52.49** | **0.056** |

### Performance Metrics

| Metric | Description |
|---|---|
| MAE | Mean absolute forecast error |
| RMSE | Square root of the mean squared error |
| R² | Share of variance in the data explained by the model |

### Evaluation

Random Forest produced better results on RMSE and R².

The four-week moving average produced a lower forecast error on MAE.

Because mean absolute error is the priority for inventory planning, the current application uses the four-week moving average as the primary forecast.

The Random Forest forecast is presented to the user as an alternative method.

The low R² of both methods shows that variability in sales quantities limits how much of the series either method can explain.

---

## 📦 Inventory Planning Algorithm

The application calculates the order requirement from the forecast sales quantity and the safety-stock rate set by the user.

### 1. Safety Stock

```text
Safety Stock = Expected Sales × Safety Stock Rate / 100
```

The result is rounded up to the next whole number.

### 2. Target Stock

```text
Target Stock = Expected Sales + Safety Stock
```

### 3. Recommended Order

```text
Recommended Order = max(0, Target Stock - Current Stock)
```

### Example Result

**Forecast week:** 11 December 2011

| Parameter | Result |
|---|---:|
| Product code | 84987 |
| Random Forest forecast | 68 units |
| 4-week average forecast | 90 units |
| Expected sales | 90 units |
| Current stock | 50 units |
| Safety-stock rate | 20% |
| Safety stock | 18 units |
| Target stock | 108 units |
| Recommended order | **58 units** |

---

## 🔄 Project Workflow

```mermaid
flowchart TD
    A[Online Retail II Dataset] --> B[Data Cleaning]
    B --> C[Weekly Sales Analysis]
    C --> D[Feature Engineering]
    D --> E[Model Training]
    E --> F[Model Evaluation]
    F --> G[Sales Forecast]
    G --> H[Inventory Planning]
    H --> I[Streamlit Dashboard]
```

---

## 📁 Project Structure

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

### File Descriptions

| File | Role |
|---|---|
| `inspect_data.py` | Inspection of the raw dataset |
| `analyze_data.py` | Data analysis and data-quality checks |
| `select_product.py` | Selection of the product to analyze |
| `product_analysis.py` | Product-level sales analysis |
| `analyze_weekly_sales.py` | Weekly sales and outlier analysis |
| `prepare_model_data.py` | Preparation of the model dataset |
| `train_model.py` | Model development work |
| `train_random_forest.py` | Random Forest model training |
| `evaluate_models.py` | Evaluation of the forecasting methods |
| `final_model.py` | Final forecast and inventory planning |
| `app.py` | Streamlit user interface |
| `requirements.txt` | Project dependencies |
| `data/warehouse_demand_weekly.csv` | Synthetic data for educational use; it does not contain real business data |

---

## ⚙️ Installation and Usage

### 1. Create a Virtual Environment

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

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Prepare the Dataset

Download the Online Retail II dataset and place it in the `data` folder as `online_retail_II.xlsx`.

```bash
python prepare_model_data.py
```

### 4. Train the Model

```bash
python final_model.py
```

### 5. Run the Application

```bash
python -m streamlit run app.py
```

The application is available in the browser.

---

## 🧪 Function Tests

| Test Scenario | Current Stock | Safety-Stock Rate | Order Recommendation |
|---|---:|---:|---:|
| Normal stock | 50 | 20% | 58 units |
| Stock near the target | 100 | 20% | 8 units |
| Sufficient stock | 150 | 20% | 0 units |
| Higher safety-stock rate | 50 | 30% | 67 units |

The order recommendation updates when the stock quantity and the safety-stock rate change.

---

## ⚠️ Limitations

- The model was developed for a single product.
- Forecasts are based on historical sales data.
- Campaigns, lead time, and external demand factors are not included in the model.
- Performance was evaluated on a 20-week test period.
- Safety stock is calculated from a fixed percentage set by the user.
- Forecasts represent the next week in the historical dataset, not current sales.
- The application is an educational decision-support prototype.

---

## 🚀 Future Work

- [ ] Support for multiple products
- [ ] Product-specific forecasting models
- [ ] Inventory planning based on lead time
- [ ] Integration with ERP systems
- [ ] Creation of purchase orders
- [ ] Real-time data integration
- [ ] More advanced demand-forecasting algorithms

---

## 👩‍💻 Developer

**Kevser Ünaldı**

Software Engineer

Fırat University — Faculty of Technology

**Interests**

- Artificial Intelligence
- Machine Learning
- Python Development
- ERP Systems
- SAP ABAP
- Business Process Management

[![GitHub](https://img.shields.io/badge/GitHub-Kevser2209-181717?style=for-the-badge&logo=github)](https://github.com/Kevser2209)

---

## 🎓 Training

**TNC — Python and Artificial Intelligence Training**

End-to-End Artificial Intelligence Project: From Data to Prediction

---

<p align="center">
  <strong>SmartStock AI | 2026</strong>
</p>

<p align="center">
  AI-Powered Sales Forecasting & Inventory Management System
</p>
