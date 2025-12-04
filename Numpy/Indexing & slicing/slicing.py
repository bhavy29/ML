import numpy as np

arr = np.array([1,2,3,4,5,6,7,8])

#arr[start:stop:step]

print(arr[2:6:2])
print(arr[:2])     # 0 to n-1
print(arr[::2])     # every second element
print(arr[::-1])    # reverse entire arr