# Portfolio Optimization & Time-Series Forecasting
**Client:** GMF Investments  
**Objective:** Enhance portfolio risk-adjusted returns by leveraging Deep Learning for asset price forecasting and Modern Portfolio Theory for allocation.

## 🚀 Project Overview
This project delivers an end-to-end data science pipeline to analyze, forecast, and optimize a three-asset portfolio consisting of **Tesla (TSLA)**, **S&P 500 (SPY)**, and **Vanguard Total Bond Market (BND)**.

### Key Highlights:
* **Task 1: EDA & Stationarity** – Validated data using Augmented Dickey-Fuller (ADF) tests.
* **Task 2: Advanced Forecasting** – Implemented stacked LSTM and ARIMA models.
* **Task 3: Model Evaluation** – LSTM outperformed ARIMA with an 84% reduction in RMSE.
* **Task 4: Portfolio Optimization** – Computed the Maximum Sharpe Ratio portfolio (0.69).

## 📊 Model Performance
| Model | MAE | RMSE | Best For |
| :--- | :--- | :--- | :--- |
| **ARIMA** | 96.25 | 126.67 | Linear baseline forecasting |
| **LSTM** | **14.11** | **19.32** | **Capturing non-linear market trends** |

## 📈 Optimal Portfolio Allocation
The optimization suggests a growth-heavy strategy to maximize risk-adjusted returns:
- **TSLA:** 3.60% 
- **SPY:** 96.40%
- **BND:** 0.00%
- **Expected Annual Return:** 14.67%
- **Portfolio Volatility:** 18.23%
- **Sharpe Ratio:** 0.69

## 🛠️ Tech Stack
- **Languages:** Python 3.10+
- **Deep Learning:** TensorFlow, Keras (LSTM)
- **Statistics:** Statsmodels (ARIMA), Scipy (Optimization)
- **Data:** Pandas, NumPy, Matplotlib, Seaborn
- **Environment:** VS Code, Jupyter Notebooks

## 📂 Repository Structure
- `data/`: Processed historical data.
- `notebooks/`: 
  - `01_EDA.ipynb`: Stationarity and seasonal decomposition.
  - `02_Forecasting.ipynb`: Model training and comparison.
  - `03_Optimization.ipynb`: Efficient Frontier and allocation.
- `README.md`: Project summary and findings.