import numpy as np

# ========================================================================
# append in numpy
# ========================================================================

# append -> add an element at the end of the array

# format -> np.append(arr , idx , value)
# arr -> original array

arr = np.array([10 , 20 , 30])
print("original array : " , arr)

print("----------------------")

new_arr = np.append(arr , [40 , 50 , 60])
print("updated  array : " , new_arr)

print("code execution successfully....")