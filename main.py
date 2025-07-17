from TradingBot.MACDAlpacaTradingBot import MACDAlpacaTradingBot

def main():
    symbol = "AAPL"
    bot = MACDAlpacaTradingBot(symbol)
    bot.run()

if __name__ == "__main__":
    main()