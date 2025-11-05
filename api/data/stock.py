"""This file gets the stock information from the API yfinance and saves it to a CSV file."""

from datetime import datetime, timedelta
import time
from yahooquery import Ticker


class Stock:
    """The class for getting the stock information."""

    def __init__(self, data):
        """Initialize the Stock class."""
        self.data = data
        self.get_companies()

    def get_companies(self):
        """Update the company data."""
        # read the company data from the CSV file
        with open('api/data/companies.csv', 'r', encoding="utf-8") as file:
            data = file.read().split("\n")
            data.pop(0)  # remove header
            for company in data:
                company_info = company.split(",")
                name = company_info[0]
                ticker = company_info[1]
                # create a two-way dictionary
                self.data.companies[name] = ticker
                self.data.companies[ticker] = name

                self.data.tickers.append(ticker)

        self.data.closings = {}
        self.data.current_prices = {}
        self.data.tickers_info = Ticker(self.data.tickers)

    def save_closings_prices(self):
        """Save the previous closing prices of the companies."""

        # check if we already have logged the previous closing prices
        # update every 60 minutes to reduce API calls
        if (self.data.closings_date_logged is None or
                datetime.now() - self.data.closings_date_logged >=
                timedelta(minutes=60)):

            # process the closing prices with retry logic
            max_retries = 3
            retry_delay = 5  # seconds
            
            for attempt in range(max_retries):
                try:
                    print(f"Fetching stock data (attempt {attempt + 1}/{max_retries})", flush=True)
                    ticker_prices = self.data.tickers_info.price
                    ticker_history = self.data.tickers_info.history(period="15d")
                    self.data.closings_date_logged = datetime.now()
                    break  # Success, exit retry loop
                except Exception as e:
                    print(f"Attempt {attempt + 1} failed: {e}", flush=True)
                    if attempt < max_retries - 1:
                        print(f"Retrying in {retry_delay} seconds...", flush=True)
                        time.sleep(retry_delay)
                        retry_delay *= 2  # Exponential backoff
                    else:
                        print("All attempts failed, raising exception", flush=True)
                        raise

            for ticker in self.data.tickers:
                self.data.closings[ticker] = []
                try:
                    # get the closing prices for the last 14 days
                    if ticker in ticker_history.index:
                        history = ticker_history.loc[ticker]
                        if not history.empty and "close" in history.columns:
                            closing_prices = history.reset_index()[["date", "close"]].values.tolist()
                            # convert the date to string
                            if closing_prices:
                                closing_prices.pop()  # Remove last closing price
                            self.data.closings[ticker] = closing_prices
                        else:
                            print(f"No historical data for {ticker}", flush=True)
                            self.data.closings[ticker] = []
                    else:
                        print(f"Ticker {ticker} not found in history", flush=True)
                        self.data.closings[ticker] = []

                    # Get previous close price
                    if ticker in ticker_prices and isinstance(ticker_prices[ticker], dict):
                        if "regularMarketPreviousClose" in ticker_prices[ticker]:
                            self.data.previous_closing[ticker] = ticker_prices[ticker]["regularMarketPreviousClose"]
                        else:
                            self.data.previous_closing[ticker] = 0
                    else:
                        self.data.previous_closing[ticker] = 0
                        
                except Exception as e:
                    print(f"Error processing {ticker}: {e}", flush=True)
                    self.data.closings[ticker] = []
                    self.data.previous_closing[ticker] = 0

            # save the analyst recommendations
            # Because the recommendations are not updated as frequently, we
            # only update it every 30 minutes. Even then, it is overkill.
            self.save_analyst_recommendations()

    def save_analyst_recommendations(self):
        """Gets the analyst recommmendations from the API and saves it to the data."""

        for ticker in self.data.tickers:
            recommendations = self.data.tickers_info.recommendation_trend.loc[ticker]
            recommendations = recommendations.iloc[0][[
                "strongBuy", "buy", "hold", "sell", "strongSell"]].to_dict()
            self.data.analyst_recommendations[ticker] = recommendations

    def save_current_prices(self):
        """Save the current prices of the companies. Should update every 30 seconds."""

        if (self.data.current_prices_date_logged is None or
                datetime.now() - self.data.current_prices_date_logged >=
                timedelta(seconds=30)):

            max_retries = 2
            retry_delay = 2  # seconds
            
            for attempt in range(max_retries):
                try:
                    print(f"Fetching current prices (attempt {attempt + 1}/{max_retries})", flush=True)
                    ticker_prices = self.data.tickers_info.price
                    self.data.current_prices_date_logged = datetime.now()
                    for ticker in self.data.tickers:
                        if ticker in ticker_prices and isinstance(ticker_prices[ticker], dict):
                            if "regularMarketPrice" in ticker_prices[ticker]:
                                self.data.current_prices[ticker] = ticker_prices[ticker]["regularMarketPrice"]
                            else:
                                print(f"No regularMarketPrice for {ticker}", flush=True)
                        else:
                            print(f"Invalid data for ticker {ticker}: {ticker_prices.get(ticker, 'Not found')}", flush=True)
                    break  # Success, exit retry loop
                except Exception as e:
                    print(f"Current prices attempt {attempt + 1} failed: {e}", flush=True)
                    if attempt < max_retries - 1:
                        print(f"Retrying in {retry_delay} seconds...", flush=True)
                        time.sleep(retry_delay)
                    else:
                        print("Current prices fetch failed, raising exception", flush=True)
                        raise

    def get_stock_data(self, request_time):
        """Return the stock data in a dictionary."""

        response = {
            "meta": {},
            "data": {}
        }

        response["meta"]["request_time"] = request_time
        response["meta"]["current_prices_date_logged"] = str(
            self.data.current_prices_date_logged)
        response["meta"]["closings_date_logged"] = str(
            self.data.closings_date_logged)

        for ticker in self.data.tickers:
            response["data"][ticker] = {
                "company": self.data.companies[ticker],
                "current_price": self.data.current_prices[ticker],
                "previous_closing_price": self.data.previous_closing[ticker],
                "closings_prices": {},
                "analyst_recommendations": self.data.analyst_recommendations[ticker]
            }

            for closing in self.data.closings[ticker]:
                response["data"][ticker]["closings_prices"][closing[0]] = closing[1]

        return response

    def load_stock_data(self, database):
        """Loads the stock data from firebase"""
        # first, check if our data is recent
        if (self.data.current_prices_date_logged is not None and
                self.data.closings_date_logged is not None and
                datetime.now() - self.data.current_prices_date_logged <=
                timedelta(seconds=30) and
                datetime.now() - self.data.closings_date_logged <=
                timedelta(minutes=60)):
            print("Using cached stock data", flush=True)
            return True

        # check if the stock data in firebase is recent
        meta = database.get_stock_meta()
        if meta is None:
            return False

        current_prices_date_logged = meta.get("current_prices_date_logged")
        closings_date_logged = meta.get("closings_date_logged")

        if current_prices_date_logged is None or closings_date_logged is None:
            return False

        current_prices_date_logged = datetime.strptime(
            current_prices_date_logged, "%Y-%m-%d %H:%M:%S.%f")
        closings_date_logged = datetime.strptime(
            closings_date_logged, "%Y-%m-%d %H:%M:%S.%f")

        # if at least one of the data is recent, load the data
        if (datetime.now() - current_prices_date_logged > timedelta(seconds=30) and
                datetime.now() - closings_date_logged > timedelta(minutes=60)):
            return False

        data = database.get_stock_data()
        # the keys are the tickers
        for ticker in data.keys():
            self.data.tickers.append(ticker)

            self.data.companies[ticker] = data[ticker]["company"]
            self.data.companies[data[ticker]["company"]] = ticker

            self.data.current_prices[ticker] = data[ticker]["current_price"]

            self.data.previous_closing[ticker] = data[ticker]["previous_closing_price"]

            self.data.closings[ticker] = []
            for date, price in data[ticker]["closings_prices"].items():
                self.data.closings[ticker].append([date, price])

            self.data.analyst_recommendations[ticker] = data[ticker]["analyst_recommendations"]

        self.data.closings_date_logged = closings_date_logged
        self.data.current_prices_date_logged = current_prices_date_logged

        # if both data are recent, we don't need to update the data
        if (datetime.now() - self.data.current_prices_date_logged <= timedelta(seconds=30) and
                datetime.now() - self.data.closings_date_logged <= timedelta(minutes=60)):
            return True
        return False  # we need to update the data
