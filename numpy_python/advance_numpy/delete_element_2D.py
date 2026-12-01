import numpy as np

# ========================================================================
# delete in two dimensional array in numpy
# ========================================================================

# delete -> remove or delete an element in a certain idx

# format -> np.delete(arr , idx , value , axis = none)
# arr -> original array
# axis = 0 -> row wise
# axis = 1 -> column wise

arr_2D = np.array([[1 , 2 , 3] , [4 , 5 , 6]])
print("original two dimensional array... ")
print(arr_2D)

print("----------------------")

# axis = 0 -> it remove the element in row wise
new_arr_2D = np.delete(arr_2D , 0 , axis = 0)
print("updated two dimesional array (using row wise)....") 
print(new_arr_2D)

print("----------------------")

# axis = 1 -> it remove the element in column wise
new_arr_2D = np.delete(arr_2D , 0 , axis = 1)
print("updated two dimesional array (using column wise)....") 
print(new_arr_2D)

print("code execution successfully...")