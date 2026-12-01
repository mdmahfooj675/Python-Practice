import numpy as np

# ========================================================================
# stacking in numpy
# ========================================================================

# horizontal stacking -> in a single row
# vertically stacking -> like 2D array

# format 
# for row or horizontal :-  vstack()
# for column or vertical :- hstack()

arr1 = np.array([10 , 20 , 30])
arr2 = np.array([40 , 50 , 60 ])

print("for row or vertical stack....")
print(np.vstack((arr1 , arr2)))


print("----------------------")

print("for row or horizontal stack....")
print(np.hstack((arr1 , arr2)))

print("code execution successfully...")