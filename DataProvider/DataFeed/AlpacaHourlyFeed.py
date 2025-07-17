import config.AlpacaConfig as config
from alpaca.data.live import StockDataStream
from alpaca.data.models import Bar
import pytz
from typing import Callable, Awaitable

class AlpacaHourlyDataFeed:
    """
    Streams minute bars from Alpaca and triggers a callback on the first bar of each hour.
    """

    def __init__(self, symbol: str, on_hourly_price: Callable[[float], Awaitable[None]], timezone: str = 'UTC'):
        self.symbol = symbol
        self.on_hourly_price = on_hourly_price
        self.stream = StockDataStream(api_key=config.ALPACA_API_KEY, secret_key=config.ALPACA_SECRET_KEY)
        self.timezone = pytz.timezone(timezone)

    async def _handle_minute_bar(self, bar: Bar):
        print(f"DATA FROM STREAM: {bar}")
        timestamp = bar.timestamp.astimezone(self.timezone)
        if timestamp.minute == 0 and timestamp.second == 0:
            new_price = bar.close
            try:
                self.on_hourly_price(new_price)
            except Exception as e:
                print(f"Error in on_hourly_price callback: {e}")

    def run(self):
        """Starts the streaming connection and listens indefinitely."""

        self.stream.subscribe_bars(self._handle_minute_bar, self.symbol)
        self.stream.run()
