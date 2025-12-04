# # """
# # 1- How big is our data set
# # 2- What are the names of columns 

# # shape & columns --> both are attributes
# # """

# import pandas as pd


# data = {
#     "Name":["a","b","c","d","f","g","h","i"],
#     "Age":[28,34,22,34,55,60,45,50],
#     "Salary" : [50000,40000,60000,25000,78000,60000,15000,100000],
#     "Performance Score" : [85,90,78,92,88,89,86,99]
# }

# df = pd.DataFrame(data)
# print(df)
# print(f'Shape: {df.shape}')
# print(f'Columns Names: {df.columns}')

# '''
#   Name  Age  Salary  Performance Score
# 0    a   28   50000                 85
# 1    b   34   40000                 90
# 2    c   22   60000                 78
# 3    d   34   25000                 92
# 4    f   55   78000                 88
# 5    g   60   60000                 89
# 6    h   45   15000                 86
# 7    i   50  100000                 99
# Shape: (8, 4) --> rows,col
# Columns Names: Index(['Name', 'Age', 'Salary', 'Performance Score'], dtype='object')
# '''

import pandas as pd

data = {
    "Name":['Arun', 'Varun', 'Karun','Narun','Marun'],
    "Age":[28,34,22,34,28],
    "Salary":[50000,60000,45000,52000,48000]
}

df = pd.DataFrame(data)

gropdf = df.groupby('Age')['Salary'].sum()
print(gropdf)
