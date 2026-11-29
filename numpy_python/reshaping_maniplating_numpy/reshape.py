import numpy as np

# ========================================================================
# reshaping of an array 
#  reshaping does not creat copy , it return view
# ========================================================================

# reshape(row , column) specify new shape
# if dimension match (it is the condition must have to fulfill)

arr = np.array([1 , 2 , 3 , 4 , 5 , 6])

print("reshaping of an array in 2 rows and 3 column....")
print(arr.reshape(2,3))
print("----------------------")

print("code execution successfully....")