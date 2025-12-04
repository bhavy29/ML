
import pandas as pd

data = {
    "Name":['Arun', 'Varun', 'Karun'],
    "Age":[28,34,22],
    "Salary":[100000,200000,30000]
}

df = pd.DataFrame(data)

df.sort_values(by=["Age","Salary"],ascending=[False,True],inplace=True)
print(df)