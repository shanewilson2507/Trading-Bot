from DataProvider.DataFeed.AlpacaHourlyFeed import AlpacaHourlyDataFeed
from DataProvider.DataFetcher.AlpacaHistoricalDataFetcher import AlpacaHistoricalDataFetcher
from OrderExecutor.AlpacaOrderExecutor import AlpacaOrderExecutor
from SignalGenerator.MACDSignalGenerator import MACDSignalGenerator
from alpaca.trading.client import TradingClient

import config.MACDconfig as config
import config.AlpacaConfig as alpaca_config

class MACDAlpacaTradingBot:
    def __init__(self, symbol):
        self.symbol = symbol
        self.price_history = AlpacaHistoricalDataFetcher().fetch_previous_market_hours(symbol, config.MACD_MAX_HISTORY)
        self.signal_generator = MACDSignalGenerator(self.price_history)
        self.trading_client = TradingClient(alpaca_config.ALPACA_API_KEY, alpaca_config.ALPACA_SECRET_KEY)
        self.order_executor = AlpacaOrderExecutor(self.trading_client)
        self.price_feed = AlpacaHourlyDataFeed(symbol, self.trading_client, self._on_new_price)
    
    def _on_new_price(self, new_price):
        signal = self.signal_generator.generate_signal(new_price)
        self.order_executor.execute_signal(signal, self.symbol)
    
    def run(self):
        self.price_feed.run()

