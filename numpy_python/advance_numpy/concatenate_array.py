import numpy as np

# ========================================================================
# concatenate in numpy
# ========================================================================

# concatenate -> merge two different array into a single array

# format => np.concatenate((arr1 , arr2) , axis = None)
# axis 0 > vertical stacking
# axis 1 > horizontal stacking

arr1 = np.array([10 , 20 , 30 , 40 , 50])
print("first array : " , arr1)
print("----------------------")

arr2 = np.array([60 , 70 , 80 , 90, 100])
print("second array : " , arr2)
print("----------------------")

new_arr = np.concatenate((arr1 , arr2))
print("merge array : " , new_arr)
print("----------------------")

print("code execution successfully...")