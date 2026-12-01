import numpy as np

# ========================================================================
# handling missing in numpy
# ========================================================================

# format -> np.isnan(array , nan = value)
# default value = 0

# with defalut value
arr = np.array([10 , 20 , np.nan , 30 , 40 , np.nan])

cleaned_arr = np.nan_to_num(arr)
print("nan to num with default value : " , cleaned_arr)
print("----------------------")

# with non defalut or user number
# format -> np.nan_to_num(array , nan = value)

clean_arr = np.nan_to_num(arr , nan = 100)
print("nan to num with user number : " , clean_arr)
 
print("code execution successfully...")