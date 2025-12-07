# Hardcoded dictionary with stock prices (example)
stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "AMZN": 130,
    "MSFT": 320
}

print("===== STOCK PORTFOLIO TRACKER =====")
print("Available stocks and prices:")
for stock, price in stock_prices.items():
    print(f"{stock}: ${price}")

total_value = 0

while True:
    stock_name = input("\nEnter stock symbol (or type 'done' to finish): ").upper()

    if stock_name == "DONE":
        break

    if stock_name not in stock_prices:
        print("Stock not found! Please choose from the available list.")
        continue

    try:
        qty = int(input(f"Enter quantity of {stock_name}: "))
    except ValueError:
        print("Please enter a valid number.")
        continue

    # Calculate investment
    investment = stock_prices[stock_name] * qty
    total_value += investment

    print(f"Added: {qty} shares of {stock_name} worth ${investment}")

print("\n===== SUMMARY =====")
print(f"Total investment value: ${total_value}")

# Optional file saving
save = input("\nDo you want to save the result in a text file? (yes/no): ").lower()

if save == "yes":
    with open("portfolio_report.txt", "w") as file:
        file.write("STOCK PORTFOLIO REPORT\n")
        file.write(f"Total Investment Value: ${total_value}\n")
    print("Report saved as portfolio_report.txt")
else:
    print("Report not saved.")
