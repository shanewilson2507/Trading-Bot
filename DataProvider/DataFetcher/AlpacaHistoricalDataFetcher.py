import pandas as pd
import pandas_market_calendars as mcal
from alpaca.data.historical import StockHistoricalDataClient
from alpaca.data.requests import StockBarsRequest
from alpaca.data.timeframe import TimeFrame
import config.AlpacaConfig as config
from datetime import datetime, timedelta


def get_previous_market_hours(n: int, reference_time: datetime):
    """
    Return the last `n` market periods (timestamps) ending before `reference_time`.
    Periods strictly within market open/close hours.
    """

    cal = mcal.get_calendar("IEX")

    end_date = reference_time

    start_date = reference_time - timedelta(days = 5)

    times = []

    while (len(times) < n):

        schedule = cal.schedule(start_date = start_date, end_date = end_date)

        reversed_schedule = schedule.iloc[::-1]

        for _,

        




    




class AlpacaHistoricalDataFetcher:
    def __init__(self):
        self.client = StockHistoricalDataClient(
            api_key=config.ALPACA_API_KEY, secret_key=config.ALPACA_SECRET_KEY
        )

    def fetch_previous_hourly_market_data(
        self, symbol, n, reference_time=None
    ) -> pd.Series:
        """
        Fetch close prices for the last n market periods for the given symbol.
        """

        

        
