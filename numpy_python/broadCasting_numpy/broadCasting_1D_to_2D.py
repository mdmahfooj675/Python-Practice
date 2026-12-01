import numpy as np

# ========================================================================
# broad casting in one dimensional to two dimensioanl array
# also it's the example of matching broad casting
# ========================================================================

# 2*3 matrix or two dimensional array
matrix = np.array([[1 , 2 , 3] , [4 , 5 , 6]])

# one dimensional array
vector = np.array([10 , 20 , 30])

result = matrix + vector

print("updated array ....")
print(result)
print("----------------------")

print("code execution successfully...")