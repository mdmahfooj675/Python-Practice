import numpy as np

# ========================================================================
# creating with default values
# ========================================================================

# creating array with default values using zeros method
# format -> np.zeros(shape)
# ex for one_D array -> (3)
# ex for two_D array -> (3 ,3)

print("creating array with default values.....")
print("in one dimensional array..")

zeros_array = np.zeros(3)
print(zeros_array)
print("-----------------------------")

print("creating array with default values.....")
print("in two dimensional array..")

zero_oneD = np.zeros((4 , 4))
print(zero_oneD)
print("-----------------------------")

print("code execution successfully....")