import numpy as np

# ========================================================================
# fast vectorization in numpy
# ========================================================================

# vectorization is fast 
# work effectively with large data
# did not need to use loops

arr1 = np.array([10 , 20 , 30 , 40 , 50])
arr2 = np.array([5 , 10 , 15 , 20 , 25])

new_arr = arr1 + arr2
print("updated arr : " , new_arr)

print("----------------------")
print("code execution successfully...")