import numpy as np

a1 = np.array([1,2,3])
a2 = np.array([4,5,6])

print(np.vstack((a1,a2)))
'''
[[1 2 3]
 [4 5 6]]
'''


print(np.hstack(((a1,a2))))  # [1 2 3 4 5 6]