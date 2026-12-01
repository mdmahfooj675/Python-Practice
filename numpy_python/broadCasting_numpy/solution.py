import numpy as np

# ========================================================================
# need of broad casting in numpy
# ========================================================================

# by using broad casting did not need to use loops
# by using numpy it works more efficiently

prices = np.array([100 , 200 , 300 , 400 , 500])
discount = 10

final_price = prices - (prices * discount / 100)

print("final price : " , final_price)

print("code execution successfully...")