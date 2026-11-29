import numpy as np

# ========================================================================
# checking the shape of an array 
# ========================================================================

# check the shape of array -> give int value 
# like (2 ,3) -> 2 rows and 3 colums

arr_2D = np.array([[1 , 2 , 3 , 4 , 5],
                   [6 , 7 , 8 , 9 , 10 ]])

print("printing two D array")
print(arr_2D)

print("-------------------------")

print("shape of the array : " , arr_2D.shape)

print("code execution successfully....")