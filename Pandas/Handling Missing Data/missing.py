import pandas as pd

data = {
    "Name":["a",None,"c","d","f","g","h","i"],
    "Age":[28,None,22,34,55,60,45,50],
    "Salary" : [50000,None,60000,25000,78000,60000,15000,100000],
    "Performance Score" : [85,None,78,92,88,89,86,99]
}

df = pd.DataFrame(data)
print(df)

print(df.isnull())
print(df.isnull().sum())

'''
    Name    Age  Salary  Performance Score
0  False  False   False              False
1   True   True    True               True
2  False  False   False              False
3  False  False   False              False
4  False  False   False              False
5  False  False   False              False
6  False  False   False              False
7  False  False   False              False

Name                 1
Age                  1
Salary               1
Performance Score    1
dtype: int64
'''