
# Stock Portfolio Tracker

stock_prices = {
    "TCS": 3500,
    "INFOSYS": 1800,
    "RELIANCE": 2900,
    "WIPRO": 500,
    "HCL": 1600
}

portfolio = {}
total_investment = 0

print("Welcome to Stock Portfolio Tracker!")
print("\nAvailable Stocks:")
print(stock_prices)

n = int(input("\nHow many stocks do you want to buy? "))

for i in range(n):
    stock_name = input("Enter stock name: ").upper()
    quantity = int(input("Enter quantity: "))

    if stock_name in stock_prices:
        value = stock_prices[stock_name] * quantity
        portfolio[stock_name] = quantity
        total_investment += value

        print("Stock Value:", value)

    else:
        print("Stock not available!")

print("\n----- Your Portfolio -----")

for stock, quantity in portfolio.items():
    print(stock, "Quantity:", quantity)

print("Total Investment: Rs.", total_investment)

# Save portfolio to a text file
with open("portfolio.txt", "w") as file:
    file.write("Stock Portfolio Tracker\n")
    file.write(str(portfolio) + "\n")
    file.write("Total Investment: Rs. " + str(total_investment))

print("\nPortfolio saved successfully!")
