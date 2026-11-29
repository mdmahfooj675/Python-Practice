import numpy as np

# ========================================================================
# subset or sub array is extract of the main array
# ========================================================================

# format -> arr[start : stop : step]
# arr[start : stop] -> start to end -1

arr = np.array([10 , 20 , 30 , 40 , 50 , 60])

print("element from idx 1 to 4 : " , arr[1:5]) # idx 1 to 4
print("-------------------")

print("element from idx 0 to 4 : " , arr[ : 4]) # idx 0 to 4
print("-------------------")

print("every second element : " , arr[ : : 2]) # every second element
print("-------------------")

print("reverse of array : " , arr[ : : -1])
print("-------------------")

print("code execution successfully......")