import pandas as pd
import numpy as np
import config.MACDconfig as config

def calculate_macd(prices: pd.Series, fast_period: int, slow_period: int) -> pd.Series:
    if len(prices) < slow_period:
        return pd.Series([np.nan] * len(prices), dtype=float)
    ema_fast = prices.ewm(span=fast_period, adjust=False).mean()
    ema_slow = prices.ewm(span=slow_period, adjust=False).mean()
    return ema_fast - ema_slow

def calculate_signal_line(macd_line: pd.Series, signal_period: int) -> pd.Series:
    valid_macd_count = macd_line.dropna().shape[0]
    if valid_macd_count < signal_period:
        return pd.Series([np.nan] * len(macd_line), dtype=float)
    return macd_line.ewm(span=signal_period, adjust=False).mean()

class MACDSignalGenerator:
    def __init__(
        self, 
        price_history: pd.Series, 
        fast_period: int = config.MACD_FAST_PERIOD,
        slow_period: int = config.MACD_SLOW_PERIOD, 
        signal_period: int = config.MACD_SIGNAL_PERIOD
    ):
        self.fast_period = fast_period
        self.slow_period = slow_period
        self.signal_period = signal_period
        self.max_history = config.MACD_MAX_HISTORY
        self.prices = price_history[-self.max_history:].reset_index(drop=True)
        self.macd_line = calculate_macd(self.prices, self.fast_period, self.slow_period)
        self.signal_line = calculate_signal_line(self.macd_line, self.signal_period)

    def generate_signal(self, new_price: float) -> str:
        """
        Update price history with new_price and generate trading signal: BUY, SELL, or HOLD.
        """
        self.prices = pd.concat([self.prices, pd.Series([new_price])], ignore_index=True)
        if len(self.prices) > self.max_history:
            self.prices = self.prices[-self.max_history:].reset_index(drop=True)
        self.macd_line = calculate_macd(self.prices, self.fast_period, self.slow_period)
        self.signal_line = calculate_signal_line(self.macd_line, self.signal_period)

        if len(self.macd_line) < 2 or pd.isna(self.macd_line.iloc[-2]) or pd.isna(self.signal_line.iloc[-2]):
            return "HOLD"

        macd_prev = self.macd_line.iloc[-2]
        macd_curr = self.macd_line.iloc[-1]
        signal_prev = self.signal_line.iloc[-2]
        signal_curr = self.signal_line.iloc[-1]

        if pd.isna(macd_curr) or pd.isna(signal_curr):
            return "HOLD"

        if macd_prev <= signal_prev and macd_curr > signal_curr:
            return "BUY"
        elif macd_prev >= signal_prev and macd_curr < signal_curr:
            return "SELL"
        else:
            return "HOLD"
