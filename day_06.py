# Transaction hash
tx_hash = "0x5c504ed432cb51138bcf09aa5e8a410dd4a1e204ef84bfed1be16dfba1b22060"
print(tx_hash)
print(len(tx_hash))  

# wallet 42 characters or 0x + 40 characters
# hash 66 characters or 0x + 64 characters

#Slicing: start is included, stop is not
print(tx_hash[0:2])      # 0x
print(tx_hash[2:10])     # 5c504ed4
body = tx_hash[2:]
print(len(body))         #64


digits = "0123456789"
print(digits[::2])
print(digits[1::2])
print(digits[::-1])

# print(tx_hash[100])
print(tx_hash[60:100])     # slicing never sails


# find the dash
pair = "SOL-USDT"
dash = pair.find("-")
print(dash)
base = pair[:dash]
quote = pair[dash + 1:]
print(base)
print(quote)

print(pair.find("ETH"))   # -1


print(tx_hash.count("0"))
print(pair.count("T"))     #2


block_time = "2026-12-29 14:05:33"
year = block_time[:4]
month = block_time[5:7]
day = block_time[8:10]
hour = block_time [11:]
print(f"Year: {year} | Month: {month} | Day: {day} | Time: {hour}")



