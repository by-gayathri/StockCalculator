from datetime import datetime
import requests
import yfinance as yf


def get_stock_info(symbol: str) -> str:
    """
    Retrieve stock information for the given symbol and return
    a formatted string.

    Handles:
    - invalid symbols
    - network problems
    - missing data
    """
    try:
        symbol = symbol.strip().upper()
        if not symbol:
            return "Error: Symbol cannot be empty."

        ticker = yf.Ticker(symbol)

        # Fast info often contains the quote data we need
        fast = ticker.fast_info
        info = ticker.info

        company_name = info.get("longName") or info.get("shortName") or symbol

        current_price = fast.get("lastPrice")
        previous_close = fast.get("previousClose")

        # Validate symbol / data presence
        if current_price is None or previous_close is None:
            return f"Error: Invalid symbol or no market data found for '{symbol}'."

        change = current_price - previous_close
        percent_change = (change / previous_close) * 100

        sign = "+" if change >= 0 else "-"
        now = datetime.now().strftime("%a %b %d %H:%M:%S %Z %Y").strip()

        return (
            f"{now}\n"
            f"{company_name} ({symbol})\n"
            f"{current_price:.2f} {sign}{abs(change):.2f} ({sign}{abs(percent_change):.2f}%)"
        )

    except requests.exceptions.ConnectionError:
        return "Error: No network connection. Please check your internet and try again."
    except requests.exceptions.Timeout:
        return "Error: The request timed out. Please try again."
    except Exception as e:
        return f"Error: Unable to retrieve stock data. Details: {e}"


def main():
    while True:
        symbol = input("Please enter a symbol: ").strip()

        if symbol.lower() in {"quit", "exit"}:
            print("Program ended.")
            break

        print(get_stock_info(symbol))
        print()


if __name__ == "__main__":
    main()