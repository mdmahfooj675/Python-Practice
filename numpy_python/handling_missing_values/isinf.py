import numpy as np

# ========================================================================
# handling missing in numpy
# isinf in numpy 
# ========================================================================

# when number exceed the limit -> infinite
# retrun -> True or False
# format -> np.isinf(array)

arr = np.array([10 , 20 , np.inf , 30 , 40 , np.inf])
print(np.isinf(arr))

print("----------------------")
print("code execution successfully...")

# answer format -> [False False True False False True]
# true -> number exceed the limit and it's infinite
# false -> number is not infinite