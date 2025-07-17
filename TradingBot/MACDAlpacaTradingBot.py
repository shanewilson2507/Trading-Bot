from DataProvider.DataFeed.AlpacaHourlyFeed import AlpacaHourlyDataFeed
from DataProvider.DataFetcher.AlpacaHistoricalDataFetcher import AlpacaHistoricalDataFetcher
from OrderExecutor.AlpacaOrderExecutor import AlpacaOrderExecutor
from SignalGenerator.MACDSignalGenerator import MACDSignalGenerator

import config.MACDconfig as config

class MACDAlpacaTradingBot:
    def __init__(self, symbol):
        self.symbol = symbol
        self.price_history = AlpacaHistoricalDataFetcher().fetch_previous_market_hours(symbol, config.MACD_MAX_HISTORY)
        self.signal_generator = MACDSignalGenerator(self.price_history)
        self.order_executor = AlpacaOrderExecutor()
        self.price_feed = AlpacaHourlyDataFeed(symbol, self._on_new_price)
    
    def _on_new_price(self, new_price):
        signal = self.signal_generator.generate_signal(new_price)
        self.order_executor.execute_signal(signal, self.symbol)
    
    def run(self):
        self.price_feed.run()

