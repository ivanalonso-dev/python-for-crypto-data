# trade
buy_price = 3200
sell_price = 3456
amount = 0.5
profit = (sell_price - buy_price) * amount
print(f"Profit: {profit:,.2f} USD")     #Profit: 128.00 USD

print(sell_price > buy_price)   # true
print(profit < 0)               # false
print(amount == 0.5)            # true
print(amount != 1)              # true

is_profit = profit > 0
print(is_profit)
print(type(is_profit))          # class bool

cost = buy_price * amount
pct = profit / cost * 100
print(f"Return: {pct:.2f} %") 

good_trade = is_profit and pct > 5
big_move = pct > 20 or pct < -20
print(good_trade)
print(big_move)
print(not is_profit)


print( 5 < pct < 10)

pair = "ETH-USDT"
print(pair== "eth-usdt")
print(pair.lower() == "eth-usdt")

