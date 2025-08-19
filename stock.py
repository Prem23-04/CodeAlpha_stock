# Hardcoded stock prices
stock_prices = {"AAPL": 180, "TSLA": 250, "MSFT": 320, "GOOGL": 140}

portfolio = {}
total_value = 0

print("📊 Simple Stock Portfolio Tracker")
print("Available stocks:", ", ".join(stock_prices.keys()))

while True:
    stock = input("Enter stock symbol (or 'done' to finish): ").upper()
    if stock == "DONE":
        break
    if stock not in stock_prices:
        print("❌ Stock not available.")
        continue

    qty = int(input(f"Enter quantity for {stock}: "))
    value = stock_prices[stock] * qty
    total_value += value
    portfolio[stock] = portfolio.get(stock, 0) + qty

print("\n--- Portfolio Summary ---")
for stock, qty in portfolio.items():
    print(f"{stock}: {qty} shares worth ${stock_prices[stock] * qty}")

print(f"\n💰 Total Investment Value: ${total_value}")
