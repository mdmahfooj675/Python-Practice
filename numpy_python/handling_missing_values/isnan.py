import numpy as np

# ========================================================================
# handling missing in numpy
# ========================================================================

# format -> np.isnan(array)

arr = np.array([10 , 20 , np.nan , 30 , 40 , np.nan])
print(np.isnan(arr))

print("----------------------")
print("code execution successfully...")

# answer format -> [False False True False False True]
# true -> number is missing / have to update
# false -> number is present 


# we can not compare these two directly
print(np.nan == np.nan)