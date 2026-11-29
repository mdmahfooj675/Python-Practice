import numpy as np 

# simple example of an array
# store the marks of five student and print it

marks = [88 , 95 , 79 , 90 , 98]

for mark in marks:
    print("marks : " , mark)

print("-----------------------------")

# ========================================================================

# simple example of one dimensional array
# it simply list of numbers that stores in a single row
print("one dimensional array.....")

arr_1D = np.array([10 , 20 , 30 , 40 , 50 , 60 , 70 , 80 , 90])
print(arr_1D)
print("-----------------------------")

# ========================================================================

# simple example of two dimensional array
# it's combination of rows and column
print("two dimensional array.....")

arr_2D = np.array([[1 , 2 , 3 , 4 , 5 ],
                   [6 , 7 , 8 , 9 , 10],
                   [11 , 12 , 13 , 14 , 15]])

print(arr_2D)
print("-----------------------------")

# ========================================================================

# simple example of multidimensional array
# it store the data in the row and column format
print("multi-dimensional array....")

matrix = np.array([[2 , 4 , 6 , 8 , 10 ],
                   [12 , 14 , 16 , 18 , 20]])

print(matrix)

print("code execution successfully....")