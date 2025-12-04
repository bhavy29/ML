# dropna()

import pandas as pd

data = {
    "Name":["a",None,"c","d","f","g","h","i"],
    "Age":[28,None,22,34,55,60,45,50],
    "Salary" : [50000,None,60000,25000,78000,60000,15000,100000],
    "Performance Score" : [85,None,78,92,88,89,86,99]
}

df = pd.DataFrame(data)
print(df)

df.dropna(axis=0,inplace=True)
print(df)

df.dropna(axis=1,inplace=True)
print(df)