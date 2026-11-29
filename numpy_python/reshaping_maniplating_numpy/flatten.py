import numpy as np

# ========================================================================
# flattening array
# ========================================================================

# ravel() -> it returns a view
# flatten() -> it return a copy

arr_2D = np.array([[10 , 20 , 30] , [40 , 50 , 60]])

print("using ravel : " , arr_2D.ravel())
print("using flatten : " , arr_2D.flatten())
print("----------------------")

print("code execution successfully....")