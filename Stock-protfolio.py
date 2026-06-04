stock_prices={ 
    "AAPL": 150,
    "TSLA":200,
    "META":175,
    "NVDA":100,
    "MSFT":400
}
total_investment=0
print("-------STOCK PROTFOLIO TRACKER-----")
for stock in stock_prices:
    quantity=int(input(f"ENTER QUANITIY OF {stock}:"))
    investment=quantity*stock_prices[stock]
    total_investment+=investment              
print("\n Total Investment Value:",total_investment,"$")
with open("protfolio.txt","w")as file:
    file.write(f"Total Investment Value:{total_investment}$")  
print("Protfolio saved to protfolio.txt")