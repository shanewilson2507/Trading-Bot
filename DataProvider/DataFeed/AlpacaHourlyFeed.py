import threading
import time
import datetime
import pytz
import traceback
import config.AlpacaConfig as config
from alpaca.data.live import StockDataStream
from alpaca.data.models import Bar
from alpaca.trading.client import TradingClient


class AlpacaHourlyDataFeed:
    def __init__(self, symbol, trading_client: TradingClient, on_hourly_price, timezone='UTC'):
        self.symbol = symbol
        self.on_hourly_price = on_hourly_price
        self.timezone = pytz.timezone(timezone)
        self.stream = StockDataStream(api_key=config.ALPACA_API_KEY, secret_key=config.ALPACA_SECRET_KEY)
        self.trading_client = trading_client

        self._thread = None
        self._running = False

    async def _handle_minute_bar(self, bar: Bar):
        print(f"[Stream] {bar}")
        timestamp = bar.timestamp.astimezone(self.timezone)
        if timestamp.minute == 0:  # first minute of an hour
            try:
                self.on_hourly_price(bar.close)
            except Exception as e:
                print(f"Error in on_hourly_price callback: {e}")

    def _run_stream(self):
        """Run the blocking stream.run() in a separate thread with reconnect logic."""
        while self._running:
            try:
                print("[Stream] Connecting...")
                self.stream.subscribe_bars(self._handle_minute_bar, self.symbol)
                self.stream.run()  # Blocks until stopped or error occurs
            except Exception as e:
                print(f"[Stream] Disconnected due to error: {e}")
                traceback.print_exc()
                print("[Stream] Reconnecting in 5 seconds...")
                time.sleep(5)
            else:
                print("[Stream] Exited normally.")
                break

    def start(self):
        """Starts the streaming thread."""
        if not self._running:
            print("[Stream] Starting Alpaca stream...")
            self._running = True
            self._thread = threading.Thread(target=self._run_stream, daemon=True)
            self._thread.start()

    def stop(self):
        """Stops the streaming thread gracefully."""
        if self._running:
            print("[Stream] Stopping Alpaca stream...")
            self._running = False
            self.stream.stop()
            if self._thread:
                self._thread.join()
                self._thread = None

    def run(self):
        """Main loop: Starts/stops stream based on market hours with auto-reconnect."""
        while True:
            clock = self.trading_client.get_clock()
            if clock.is_open:
                if not self._running:
                    self.start()
            else:
                if self._running:
                    self.stop()
                # Calculate sleep until next open
                next_open = clock.next_open.replace(tzinfo=pytz.UTC)
                now = datetime.datetime.now(tz=pytz.UTC)
                sleep_time = max((next_open - now).total_seconds(), 0)
                print(f"[Market] Closed. Sleeping {sleep_time / 60:.1f} min until next open.")
                time.sleep(sleep_time)
            time.sleep(10)  # Poll market status every 10 sec
