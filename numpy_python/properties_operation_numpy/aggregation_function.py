import numpy as np

# ========================================================================
# changing the data type of an array 
# ========================================================================

arr = np.array([10 , 20 , 30 , 40 , 50])

# 1 -> np.sum(arr) => it add all the element
print("using sum function : " , np.sum(arr))
print("------------------------")

# 2 -> np.mean(arr) => it give the average
print("using mean function : " , np.mean(arr))
print("------------------------")

# 3 -> max(arr) => it give the max value of element
print("using max function : " , np.max(arr))
print("------------------------")

# 1 -> np.min(arr) => it give the min value of element
print("using min function : " , np.min(arr))
print("------------------------")

# 1 -> np.std(arr) => it give the standerd deviation 
print("using standerd deviation function : " , np.std(arr))
print("------------------------")

# 1 -> np.var(arr) => it give the varience the element
print("using varience  function : " , np.var(arr))
print("------------------------")

print("code execution successfully.....")