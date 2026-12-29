# Trade log line
log = "2026-12-29 14:05:33;0x5c504ed432cb51138bcf09aa5e8a410dd4a1e204ef84bfed1be16dfba1b22060;ETH-USDT;0.75"
print(log)
print(len(log))

date = log[:10]
hour = log[11:19]
tx_hash = log[20:86]
short_hash = f"{tx_hash[:6]}...{tx_hash[-4:]}"
pair = log[87:95]
change = log[96:100]

# Trade card
print("-" * 40)
print(f"Date:     {date}")
print(f"Time:     {hour}")
print(f"Hash:     {short_hash}")
print(f"Bought:   {pair}")
print(f"Change :  {change}")
print("-" * 40)