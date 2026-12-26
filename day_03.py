asset = "Bitcoin"
symbol = "BTC"
price = 50000

print("Asset:", asset)
print("Symbol:", symbol)
print("Price:", price)

holdings = 0.25
is_stablecoin = False

print(type(asset))
print(type(price))
print(type(holdings))
print(type(is_stablecoin))

value = holdings * price
print("Position value:", value, "USD")


price = 95000
value = holdings * price
print("New price:", price, "USD")
print("New position value:", value, "USD")


print(price)

print("Price: ",  price)