# problem statment :- 
# Checkerboard Matrix: Create an 8×8
# 8×8 NumPy array filled with zeros, and modify it so that it forms a checkerboard pattern of 0s and 1s (without using loops).

import numpy as np

# ========================================================================
# first way to solve the problem
# ========================================================================

zero_arr = np.zeros((8 , 8))
print(zero_arr)
print("before changind the data type : " , zero_arr.dtype)
print("-----------------------------")

int_arr = zero_arr.astype(int)
print(int_arr)
print("after changing the data type : " , int_arr.dtype)
print("-----------------------------")

int_arr[: : 2 , 1: : 2]= 1 # even rows and odd columns
int_arr[1 : : 2 , : : 2] = 1 # odd rows and even columns

print("updated checker board array...")
print(int_arr)

print("========================================================================")


# ========================================================================
# another way to solve the problem
# ========================================================================

arr = np.zeros((8, 8), dtype=int)
print()

arr[ : : 2, 1 : : 2] = 1    # even rows, odd columns
arr[1 : : 2, : : 2] = 1    # odd rows, even columns

print(arr)

print("code execution successfully....")