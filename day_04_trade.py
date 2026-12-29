btc_amount = 0.4
btc_buy_price = 87250
comission = 0.001 #0.1%
btc_new_price = 92000

purchase = btc_amount * btc_buy_price
fee = comission * purchase
total_purchase = purchase + fee

new_valor = btc_new_price * btc_amount 
profit = new_valor - total_purchase
profit_pct = profit / total_purchase

print("-" * 36)
print("BTC PRICE CALCULATION")
print("-" * 36)
print(f"Purchase:          {purchase:,.2f} USD")
print(f"Fee:               {fee:,.2f} USD")
print(f"Total purchase:    {total_purchase:,.2f} USD")
print(f"New valor:         {new_valor:,.2f} USD")
print(f"Profit:            {profit:,.2f} USD")
print(f"Profit percentage: {profit_pct:.2%}")

