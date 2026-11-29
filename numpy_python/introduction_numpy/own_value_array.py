import numpy as np

# ========================================================================
# creating with own values
# ========================================================================

# creating array with own values (declear any value you want) using full method
# format -> np.ones(shape , value)

print("creating array with own values.....")
print("in one dimensional array..")

filled_array = np.full(4 , 7)
print(filled_array)
print("-----------------------------")

print("creating array with own values.....")
print("in two dimensional array..")

fill_array = np.full((5 , 4) , 8)
print(fill_array)
print("-----------------------------")

print("code execution successfully....")