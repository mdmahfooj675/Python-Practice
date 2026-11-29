import numpy as np

# ========================================================================
# accessing the element of an array
# ========================================================================

# format for 1D array -> array[idx]
# format for 2D array -> array[row , cloumn]

arr = np.array([10 , 20 , 30 , 40 , 50])

print("element at idx 0 : " , arr[0])
print("element at idx 1 : " , arr[1])
print("element at idx 2 : " , arr[2])
print("element at idx 3 : " , arr[3])
print("element at idx 4 : " , arr[4])
print("element at last idx : " , arr[-1])

print("code execution successfully....")