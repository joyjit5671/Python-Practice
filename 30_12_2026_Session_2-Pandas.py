import pandas as pd
import openpyxl as op
"""data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia"],
    "Department": ["AI", "CSE", "AI", "CSE", "AI", "ECE"],
    "Marks": [85, 92, 78, 96, 88, 65]
}
Write code to:
1. Show the distinct department names.
2. Count how many distinct departments there are.
3. Show how many students are in each department."""

data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia"],
    "Department": ["AI", "CSE", "AI", "CSE", "AI", "ECE"],
    "Marks": [85, 92, 78, 96, 88, 65]
}
df = pd.DataFrame(data=data)
df["Department"].unique()

df["Department"].nunique()

df["Department"].value_counts()

"""GroupBy
Continue using the same DataFrame.
1. Calculate the average marks of each department.
2. Calculate the total marks of each department.
3. Find the highest marks in each department.
4. Find the lowest marks in each department.
5. Extract the average marks of the AI department alone.
Try using groupby() for all five operations."""

df.groupby("Department")["Marks"].mean()

df.groupby("Department")["Marks"].sum()

df.groupby("Department")["Marks"].max()

df.groupby("Department")["Marks"].min()


df.groupby("Department")["Marks"].mean().loc["AI"]

"""Using the same DataFrame:
1. Calculate the mean, sum, maximum and minimum marks of each department in a single line of code.
2. Display the descriptive statistics of each department.
3. Transpose the descriptive statistics so that the departments become columns."""

df.groupby("Department")["Marks"].agg(['mean', 'sum', 'max', 'min'])

df.groupby("Department").describe()

df.groupby("Department").describe().transpose()

"""1. Create a column called Bonus_Marks by adding 5 to every 
student's marks using apply() and a lambda function.
2. Create a column called Result containing:
   - "Pass" if marks are at least 75.
   - "Fail" otherwise.
3. Create a column called Grade using a regular function and
 apply():
   - 90 and above → A
   - 80 – 89 → B
   - 70 – 79 → C
   - Below 70 → D
4. Display the updated DataFrame."""

def bonus(value):
    return value + 5

df["Bonus Marks"] = df["Marks"].apply(bonus)

df["Result"] = df["Marks"].apply(
    lambda x: "Pass" if x>=75 else "Fail"
)

def grading(marks):
    if marks >= 90:
        return "A"
    elif marks >= 80 and marks < 90:
        return "B"
    elif marks >= 70 and marks < 80:
        return "C"
    else:
        return "D"

df["Grade"] = df["Marks"].apply(grading) 

"""df1 = pd.DataFrame({
    "Name": ["Alex", "Sam", "John"],
    "Python": [85, 92, 78]
})

df2 = pd.DataFrame({
    "Name": ["Emma", "Ryan", "Olivia"],
    "Python": [96, 88, 65]
})

df3 = pd.DataFrame({
    "Math": [90, 81, 72],
    "Attendance": [92, 76, 85]
})
1. Concatenate df1 and df2 vertically.
2. Repeat the operation but generate a fresh numerical index from 0 to 5.
3. Concatenate df1 and df3 horizontally.
4. Examine the shape of both the vertically and horizontally concatenated DataFrames."""

df1 = pd.DataFrame({
    "Name": ["Alex", "Sam", "John"],
    "Python": [85, 92, 78]
})

df2 = pd.DataFrame({
    "Name": ["Emma", "Ryan", "Olivia"],
    "Python": [96, 88, 65]
})

df3 = pd.DataFrame({
    "Math": [90, 81, 72],
    "Attendance": [92, 76, 85]
})

df = pd.concat([df1, df2], axis = 0)
df["Index"] = [0,1,2,3,4,5]
df.set_index("Index", inplace = True)
alternate_df = pd.concat([df1, df3], axis = 1)
df.shape()
alternate_df.shape()


"""students = pd.DataFrame({
    "ID": [101, 102, 103, 104, 105],
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan"],
    "Department": ["AI", "CSE", "AI", "CSE", "ECE"]
})

marks = pd.DataFrame({
    "ID": [103, 101, 105, 102, 106],
    "Python": [78, 85, 88, 92, 76],
    "Math": [72, 90, 84, 81, 89]
})
1. Merge both DataFrames using ID as the common column.
2. Perform a merge that retains all students, even if their marks are missing.
3. Perform a merge that retains all marks records, even if the corresponding student details are missing.
4. Perform a merge that retains every record from both DataFrames.
5. From the first merged DataFrame, calculate the average Python marks of each department."""


students = pd.DataFrame({
    "ID": [101, 102, 103, 104, 105],
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan"],
    "Department": ["AI", "CSE", "AI", "CSE", "ECE"]
})

marks = pd.DataFrame({
    "ID": [103, 101, 105, 102, 106],
    "Python": [78, 85, 88, 92, 76],
    "Math": [72, 90, 84, 81, 89]
})

pd_merged = pd.merge(students, marks, on = "ID")
pd.merge(students, marks, on = "ID", how="left")
pd.merge(students, marks, on = "ID", how ="right")
pd.merge(students, marks, on = "ID", how = "outer")
df.groupby(by = "Department")["Python"].mean()


"""data = {
    "Department": ["AI", "AI", "CSE", "CSE", "ECE", "ECE"],
    "Subject": ["Python", "Math", "Python", "Math", "Python", "Math"],
    "Marks": [85, 90, 92, 81, 88, 84]
}

Create a pivot table where:
- Rows: Departments
- Columns: Subjects
- Values: Marks"""

data = {
    "Department": ["AI", "AI", "CSE", "CSE", "ECE", "ECE"],
    "Subject": ["Python", "Math", "Python", "Math", "Python", "Math"],
    "Marks": [85, 90, 92, 81, 88, 84]
}
df = pd.DataFrame(data=data)
df.pivot_table(values = "Marks", index = "Department", columns = "Subject")

"""Using the same DataFrame:
1. Export it to students.csv without the index.
2. Read that CSV file into a new DataFrame.
3. Export the DataFrame to students.xlsx without the index, naming the sheet "Marks".
4. Read the Excel file back into a DataFrame."""

df.to_csv("students.csv", index = False)
df_new = pd.read_csv("students.csv")

df.to_excel("students.xlsx", sheet_name="Marks", index = False)
pd.read_excel("students.xlsx", sheet_name="Marks")


"""data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia", "James", "Sophia"],
    "Department": ["AI", "CSE", "AI", "CSE", "ECE", "AI", "ECE", "CSE"],
    "Python": [85, 92, 78, 96, 88, 65, 76, 89],
    "Math": [90, 81, None, 95, 84, 89, 72, 91],
    "Attendance": [92, 76, 85, 98, 68, 88, 74, 95]
}

1. Replace missing Math marks with the mean of the Math column.
2. Create a Total column containing the combined marks.
3. Create an Average column containing average marks.
4. Create a Result column containing "Pass" if the average is at least 75 and "Fail" otherwise.
5. Extract students with an average above 80 and attendance of at least 85.
6. Calculate the average Python and Math marks of each department.
7. Find the highest average marks in each department.
8. Count the number of students in each department.
9. Sort the DataFrame by average marks in descending order.
10. Export the final DataFrame to student_analysis.csv without the index."""

data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia", "James", "Sophia"],
    "Department": ["AI", "CSE", "AI", "CSE", "ECE", "AI", "ECE", "CSE"],
    "Python": [85, 92, 78, 96, 88, 65, 76, 89],
    "Math": [90, 81, None, 95, 84, 89, 72, 91],
    "Attendance": [92, 76, 85, 98, 68, 88, 74, 95]
}
df = pd.DataFrame(data)
df.fillna(df["Math"].mean(), inplace = True)

df["Total"] = df["Python"] + df["Math"]

df["Average"] = df["Total"]/2

df["Result"] = df["Average"].apply(
    lambda x: "Pass" if x>= 75 else "Fail"
)

good_students = df.loc[
    (df["Average"]>80) &
    (df["Attendance"]>=85)
]

average_dept = df.groupby("Department")[["Python", "Math"]].mean()

highest_student_avg = df.groupby("Department")["Average"].max()

df["Department"].value_counts()

df.sort_values(by = "Average", ascending=False, inplace = True)

df.to_csv("student_analysis.csv", index = False)