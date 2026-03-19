# Stock Information CLI (Python Networking Project)

## Overview

This project is a simple command-line Python application that retrieves real-time financial data for a given stock symbol. It demonstrates the use of Python for networking, API consumption, and error handling.

The program prompts the user to enter a stock symbol and displays key stock information including current price, company name, and price changes.

---

## Features

* Accepts user input for stock symbols
* Displays:

  * Current date and time
  * Full company name
  * Current stock price
  * Price change (+/-)
  * Percentage change (+/-)
* Handles errors gracefully:

  * Invalid stock symbols
  * Network issues
  * Missing or incomplete data
* Continuous input loop until user exits

---

## Technologies Used

* Python 3
* `yfinance` (Yahoo Finance API wrapper)
* `requests` (for network error handling)

---

## Installation

1. Clone the repository:

```bash
git clone https://github.com/your-username/stock-cli-project.git
cd stock-cli-project
```

2. Install required dependencies:

```bash
pip install yfinance requests
```

---

## Usage

Run the program:

```bash
python main.py
```

Then enter a stock symbol when prompted:

```text
Please enter a symbol: ADBE
Thu Mar 19 14:22:10 2026
Adobe Inc. (ADBE)
512.34 +3.21 (+0.63%)
```

To exit the program, type:

```text
exit
```

or

```text
quit
```

---

## Example

**Input:**

```text
Please enter a symbol:
AAPL
```

**Output:**

```text
Thu Mar 19 14:25:00 2026
Apple Inc. (AAPL)
175.23 +1.45 (+0.83%)
```

---

## Error Handling

The program includes handling for:

* Empty input
* Invalid stock symbols
* Network connection issues
* API/data retrieval errors

Example:

```text
Please enter a symbol: INVALID123
Error: Invalid symbol or no market data found for 'INVALID123'.
```

---

## Project Structure

```
stock-cli-project/
│── main.py          # Main application script
│── README.md        # Project documentation
```

---

## Notes

* The application uses **yfinance**, which is an unofficial wrapper around Yahoo Finance.
* Company names and stock prices are retrieved in real-time and may vary slightly depending on the data source.
* This project is intended for educational purposes.

---

## Future Improvements

* Add graphical interface (GUI)
* Support historical data and charts
* Allow multiple stock comparisons
* Add logging and configuration options

---

## Author

Gayathri

---

## License

This project is for academic use and learning purposes.
