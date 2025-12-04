# step 1 sample data frame 

import pandas as pd

data = {
    "Name":["a","b","c","d","f","g","h","i"],
    "Age":[28,34,22,34,55,60,45,50],
    "Salary" : [50000,40000,60000,25000,78000,60000,15000,100000],
    "Performance Score" : [85,90,78,92,88,89,86,99]
}

df = pd.DataFrame(data)

print(df)

print("Descriptive Statistics")
print(df.describe())