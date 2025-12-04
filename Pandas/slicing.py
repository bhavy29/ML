import pandas as pd

# Creating a dictionary with your data
data = {
    "Name": ["Raj", "Neha", "Arjun", "Priya", "Karan"],
    "Age": [22, 25, 28, 24, 26],
    "City": ["Delhi", "Mumbai", "Bangalore", "Chennai", "Kolkata"]
}

# Converting dictionary to DataFrame
df = pd.DataFrame(data)

# Display DataFrame
print(df)

# 1 row slicing 
print(df[0:3])   # first 3 rows (index 0 to 2)

# 2 cols slicing
print(df[["Age","City"]])