# fillna(value)

import pandas as pd

data = {
    "Name":["a",None,"c","d","f","g","h","i"],
    "Age":[28,None,22,34,55,60,45,50],
    "Salary" : [50000,None,60000,25000,78000,60000,15000,100000],
    "Performance Score" : [85,None,78,92,88,89,86,99]
}

df = pd.DataFrame(data)
print(df)

# df.fillna(0,inplace=True)
df['Age'].fillna(df['Age'].mean(), inplace=True)
df['Salary'].fillna(df['Salary'].mean(), inplace=True)
print(df) 