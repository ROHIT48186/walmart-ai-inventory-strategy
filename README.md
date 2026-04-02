# AI-Driven Sales Forecasting and Inventory Strategy for Walmart

This repository contains an end-to-end prototype of an AI-driven decision-support system for Walmart weekly sales and inventory strategy. It was developed as part of a Research and Development internship and demonstrates how time-series modeling, simple decision rules, and a dashboard can work together to support store-level planning. 
## Project Overview

The goal of the project is to forecast weekly sales at the store–department level and turn those forecasts into clear inventory recommendations (e.g., **Increase Inventory** vs **Normal Stock**). The system combines:

- A Python pipeline for data preparation, feature engineering, and model training. 
- Forecasting models (Linear Regression, Random Forest, XGBoost) evaluated with RMSE, MAE, and R². 
- A simple decision layer that converts predictions into inventory action flags. 
- A Dash web dashboard that lets users explore sales trends and inventory recommendations interactively. 

The focus is on making the outputs understandable for non-technical managers rather than building a perfect production system.

## Repository Structure

- `AI_Corporate_Strategy.ipynb`  
  Main Jupyter notebook with:
  - Data merging and cleaning  
  - Time-series feature engineering (lags, rolling means, holiday flag)  
  - Exploratory data analysis and visualizations  
  - Model training and evaluation (Linear Regression, Random Forest, XGBoost)  
  - Decision logic for inventory recommendations  
  - Export of a cleaned dataset for the dashboard 

- `app.py`  
  Dash application that:
  - Loads the prepared dataset (e.g., `dfdash.csv` or `df_dash.csv`)  
  - Provides dropdown filters for Store and Department  
  - Plots weekly sales over time, optionally with predicted values  
  - Compares average sales on holiday vs non-holiday weeks  
  - Shows a text summary of inventory actions (Increase Inventory vs Normal Stock)  
  - Includes a simple text-based “AI assistant” that answers basic questions about inventory, holidays, and strategy using rule-based logic 

- `dfdash.csv` (or `df_dash.csv`)  
  Exported dataset used by the Dash app. Typically includes:
  - `Store`, `Dept`, `Date`, `WeeklySales`  
  - Optional: `PredictedSales`, `InventoryAction`, `IsHoliday`, `Year`, `Month`, `Week` 

- `report.pdf` (optional)  
  Final written report summarizing problem statement, data, methods, results, limitations, and reflections. 

- `presentation.pptx` (optional)  
  Slide deck used to present the project to stakeholders. 

## Data and Methods (Short Summary)

The project uses historical weekly sales data from Walmart, combined with store metadata and external variables such as temperature, fuel price, CPI, unemployment, and store size. The notebook merges these sources into a single time-series dataset keyed by store, department, and date. 

To make the models aware of temporal structure, the pipeline adds:

- Calendar features: Year, Month, Week  
- A binary holiday flag (IsHoliday) for key events  
- Lag features (e.g., sales 1 and 4 weeks ago)  
- Rolling mean features to smooth short-term fluctuations 

Several models are trained and compared:

- Linear Regression as a baseline  
- Random Forest Regressor  
- XGBoost Regressor

The Random Forest model offers a good balance of accuracy and interpretability, and is used for the downstream decision layer.

## Dash Dashboard

The Dash app is designed for non-technical users (e.g., store or category managers). It allows them to:

- Select a store and department  
- View time-series plots of weekly sales (and predictions if available)  
- Compare average sales during holiday vs non-holiday periods  
- Read a simple summary of inventory recommendations over time 

The dashboard is intentionally lightweight and acts as a prototype to show how AI-driven insights can be surfaced in an interactive UI.

To run the app locally:

```bash
pip install dash plotly pandas
python app.py
```

Then open the URL shown in the terminal (usually `http://127.0.0.1:8050`).

## Limitations and Future Work

This project is a prototype and has several limitations:

- Trained on a limited historical period and a fixed set of stores.  
- Uses relatively simple features (lags, rolling means, basic holiday flag) and ignores detailed promotions, pricing, and local events.  
- Evaluation is based on standard train–test splits instead of full backtesting.  
- Inventory rules are simplistic and do not consider capacity constraints, lead times, or cost trade-offs.  
- The Dash app and assistant are not connected to live systems and are not production-ready. 

Future improvements could include richer features, more robust time-series evaluation, more advanced decision logic, and deployment via a production API.

## How to Use This Repo

- Start with `AI_Corporate_Strategy.ipynb` to understand the data and models.  
- Use the exported dataset (`dfdash.csv`) and run `app.py` to explore the dashboard.  
- Refer to the report and presentation for a high-level, non-technical overview of the project goals and outcomes. 