# ==========================================
# CodeAlpha Internship - Task 2
# Project: Stock Portfolio Tracker
# ==========================================

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 330
}

print("\n===== AVAILABLE STOCKS =====")
for stock, price in stock_prices.items():
    print(f"{stock} : ₹{price}")

stock_name = input("\nEnter stock name: ").upper()
quantity = int(input("Enter quantity: "))

if stock_name in stock_prices:
    price_per_share = stock_prices[stock_name]
    total_investment = price_per_share * quantity

    print("\n===== INVESTMENT SUMMARY =====")
    print("Stock Name      :", stock_name)
    print("Price per Share :", price_per_share)
    print("Quantity        :", quantity)
    print("Total Value     : ₹", total_investment)

    # FIXED FILE HANDLING
    with open("portfolio.txt", "a", encoding="utf-8") as file:
        file.write(f"Stock: {stock_name}, Quantity: {quantity}, Total: ₹{total_investment}\n")

    print("\n✔ Data saved successfully in portfolio.txt")

else:
    print("\n❌ Stock not available.")
