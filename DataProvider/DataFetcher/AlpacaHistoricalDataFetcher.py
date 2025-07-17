import pandas as pd
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame
from datetime import datetime, timedelta, timezone
import config.AlpacaConfig as config

class AlpacaHistoricalDataFetcher:
    def __init__(self):
        self.client = StockHistoricalDataClient(
            api_key = config.ALPACA_API_KEY,
            secret_key = config.ALPACA_SECRET_KEY
        )

    def fetch_previous_market_hours(self, symbol: str, hours: int) -> pd.Series:
        """
        Fetch close prices for the last N *market* hours for the given symbol.
        Only returns hourly bars that fall within regular US trading hours.
        """
        now = datetime.now(timezone.utc).replace(minute=0, second=0, microsecond=0)
        padding_hours = hours * 3  # to handle weekends/holidays
        start_time = now - timedelta(hours=padding_hours)

        request = StockBarsRequest(
            symbol_or_symbols=[symbol],
            timeframe=TimeFrame.Hour,
            start=start_time,
            end=now,
            feed = "iex"
        )

        bars = self.client.get_stock_bars(request)
        if symbol not in bars.data:
            raise ValueError(f"No data returned for symbol '{symbol}'. Check if the symbol is correct and supported.")

        df_symbol = bars.df.loc[symbol]

        # Filter rows by time of day
        df_symbol = df_symbol.between_time("13:30", "20:00", inclusive="left")

        # Sort by index (timestamp) and get last 'hours' rows
        df_symbol = df_symbol.sort_index().tail(hours)

        # Extract close prices series
        close_series = df_symbol['close']

        return close_series
