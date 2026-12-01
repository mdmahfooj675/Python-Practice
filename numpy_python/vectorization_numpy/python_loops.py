import numpy as np

# ========================================================================
# vectorise operaation using loops in numpy
# ========================================================================

list1 = [1 , 2 , 3 , 4 , 5]
list2 = [6 , 7 , 8 , 9 , 10]

result = [x+y for x,y in zip(list1 , list2)]
print("updated list : " , result)

print("----------------------")
print("code execution successfully...")