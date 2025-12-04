import numpy as np

arr = np.array([[1,2],[3,4]])

new_arr = np.insert(arr,1,[5,6],axis=0)
print(new_arr)
new_arr2 = np.insert(arr,1,[5,6],axis=1)
print(new_arr2)
new_arr3 = np.insert(arr,1,[5,6],axis=None)
print(new_arr3)

'''
[[1 2]
 [5 6]
 [3 4]]

[[1 5 2]
 [3 6 4]]
 
[1 5 6 2 3 4]
'''