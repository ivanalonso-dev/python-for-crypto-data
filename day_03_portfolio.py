eth_price = 3000
eth_holdings = 2.5
sol_price = 150
sol_holdings = 10

eth_position = eth_price * eth_holdings
sol_position = sol_price * sol_holdings
total_position = eth_position + sol_position

print("The Ethereum position is:", eth_position, "USD")
print("The Solana position is:", sol_position, "USD")
print("The total position is:", total_position, "USD")

