# Raw market data
raw_line = "  eth-usd , 3456.789 ,    0xA1b2C3d4E5f6A7b8C9d0E1f2A3b4C5d6E7f8A9b0  "
print(f"[{raw_line}]")

clean_line= raw_line.strip()
parts= clean_line.split(",")

pair = parts[0].strip().upper().replace("-", "/")
print(pair)

price = float(parts[1].strip())
print(price)

wallet = parts[2].strip()
short = f"{wallet[:6]}...{wallet[-4:]}"
print(short)

print("-" * 42)
print(f"Pair:      {pair}")
print(f"Price:     {price:,.2f}")
print(f"Wallet:    {short}")
print("-" * 42)