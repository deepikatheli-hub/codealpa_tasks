
stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "MSFT": 300
}

stock = input("Enter stock name: ").upper()
quantity = int(input("Enter quantity: "))

if stock in stocks:
    total = stocks[stock] * quantity
    print("Total Investment:", total)
else:
    print("Stock not found")
