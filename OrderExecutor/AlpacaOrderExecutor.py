from alpaca.trading.client import TradingClient
from alpaca.trading.requests import MarketOrderRequest
from alpaca.trading.enums import OrderSide, TimeInForce
import config.AlpacaConfig as config
import datetime

class AlpacaOrderExecutor:
    def __init__(self, alpaca_client: TradingClient):
        self.client: TradingClient = alpaca_client

    def execute_signal(self, signal: str, symbol: str, qty: int = 10):
        """
        Execute a trade based on the signal: BUY, SELL, or HOLD (do nothing).
        """
        try:
            if signal == "BUY":
                self.buy(symbol, qty)
                print(f"[Executor] BUY {symbol} QTY: {qty} DATETIME: {datetime.datetime.now()} ")
            elif signal == "SELL":
                self.sell(symbol, qty)
                print(f"[Executor] SELL {symbol} QTY: {qty} DATETIME: {datetime.datetime.now()} ")
            else:
                # HOLD or unknown signal: do nothing
                print(f"[Executor] HOLD {symbol} DATETIME: {datetime.datetime.now()}")
                pass
        except Exception as e:
            print(f"[Executor] Failed to execute {signal} order: {e}")

    def buy(self, symbol: str, qty: int):
        """
        Place a market buy order.
        """
        order_data = MarketOrderRequest(
            symbol=symbol,
            qty=qty,
            side=OrderSide.BUY,
            time_in_force=TimeInForce.DAY
        )
        self.client.submit_order(order_data=order_data)

    def sell(self, symbol: str, qty: int):
        """
        Place a market sell order.
        """
        order_data = MarketOrderRequest(
            symbol=symbol,
            qty=qty,
            side=OrderSide.SELL,
            time_in_force=TimeInForce.DAY
        )
        self.client.submit_order(order_data=order_data)
