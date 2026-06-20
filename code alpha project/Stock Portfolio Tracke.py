# Stock Portfolio Tracker

stock_prices = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOG": 150,
    "MSFT": 300
}

stock = input("Enter Stock Name: ").upper()
quantity = int(input("Enter Quantity: "))

if stock in stock_prices:
    total = stock_prices[stock] * quantity

    print("\n----- Portfolio Details -----")
    print("Stock Name :", stock)
    print("Quantity   :", quantity)
    print("Share Price:", stock_prices[stock])
    print("Total Value:", total)

    with open("portfolio.txt", "w") as file:
        file.write(f"Stock Name: {stock}\n")
        file.write(f"Quantity: {quantity}\n")
        file.write(f"Share Price: {stock_prices[stock]}\n")
        file.write(f"Total Value: {total}\n")

    print("Result saved in portfolio.txt")

else:
    print("Stock not found!")
