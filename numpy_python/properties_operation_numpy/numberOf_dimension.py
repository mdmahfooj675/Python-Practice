import numpy as np

# ========================================================================
# ndim -> number of dimension 
# ========================================================================

# it return the number of dimension

arr_1D = np.array([1 , 2 , 3 , 4 , 5])

arr_2D = np.array([[1 , 2 , 3 , 4 , 5] , [6 , 7 , 8 , 9 , 10]])

arr_3D = np.array([[[1 , 2 ] , [ 3 , 4 ] ,[5 , 6]]])

print("number of dimension in arr_1D : " , arr_1D.ndim)
print("number of dimension in arr_2D : " , arr_2D.ndim)
print("number of dimension in arr_3D : " , arr_3D.ndim)

print("code execution successfully....")