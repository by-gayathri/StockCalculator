from datetime import datetime
import socket

from flask import Flask, render_template_string, request
import requests
import yfinance as yf

app = Flask(__name__)

HTML = """
<!doctype html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Stock Information Viewer</title>
    <style>
        :root {
            --bg: #f4f7fb;
            --card: #ffffff;
            --text: #1f2937;
            --muted: #6b7280;
            --border: #dbe3ee;
            --primary: #2563eb;
            --primary-dark: #1d4ed8;
            --success-bg: #ecfdf5;
            --success-text: #065f46;
            --error-bg: #fef2f2;
            --error-text: #991b1b;
            --warn-bg: #fff7ed;
            --warn-text: #9a3412;
        }

        * { box-sizing: border-box; }

        body {
            margin: 0;
            font-family: Arial, Helvetica, sans-serif;
            background: linear-gradient(135deg, #eef4ff, #f8fafc);
            color: var(--text);
        }

        .container {
            max-width: 760px;
            margin: 48px auto;
            padding: 0 18px;
        }

        .card {
            background: var(--card);
            border: 1px solid var(--border);
            border-radius: 18px;
            padding: 28px;
            box-shadow: 0 12px 35px rgba(15, 23, 42, 0.08);
        }

        h1 {
            margin: 0 0 8px;
            font-size: 30px;
        }

        .subtitle {
            margin: 0 0 24px;
            color: var(--muted);
            font-size: 15px;
        }

        form {
            display: flex;
            gap: 12px;
            flex-wrap: wrap;
            margin-bottom: 18px;
        }

        input[type="text"] {
            flex: 1 1 320px;
            padding: 14px 16px;
            border: 1px solid var(--border);
            border-radius: 12px;
            font-size: 16px;
            outline: none;
        }

        input[type="text"]:focus {
            border-color: var(--primary);
            box-shadow: 0 0 0 3px rgba(37, 99, 235, 0.12);
        }

        button, .secondary-link {
            padding: 14px 18px;
            border: none;
            border-radius: 12px;
            font-size: 15px;
            cursor: pointer;
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            justify-content: center;
        }

        button {
            background: var(--primary);
            color: white;
            min-width: 120px;
        }

        button:hover { background: var(--primary-dark); }

        .secondary-link {
            background: #eef2ff;
            color: #3730a3;
            min-width: 100px;
        }

        .message {
            border-radius: 12px;
            padding: 14px 16px;
            margin: 14px 0 18px;
            font-size: 15px;
            line-height: 1.5;
        }

        .message.error {
            background: var(--error-bg);
            color: var(--error-text);
            border: 1px solid #fecaca;
        }

        .message.warning {
            background: var(--warn-bg);
            color: var(--warn-text);
            border: 1px solid #fed7aa;
        }

        .result {
            margin-top: 18px;
            border: 1px solid var(--border);
            border-radius: 16px;
            overflow: hidden;
        }

        .result-header {
            padding: 18px 20px;
            background: #f8fafc;
            border-bottom: 1px solid var(--border);
        }

        .company {
            font-size: 22px;
            font-weight: 700;
            margin: 0 0 6px;
        }

        .timestamp {
            color: var(--muted);
            font-size: 14px;
            margin: 0;
        }

        .result-body {
            padding: 20px;
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(180px, 1fr));
            gap: 14px;
        }

        .metric {
            background: #fbfdff;
            border: 1px solid var(--border);
            border-radius: 14px;
            padding: 16px;
        }

        .metric-label {
            color: var(--muted);
            font-size: 13px;
            margin-bottom: 8px;
        }

        .metric-value {
            font-size: 26px;
            font-weight: 700;
        }

        .up { color: #047857; }
        .down { color: #b91c1c; }

        .footer {
            margin-top: 18px;
            color: var(--muted);
            font-size: 13px;
        }
    </style>
</head>
<body>
    <div class="container">
        <div class="card">
            <h1>Stock Information Viewer</h1>
            <p class="subtitle">Enter a stock symbol to retrieve company details and live market data.</p>

            <form method="post">
                <input
                    type="text"
                    name="symbol"
                    placeholder="Enter symbol, for example AAPL"
                    value="{{ symbol }}"
                    autocomplete="off"
                >
                <button type="submit">Search</button>
                <a class="secondary-link" href="/">Clear</a>
            </form>

            {% if error %}
                <div class="message error">{{ error }}</div>
            {% endif %}

            {% if warning %}
                <div class="message warning">{{ warning }}</div>
            {% endif %}

            {% if stock %}
                <div class="result">
                    <div class="result-header">
                        <p class="company">{{ stock.company_name }} ({{ stock.symbol }})</p>
                        <p class="timestamp">{{ stock.current_time }}</p>
                    </div>
                    <div class="result-body">
                        <div class="metric">
                            <div class="metric-label">Stock Price</div>
                            <div class="metric-value">{{ stock.price }}</div>
                        </div>
                        <div class="metric">
                            <div class="metric-label">Value Change</div>
                            <div class="metric-value {{ 'up' if stock.change_raw >= 0 else 'down' }}">{{ stock.change }}</div>
                        </div>
                        <div class="metric">
                            <div class="metric-label">Percentage Change</div>
                            <div class="metric-value {{ 'up' if stock.change_raw >= 0 else 'down' }}">{{ stock.percent_change }}</div>
                        </div>
                    </div>
                </div>
            {% endif %}

            <p class="footer">Built with Flask, Python, and yfinance.</p>
        </div>
    </div>
</body>
</html>
"""


def check_internet(host="8.8.8.8", port=53, timeout=2):
    try:
        socket.setdefaulttimeout(timeout)
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.connect((host, port))
        return True
    except OSError:
        return False



def fetch_stock_data(symbol: str):
    symbol = symbol.strip().upper()

    if not symbol:
        return None, "Please enter a stock symbol.", None

    if not check_internet():
        return None, "No internet connection detected. Please connect to the internet and try again.", None

    try:
        ticker = yf.Ticker(symbol)
        fast = ticker.fast_info
        info = ticker.info

        company_name = info.get("longName") or info.get("shortName") or symbol
        current_price = fast.get("lastPrice")
        previous_close = fast.get("previousClose")

        if current_price is None or previous_close is None:
            return None, f"The symbol '{symbol}' was not found, or live market data is unavailable.", None

        change = current_price - previous_close
        percent_change = (change / previous_close) * 100 if previous_close else 0
        sign = "+" if change >= 0 else "-"

        stock = {
            "symbol": symbol,
            "company_name": company_name,
            "current_time": datetime.now().strftime("%a %b %d %H:%M:%S %Y"),
            "price": f"{current_price:.2f}",
            "change": f"{sign}{abs(change):.2f}",
            "percent_change": f"{sign}{abs(percent_change):.2f}%",
            "change_raw": change,
        }

        warning = None
        if info.get("quoteType") not in (None, "EQUITY", "ETF", "MUTUALFUND", "INDEX"):
            warning = "The entered symbol returned data, but it may not be a standard stock listing."

        return stock, None, warning

    except requests.exceptions.ConnectionError:
        return None, "A network connection error occurred while contacting the stock data service.", None
    except requests.exceptions.Timeout:
        return None, "The request timed out. Please try again in a moment.", None
    except requests.exceptions.RequestException as exc:
        return None, f"A network-related error occurred: {exc}", None
    except Exception:
        return None, "Unable to retrieve stock data right now. Please verify the symbol and try again.", None


@app.route("/", methods=["GET", "POST"])
def index():
    stock = None
    error = None
    warning = None
    symbol = ""

    if request.method == "POST":
        symbol = request.form.get("symbol", "")
        stock, error, warning = fetch_stock_data(symbol)

    return render_template_string(
        HTML,
        stock=stock,
        error=error,
        warning=warning,
        symbol=symbol,
    )


if __name__ == "__main__":
    app.run(debug=True)
