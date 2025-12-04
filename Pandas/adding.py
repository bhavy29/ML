# adding col
import pandas as pd

data = {
    "Name":["a","b","c","d","f","g","h","i"],
    "Age":[28,34,22,34,55,60,45,50],
    "Salary" : [50000,40000,60000,25000,78000,60000,15000,100000],
    "Performance Score" : [85,90,78,92,88,89,86,99]
}

df = pd.DataFrame(data)
print(df)

# Method 1
df["Bonus"] = df["Salary"] * 0.1
print(df)

# Method 2 using insert(location, ""Col_Name", Some_data)
df.insert(0,"Id",[10,20,30,40,50,60,70,80])
print(df)