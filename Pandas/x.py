
# # 🧪 Simple Case Study: Student Score Analysis with Pandas

# import pandas as pd
# import numpy as np
# import matplotlib.pyplot as plt

# # 1. Create DataFrame (assumed data)
# data = {
#     'StudentID': [1, 2, 3, 4, 5, 6],
#     'Name': ['Alice', 'Bob', 'Charlie', 'David', 'Eva', 'Frank'],
#     'Subject': ['Math', 'Math', 'Science', 'Science', 'Math', 'Science'],
#     'Score': [85, 90, np.nan, 78, 92, 88],
#     'Grade': ['B', 'A', 'B', 'C', 'A', 'B'],
#     'Passed': [True, True, True, False, True, True]
# }
# df = pd.DataFrame(data)
# print("🔹 Original Data:")
# print(df)

# # 2. Check for null values
# print("\n🔸 Null values per column:")
# print(df.isnull().sum())

# # 3. Fill missing values in 'Score' with mean
# df['Score'] = df['Score'].fillna(df['Score'].mean())

# # 4. Convert StudentID to string (typecasting)
# df['StudentID'] = df['StudentID'].astype(str)

# # 5. Rename column 'Score' to 'Marks'
# df = df.rename(columns={'Score': 'Marks'})

# # 6. Create new column 'Result' based on Marks
# df['Result'] = df['Marks'].apply(lambda x: 'Distinction' if x >= 90 else 'Pass')

# # 7. Map Grade to GPA
# grade_map = {'A': 4, 'B': 3, 'C': 2}
# df['GPA'] = df['Grade'].map(grade_map)

# # 8. Filter students from Math subject
# math_students = df[df['Subject'] == 'Math']
# print("\n🔸 Math Students:")
# print(math_students)

# # 9. Sort DataFrame by Marks descending
# df = df.sort_values(by='Marks', ascending=False)

# # 10. Group by Subject and calculate average marks
# subject_mean = df.groupby('Subject')['Marks'].mean()
# print("\n🔸 Average Marks per Subject:")
# print(subject_mean)

# # 11. Count of each result category
# result_count = df['Result'].value_counts()
# print("\n🔸 Result Distribution:")
# print(result_count)

# # 12. Create Pivot Table: Average Marks by Subject and Grade
# pivot = df.pivot_table(values='Marks', index='Subject', columns='Grade', aggfunc='mean', fill_value=0)
# print("\n🔸 Pivot Table:")
# print(pivot)

# # 13. Value counts for Grade
# print("\n🔸 Grade Distribution:")
# print(df['Grade'].value_counts())

# # 14. Reset and set index
# df = df.reset_index(drop=True)
# df = df.set_index('StudentID')

# # 15. Drop column 'Passed'
# df = df.drop(columns='Passed')

# # 16. Create column MarksSquared
# df['MarksSquared'] = df['Marks'].apply(lambda x: x**2)

# # 17. Replace 'Alice' with 'Alicia' in Name column
# df['Name'] = df['Name'].replace({'Alice': 'Alicia'})

# # 18. Check for duplicates
# print("\n🔸 Duplicates in DataFrame:", df.duplicated().sum())

# # 19. Plot bar chart of Marks
# df.plot(kind='bar', y='Marks', x='Name', title='Student Marks', color='skyblue')
# plt.ylabel('Marks')
# plt.tight_layout()
# plt.show()

# # 20. Plot pie chart of Result distribution
# result_count.plot(kind='pie', autopct='%1.1f%%', title='Result Distribution')
# plt.ylabel('')
# plt.tight_layout()
# plt.show()

# # Final DataFrame and Output Summary
# print("\n📘 Final DataFrame:")
# print(df)

# print("\n📊 Average Marks per Subject:")
# print(subject_mean)

# print("\n📊 Pivot Table (Marks by Grade & Subject):")
# print(pivot)


# import matplotlib.pyplot as plt

# x = [1,2,3,4,5]
# y1 = [2,4,6,8,10]
# y2 = [1,3,5,7,9]

# plt.plot(x, y1, label="Line 1")
# plt.plot(x, y2, label="Line 2")

# plt.xlabel("X-axis")
# plt.ylabel("Y-axis")

# plt.annotate("Peak", xy=(5,10), xytext=(3,9),
#              arrowprops=dict(facecolor='black', arrowstyle="->"))

# plt.legend()
# plt.show()


import pandas as pd

df = pd.read_json("sample_Data.json")

print("Displaying the info of data set")
print(df.info())