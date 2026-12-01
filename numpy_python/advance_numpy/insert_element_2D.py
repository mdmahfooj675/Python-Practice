import numpy as np

# ========================================================================
# insert an element in two dimensional array
# must give the axis value in 2D array
# ========================================================================

# insert -> add an element in a certain idx

# format -> np.insert(arr , idx , value , axix = none)
# arr -> original array
# axix = 0 => row wise
# axix = 1 => column wise

arr_2D = np.array([[10 , 20] , [30 , 40]])
print("original array....")
print(arr_2D)

print("----------------------")

# asix = 1 -> it insert the column wise
new_arr_2D = np.insert(arr_2D , 1 , [50 , 60] , axis = 1)
print("updated 2D array in column wise....")
print(new_arr_2D)

print("----------------------")

# asix = 0 -> it insert the row wise
new_arr_2D = np.insert(arr_2D , 1 , [50 , 60] , axis = 0)
print("updated 2D array in row wise....")
print(new_arr_2D)

print("----------------------")

# asix = None -> it insert all the element in row wise
new_arr_2D = np.insert(arr_2D , 1 , [50 , 60] , axis = None)
print("updated 2D array when axis is None ....")
print(new_arr_2D)

print("code execution successfully....")