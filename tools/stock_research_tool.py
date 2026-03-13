import yfinance as yf
from crewai.tools import tool

@tool("Live Stock Information Tool")
def get_stock_price(stock_symbol: str) -> str:
    """
    Get the current stock price for a given stock symbol.

    Args:
        stock_symbol (str): The stock symbol to look up (e.g., "AAPL" for Apple Inc.).

    Returns:
        str: A message containing the current stock price or an error message if the symbol is invalid.
    """
    stock = yf.Ticker(stock_symbol)
    info = stock.info

    current_price = info.get("regularMarketPrice")
    change = info.get("regularMarketChange")
    change_percent = info.get("regularMarketChangePercent")
    currency = info.get("currency", "USD")

    if current_price is None:
        return f"Could not retrieve stock price for symbol '{stock_symbol}'. Please check the symbol and try again."

    return (
        f"The current stock price of {stock_symbol} is {current_price} {currency} "
        f"({change:+.2f}, {change_percent:+.2f}%)."
    )
# print(get_stock_price("AAPL"))