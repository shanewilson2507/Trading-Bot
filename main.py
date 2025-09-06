from TradingBot.MACDAlpacaTradingBot import MACDAlpacaTradingBot

def main():
    symbol = "AAPL"
    bot = MACDAlpacaTradingBot(symbol)
    bot.run()

if __name__ == "__main__":
    from DataProvider.DataFetcher.AlpacaHistoricalDataFetcher import AlpacaHistoricalDataFetcher
    fetcher = AlpacaHistoricalDataFetcher()
    data = fetcher.fetch_previous_market_data("AAPL",10)
    print(data.size)
    print(data)