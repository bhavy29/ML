import numpy as np

# arr = np.array([1,2,3,4,5,6,7,8])

# multi D ---> 1 D

# .ravel() -> view
# .flatten() -> copy

arr = np.array([[1,2,3],[4,5,6]])

print(arr.ravel())
print(arr.flatten())

'''
[1 2 3 4 5 6]
[1 2 3 4 5 6]
'''