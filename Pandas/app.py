import pandas as pd

# read data from CSV file into dataframe(2d array) 
# df = pd.read_csv("sales_data_sample.csv",encoding="latin1")
# print(df)

# df = pd.read_csv('sales_data_sample.csv', encoding="latin1")
# print(df)

# df = pd.read_excel('output.xlsx')
# print(df)

# df = pd.read_json("sample_Data.json")
# print(df)

# import pandas as pd

# Sample DataFrame
df = pd.DataFrame({
    'Name': ['Amit', 'Riya', 'John', 'Neha'],
    'Age':  [21, 22, 23, 24],
    'Marks': [80, 85, 78, 90]
})

print("Original Data:")
print(df)

# -------------------- 1. SLICING --------------------
# Select first 2 rows
slice_df = df.iloc[0:2]
print("\nSliced Data (first 2 rows):")
print(slice_df)

# -------------------- 2. DICING --------------------
# Selecting specific rows and columns
dice_df = df.loc[1:3, ['Name', 'Marks']]
print("\nDiced Data (Rows 1-3 and Name, Marks columns):")
print(dice_df)

# -------------------- 3. CONCATENATION --------------------
df2 = pd.DataFrame({
    'Name': ['Sara'],
    'Age': [25],
    'Marks': [88]
})

concat_df = pd.concat([df, df2], ignore_index=True)
print("\nConcatenated DataFrame:")
print(concat_df)

# -------------------- 4. TRANSFORMATION --------------------
# Increase all marks by 10
df['Marks'] = df['Marks'].apply(lambda x: x + 10)
print("\nTransformed Data (Marks +10):")
print(df)
