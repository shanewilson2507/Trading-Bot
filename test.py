import config.AlpacaConfig as conf

from alpaca.data.live import StockDataStream

import time


wss_client = StockDataStream(conf.ALPACA_API_KEY, conf.ALPACA_SECRET_KEY)

# async handler
async def bar_data_handler(data):
    # quote data will arrive here
    print(data)

wss_client.subscribe_bars(bar_data_handler, "SPY")

wss_client.run()

print("STARTING")

time.sleep(60)

print("CLOSING")

wss_client.close()

print("DONE")
