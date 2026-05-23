# Stock prices dictionary
stocks = {"AAPL": 180, "TSLA": 250, "GOOGLE": 150}

total = 0

# Input stock name
name = input("Enter stock name: ").upper()

# Input quantity
quantity = int(input("Enter quantity: "))

# Check stock and calculate
if name in stocks:
    total = stocks[name] * quantity
    print("Total investment:", total)
else:
    print("Stock not found")