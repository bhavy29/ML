# np.delete(arr,index,axis=None)
#                           |--> Delete from flattene arr

import numpy as np

arr = np.array([1,2,3,4,5,6,7])
new_arr = np.delete(arr,2)
print(new_arr)