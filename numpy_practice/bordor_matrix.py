import numpy as np

# problem statment :- 

# 1. Border Matrix
# Create a 6×6 array of 1s, then make the inside (everything except the outer border) 0.
# Expected: 1s on the border, 0s inside.
# Hint: slicing like arr[1:-1, 1:-1].


arr = np.ones((6 , 6) , dtype = int)
print("data type of arr : " , arr.dtype)

arr[1 : -1 , 1 : -1] = 0 # for first row and column
print(arr)

print("code execution successfully....")