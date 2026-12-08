# problem statment :-

# 2. Row and Column Pattern
# Create a 5×5 array of zeros. Set every alternate row (starting from row 0) to 1.
# Hint: you only need the row part of the slice.

import numpy as np

arr = np.ones((5 , 5) , dtype = int)

arr[ : : 2 , : : 1] = 0
print(arr)

print("-----------------------------")

arr[ : : 1 , : : 2] = 0
print(arr)