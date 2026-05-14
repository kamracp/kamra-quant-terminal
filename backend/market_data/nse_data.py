import yfinance as yf


def get_nifty_data():

    nifty = yf.Ticker("^NSEI")

    data = nifty.history(period="1d")

    latest_price = round(
        data["Close"].iloc[-1],
        2
    )

    return {

        "index": "NIFTY 50",

        "price": latest_price
    }


def get_stock_data(symbol):

    stock = yf.Ticker(symbol)

    data = stock.history(period="1d")

    latest_price = round(
        data["Close"].iloc[-1],
        2
    )

    high_price = round(
        data["High"].iloc[-1],
        2
    )

    low_price = round(
        data["Low"].iloc[-1],
        2
    )

    volume = int(
        data["Volume"].iloc[-1]
    )

    return {

        "symbol": symbol,

        "price": latest_price,

        "high": high_price,

        "low": low_price,

        "volume": volume
    }