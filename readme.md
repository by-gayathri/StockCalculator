# Stock Information App (Python Networking Project)

## Overview

This project is a Python-based application that retrieves real-time financial data for a given stock symbol. It demonstrates networking concepts, API usage, and error handling using Python.

The project includes a **web-based user interface built with Flask**, allowing users to interact with the application through a browser.

---

## Features

* Input a stock symbol via a web interface
* Displays:

  * Current date and time
  * Full company name
  * Current stock price
  * Price change (+ / -)
  * Percentage change (+ / -)
* Color-coded results:

  * Green for price increase
  * Red for price decrease
* Robust error handling:

  * Empty input
  * Invalid stock symbols
  * No internet connection
  * Timeout or API failures

---

## Technologies Used

* Python 3
* Flask (web framework)
* yfinance (Yahoo Finance API wrapper)
* requests (network handling)

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/by-gayathri/stock-cli-project.git
cd stock-cli-project
```

2. Install dependencies:

```bash
pip install flask yfinance requests
```

---

## Usage

Run the web application:

```bash
python app.py
```

Open your browser and go to:

```text
http://127.0.0.1:5000
```

---

## Example

Enter a stock symbol (e.g., `AAPL`) in the input box.

**Output:**

* Apple Inc. (AAPL)
* Stock price
* Value change (+/-)
* Percentage change (+/-)
* Current date and time

---

## Error Handling

The application gracefully handles common issues:

| Scenario       | Message                                    |
| -------------- | ------------------------------------------ |
| Empty input    | "Please enter a stock symbol."             |
| Invalid symbol | "Symbol not found or data unavailable."    |
| No internet    | "No internet connection detected."         |
| Timeout        | "The request timed out. Please try again." |
| API error      | "Unable to retrieve stock data."           |

---

## Project Structure

```text
stock-cli-project/
│── main.py            # CLI version (optional)
│── app.py    # Flask web application
│── README.md          # Documentation
```

---

## Notes

* The application uses **yfinance**, which is an unofficial Yahoo Finance API wrapper.
* Stock data is retrieved in real-time and may vary slightly.
* This project is intended for educational purposes.

---

## Future Improvements

* Add stock charts and history
* Support multiple stock comparisons
* Deploy to cloud (Heroku / Render)
* Improve UI with frameworks like React

---

## Author

Gayathri

---

## License

This project is for academic and learning purposes.
