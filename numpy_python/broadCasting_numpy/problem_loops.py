import numpy as np

# ========================================================================
# need of broad casting in numpy
# ========================================================================

prices = [100 , 200 , 300 , 400 , 500]
discount = 10

final_prices = []

for price in prices:
    final_price = price - (price * discount / 100)
    final_prices.append(final_price)

print("price before discount : " , prices)
print("final prices of product : " , final_prices)

print("----------------------")

print("code execution successfully...")