address = "0xA1b2C3d4E5f6A7b8C9d0E1f2A3b4C5d6E7f8A9b0"
print(address)
print(len(address))

print(address[0])   #first character
print(address[1])   #second character
print(address[2])   #third character

print(address[:6])  #first 6 characters
print(address[:-4]) #last 4 characters
short = f"{address[:6]}...{address[-4:]}"
print(short)

raw_symbol = "   btc   "
clean = raw_symbol.strip().upper()
print(f"[{raw_symbol}]")
print(f"[{clean}]")

pair = "ETH-USD"
parts = pair.split("-")
print(parts)
print(parts[0])
print(parts[1])

print(pair.replace("-", "/"))


print("USD in pair")
print("BTC in pair")
print(address.startswith("0x"))

symbol = "btc"
symbol.upper()
print(symbol)