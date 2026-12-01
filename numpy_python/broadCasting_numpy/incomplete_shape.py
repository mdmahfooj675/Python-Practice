import numpy as np

# ========================================================================
# need of broad casting in numpy
# ========================================================================

# arr1 is a two dimensional array
# size of arr1 -> (2*3)
arr1 = np.array([[1 , 2 , 3] , [4 , 5 , 6]])

# arr2 is a one dimensional array
# size of arr2 -> (2)
arr2 = np.array([10 , 20])

result = arr1 + arr2

# it through an error due to incomplete shpae between arr1 and arr2

print("updated array ...")
print(result)

print("----------------------")
print("code execution successfully...")