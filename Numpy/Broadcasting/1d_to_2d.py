import numpy as np

# Create a 2D array
arr_2d = np.array([[1, 2, 3],
                   [4, 5, 6]])

# Create a 1D array
arr_1d = np.array([10, 20, 30])

# Add both arrays using broadcasting
result = arr_2d + arr_1d

print(result)