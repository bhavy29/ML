import numpy as np

a = np.array([1,2,3,4,5,6])

print(np.split(a,6)) # [array([1]), array([2]), array([3]), array([4]), array([5]), array([6])]
print(np.split(a,2)) # [array([1, 2, 3]), array([4, 5, 6])]