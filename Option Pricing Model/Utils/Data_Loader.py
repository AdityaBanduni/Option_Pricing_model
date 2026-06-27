import yfinance as yf
import numpy as np
import pandas as pd

def fetch_stock_data(ticker, period="1y"):
    """Fetch historical stock data from Yahoo Finance"""
    data = yf.download(ticker, period=period, progress=False)
    return data

def calculate_volatility(prices, annualize=True):
    """Calculate historical volatility from price series"""
    returns = np.log(prices / prices.shift(1)).dropna()
    volatility = returns.std()
    
    if annualize:
        volatility *= np.sqrt(252)  # Trading days per year
    
    return volatility

def get_current_price(ticker):
    """Get current stock price"""
    stock = yf.Ticker(ticker)
    return stock.history(period="1d")["Close"].iloc[-1]