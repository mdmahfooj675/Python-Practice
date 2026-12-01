import numpy as np

# ========================================================================
# fancy indexing in numpy
# ========================================================================

# fancy indexing -> select multiple element at one time 
# and print the values of the respected index

arr = np.array([10 , 20 , 30 , 40 , 50 , 60])

print("values of the idx ...")
print(arr[[0 , 1 , 2 , 3 , 4 , 5 , -1]])

print("code execution successfully......")