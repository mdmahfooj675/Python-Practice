import numpy as np

# ========================================================================
# changing the data type of an array 
# ========================================================================

arr = np.array([1.2 , 4.3 , 5.6 , 9.0 ])
print("before conversion data type of array : " , arr.dtype)

int_arr = arr.astype(int)

print("array : " , int_arr)
print("after conversion data type of array : " , int_arr.dtype)

print("code execution successfully...")