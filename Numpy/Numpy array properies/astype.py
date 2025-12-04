import numpy as np

arr = np.array([1.2,3.4,5.6])
int_arr = arr.astype(int)

print(int_arr) # [1 3 5]
print(int_arr.dtype) # int64