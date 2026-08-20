# Task 2 — Stock Portfolio Tracker

A simple command-line stock tracker that calculates total investment value
based on manually defined (hardcoded) stock prices.

## Features
- Hardcoded dictionary of stock symbols and their per-share prices
- User can enter multiple stocks and quantities
- Calculates per-stock value and total portfolio value
- Optionally saves a formatted report to a `.txt` file

## Concepts Used
Dictionaries, input/output, basic arithmetic, file handling (optional)

## How to Run
```bash
python stock_tracker.py
```

Enter a stock symbol (e.g. `AAPL`) and a quantity when prompted. Type
`done` as the symbol when you're finished adding stocks. You'll then see
a summary and can choose to save it to `portfolio_report.txt`.

## File Structure
```
Task2_Stock_Portfolio_Tracker/
├── stock_tracker.py       # Main script
├── portfolio_report.txt   # Generated report (created after running)
├── output.png             # Sample terminal output
└── README.md
```

## Sample Output
See `output.png` for a sample run and `portfolio_report.txt` for a sample
generated report.
