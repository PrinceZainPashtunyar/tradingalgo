import pandas as pd
import yfinance as yf

# Ticker symbol, start date, end date
ticker = 'SPY'
start_date = '2016-12-25'
end_date = '2026-12-25'

# Fetch data
data = yf.download(ticker, start=start_date, end=end_date)

# View first few rows
print(data.head())