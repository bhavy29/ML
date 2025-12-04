# 5.Label the program written in problem 4 with comments.

import os

# Specify the directory you want to list
directory_path = "/Program Files"

# List all files and directories in the specified path
contents = os.listdir(directory_path)

# Print each item
for item in contents:
    print(item)