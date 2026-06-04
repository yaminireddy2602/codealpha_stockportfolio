stocks = {
    "AAPL": 180,
    "TSLA": 250,
    "GOOGL": 140,
    "MSFT": 420,
    "AMZN": 190,
    "META": 500,
    "NFLX": 650,
    "NVDA": 1200,
    "IBM": 170,
    "ORCL": 140,
    "INTC": 35,
    "AMD": 165,
    "SAP": 200,
    "ADBE": 550,
    "CRM": 300,
    "UBER": 75,
    "PYPL": 65,
    "SONY": 95,
    "DIS": 110,
    "BABA": 85
}

total_investment = 0

n = int(input("How many different stocks do you own? "))

for i in range(n):
    stock_name = input("\nEnter Stock Name: ").upper()
    quantity = int(input("Enter Quantity: "))

    if stock_name in stocks:
        investment = stocks[stock_name] * quantity
        total_investment += investment
        print("Investment Value =", investment)
    else:
        print("Stock not found!")

print("\n========================")
print("Total Investment Value =", total_investment)
print("========================")

# Save result to a text file
with open("portfolio.txt", "w") as file:
    file.write("Total Investment Value = " + str(total_investment))

print("Result saved in portfolio.txt")

