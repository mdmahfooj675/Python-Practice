import numpy as np

# ========================================================================
# delete in numpy
# ========================================================================

# delete -> remove or delete an element in a certain idx

# format -> np.delete(arr , idx , value , axix = none)
# arr -> original array

arr = np.array([10 , 20 , 30 , 40 , 50 , 60])
print("original array : " , arr)

print("----------------------")

new_arr = np.delete(arr , 0)
print("updated array : " , new_arr)

print("code execution successfully...")