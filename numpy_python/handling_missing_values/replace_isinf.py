import numpy as np

# ========================================================================
# handling missing in numpy
# replace isinf in numpy 
# ========================================================================

# when number exceed the limit -> infinite
# retrun -> True or False
# format -> np.isinf(array)

arr = np.array([10 , 20 , np.inf , 30 , 40 , -np.inf])
print(np.isinf(arr))
print("----------------------")

clean_arr = np.nan_to_num(arr , posinf=100 , neginf=-100)
print("replace infinite values" , clean_arr)
 
print("----------------------")
print("code execution successfully...")

# answer format -> [False False True False False True]

# posinf -> positive integer
# neginf -> negative integer