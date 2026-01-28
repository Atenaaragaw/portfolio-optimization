import yfinance as yf
import pandas as pd

def fetch_data():
    tickers = ["TSLA", "BND", "SPY"]
    start_date = "2015-01-01"
    end_date = "2026-01-15"
    
    print(f"Fetching data for {tickers}...")
    
    # auto_adjust=False ensures we get the 'Adj Close' column explicitly
    data = yf.download(tickers, start=start_date, end=end_date, auto_adjust=False)
    
    # The data is currently MultiIndex. We only want 'Adj Close' for all 3 tickers.
    adj_close_data = data['Adj Close']
    
    # Check for missing values immediately
    if adj_close_data.isnull().values.any():
        print("Warning: Missing values detected. Filling with forward-fill.")
        adj_close_data = adj_close_data.ffill()

    # Save to processed data folder
    adj_close_data.to_csv("data/processed/historical_data.csv")
    print("Data saved successfully to data/processed/historical_data.csv")
    return adj_close_data

if __name__ == "__main__":
    fetch_data()