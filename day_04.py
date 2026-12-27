btc_amount = 2    # int: whole number
btc_price = 87250.5     #float: number with decimals

print(type(btc_amount))
print(type(btc_price))
print(btc_amount * btc_price)

print(10 / 4)   # division: always float
print(10 // 4)  # float division: drops the decimals
print(10 % 4)   # remainder
print(2 ** 10)  # power

print(0.1 + 0.2)

total = 0.1 + 0.2
print(round(total, 2))
print(round(87250.5678, 2))

from decimal import Decimal

a = Decimal("0.1")
b = Decimal("0.2")
print(a + b)


trade = Decimal("1250.00")
fee_rate = Decimal("0.001")
fee = trade * fee_rate
print(fee)


asset = "Bitcoin"
price = 87250.5
print(f"{asset} price: {price} USD")


value = 34000
change = 0.05432

print(f"Value: {value:,.2f} USD")
print(f"Change: {change:.2%}")

holdings = 0.4
btc_price = 87250
position = holdings * btc_price

print("-" * 30)
print(f"Asset:       Bitcoin (BTC)")
print(f"Holdings:    {holdings} BTC ")
print(f"Price:       {btc_price:,.2f} USD")
print("-" * 30)


print(f"Price: {btc_price} USD")