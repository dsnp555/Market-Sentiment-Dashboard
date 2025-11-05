#!/usr/bin/env python3
"""Test script to verify stock data fetching works"""

from yahooquery import Ticker
import json

# Test with a few reliable stocks
test_tickers = ['AAPL', 'MSFT', 'GOOG', 'INFY']

print("Testing Yahoo Finance API...")

for ticker in test_tickers:
    print(f"\n--- Testing {ticker} ---")
    try:
        stock = Ticker(ticker)
        
        # Test price data
        price_data = stock.price
        print(f"Price data type: {type(price_data)}")
        
        if isinstance(price_data, dict) and ticker in price_data:
            if isinstance(price_data[ticker], dict):
                current_price = price_data[ticker].get('regularMarketPrice', 'N/A')
                previous_close = price_data[ticker].get('regularMarketPreviousClose', 'N/A')
                print(f"Current Price: {current_price}")
                print(f"Previous Close: {previous_close}")
                print("✅ Price data OK")
            else:
                print(f"❌ Price data error: {price_data[ticker]}")
        else:
            print(f"❌ No price data for {ticker}")
            
        # Test historical data
        try:
            history = stock.history(period="5d")
            if not history.empty:
                print(f"Historical data: {len(history)} rows")
                print("✅ Historical data OK")
            else:
                print("❌ No historical data")
        except Exception as e:
            print(f"❌ Historical data error: {e}")
            
    except Exception as e:
        print(f"❌ Error with {ticker}: {e}")

print("\n--- Summary ---")
print("If you see ✅ for AAPL, MSFT, GOOG - the API is working")
print("If you see ❌ errors - there might be network/API issues")