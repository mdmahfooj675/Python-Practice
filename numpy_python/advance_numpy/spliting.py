import numpy as np

# ========================================================================
# spliting in numpy
# ========================================================================

# horizontal stacking  ->   split the array in horizontal wise.        =>  np.hsplit()
# vertically stacking  ->   split the array in column wise.            =>  np.vsplit()
# equally  stacking    ->   split the array in equal wise.             =>  np.split()

arr = np.array([10 , 20 , 30 , 40 , 50 , 60 , 70 , 80])
print("original array : " , arr)


print("----------------------")

print("using equally split method : " , np.split(arr , 2))

print("code execution successfully...")