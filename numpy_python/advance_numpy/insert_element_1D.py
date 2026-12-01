import numpy as np

# ========================================================================
# insert an element in one dimensional array
# ========================================================================

# insert -> add an element in a certain idx

# format -> np.insert(arr , idx , value , axix = none)
# arr -> original array
# axix = 0 => row wise
# axix = 1 => column wise

arr = np.array([10 , 20 , 30 , 40 , 50 , 60])
print("original array : " , arr)

print("----------------------")

new_arr = np.insert(arr , 2 , 25 )
print("updated 1D array : " , new_arr)

print("code execution successfully....")