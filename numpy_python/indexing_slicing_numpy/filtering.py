import numpy as np

# ========================================================================
# filering or boolean masking in numpy
# ========================================================================

# filtering -> it print those element that fullfill certain conditions

arr = np.array([10 , 20 , 30 , 40 , 50 , 60])

print("element lagrer than 25 : " , arr[arr > 25])
print("--------------------")

print("code execution successfully......")