"""
Stock Portfolio Tracker
------------------------
A simple stock tracker that calculates total investment based on
manually defined (hardcoded) stock prices.

Concepts used: dictionary, input/output, basic arithmetic, file handling.
"""

STOCK_PRICES = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 145,
    "MSFT": 410,
    "META": 480,
}


def show_available_stocks():
    print("\nAvailable stocks and prices (per share):")
    for symbol, price in STOCK_PRICES.items():
        print(f"  {symbol:<6} : ${price}")


def get_portfolio():
    portfolio = {}
    print("\nEnter stock symbol and quantity. Type 'done' as the symbol to finish.")

    while True:
        symbol = input("\nStock symbol: ").upper().strip()

        if symbol == "DONE":
            break

        if symbol not in STOCK_PRICES:
            print("Stock not found in price list. Try again.")
            continue

        try:
            quantity = int(input(f"Quantity of {symbol}: "))
            if quantity <= 0:
                print("Quantity must be a positive number.")
                continue
        except ValueError:
            print("Please enter a valid whole number for quantity.")
            continue

        portfolio[symbol] = portfolio.get(symbol, 0) + quantity
        print(f"Added {quantity} share(s) of {symbol}.")

    return portfolio


def calculate_investment(portfolio):
    breakdown = []
    total = 0
    for symbol, quantity in portfolio.items():
        price = STOCK_PRICES[symbol]
        value = price * quantity
        total += value
        breakdown.append((symbol, quantity, price, value))
    return breakdown, total


def save_report(breakdown, total, filename="portfolio_report.txt"):
    with open(filename, "w") as f:
        f.write("Stock Portfolio Report\n")
        f.write("=" * 40 + "\n")
        f.write(f"{'Symbol':<8}{'Qty':<6}{'Price':<10}{'Value':<10}\n")
        f.write("-" * 40 + "\n")
        for symbol, quantity, price, value in breakdown:
            f.write(f"{symbol:<8}{quantity:<6}${price:<9}${value:<9}\n")
        f.write("-" * 40 + "\n")
        f.write(f"Total Investment: ${total}\n")
    print(f"\nReport saved to {filename}")


def main():
    print("=" * 40)
    print("Stock Portfolio Tracker")
    print("=" * 40)

    show_available_stocks()
    portfolio = get_portfolio()

    if not portfolio:
        print("\nNo stocks entered. Exiting.")
        return

    breakdown, total = calculate_investment(portfolio)

    print("\nPortfolio Summary")
    print("-" * 40)
    for symbol, quantity, price, value in breakdown:
        print(f"{symbol:<8}{quantity:<6}${price:<9}${value:<9}")
    print("-" * 40)
    print(f"Total Investment Value: ${total}")

    choice = input("\nSave this report to a file? (y/n): ").lower().strip()
    if choice == "y":
        save_report(breakdown, total)


if __name__ == "__main__":
    main()
