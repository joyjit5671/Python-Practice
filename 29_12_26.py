import pandas as pd
import numpy as np

data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan"],
    "Python": [85, 92, 78, 96, 88],
    "Math": [90, 81, 72, 95, 84],
    "Physics": [78, 88, 65, 91, 79]
}
df = pd.DataFrame(data)
df

#Selecting a column
column_1 = df["Physics"]
column_1

#Selecting multiple columns
mixed = df[["Name","Physics"]]
mixed

#New Column
df["Averages"] = (df["Python"] + df["Math"] + df["Physics"])/3
df[["Name", "Averages"]]

#Selecting Rows and columns
df.loc[4, "Math"]
df.iloc[4, 2]

#Selecting a subset
subset = df.loc[[0, 4], ["Name", "Physics", "Totals"]]
subset

#Rows and columns filtering
row_filtered = df.loc[df["Python"] > 0, ["Physics", "Totals"]]
row_filtered

"""MultiIndexing"""

outside = ["G1", "G2", "G1", "G2", "G1", "G2"]
inside = [1, 2, 3, 1, 2, 3]

pairs = list(zip(outside, inside))

hier_index = pd.MultiIndex.from_tuples(pairs)

df = pd.DataFrame(
    data,
    index=hier_index,
    columns=["A", "B"]
)
df


"""Use the following dataset:
import pandas as pd
data = {    "Name": ["Alex", "Sam", "John", "Emma", "Ryan"],    
            "Python": [85, 92, 78, 96, 88],    
            "Math": [90, 81, 72, 95, 84],    
            "Physics": [78, 88, 65, 91, 79]}


Tasks
1. Display all students who scored above 85 in Python.
2. Display all students who scored below 80 in Physics.
3. Display only the names of students who scored above 85 in Math.
4. Display students who scored above 80 in both Python AND Physics.
5. Display students who scored above 90 in either Python OR Math."""

data = {    "Name": ["Alex", "Sam", "John", "Emma", "Ryan"],    
            "Python": [85, 92, 78, 96, 88],    
            "Math": [90, 81, 72, 95, 84],    
            "Physics": [78, 88, 65, 91, 79]
}

df = pd.DataFrame(data)
above_85_Python = df.loc[df["Python"] > 85, "Name"]
above_85_Python

below_80_Physics = df.loc[df["Physics"] < 80, "Name"]
below_80_Physics

above_85_maths = df.loc[df["Math"] > 85, "Name"]
above_85_maths

above_80_Python_Physics = df.loc[(df["Python"] > 80) & (df["Physics"] > 80), "Name"]
above_80_Python_Physics

above_90_Python_OR_Math = df.loc[(df["Python"] > 90) | (df["Math"] > 90), "Name"]
above_90_Python_OR_Math


"""data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia"],
    "Department": ["AI", "CSE", "AI", "CSE", "AI", "ECE"],
    "Python": [85, 92, 78, 96, 88, 65],
    "Math": [90, 81, 72, 95, 84, 89],
    "Attendance": [92, 76, 85, 98, 68, 88]
}

df = pd.DataFrame(data)
Tasks
1. Display all rows belonging to the AI department.
2. Display students whose Python marks are between 80 and 90 (inclusive).
3. Display only the Name and Python columns of AI students scoring above 80 in Python.
4. Display students who scored above 85 in either Python or Math and have attendance above 80.
5. Display students who do not belong to the CSE department.
6. Display only the Name, Department and Attendance columns of students belonging to either AI or CSE with attendance below 80.
"""
data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia"],
    "Department": ["AI", "CSE", "AI", "CSE", "AI", "ECE"],
    "Python": [85, 92, 78, 96, 88, 65],
    "Math": [90, 81, 72, 95, 84, 89],
    "Attendance": [92, 76, 85, 98, 68, 88]
}
df = pd.DataFrame(data)
df.sort_values(by="Department", inplace=True)
AI_Dept_Details = df.loc[[0,2,4], ["Name"]]

Python_80_90 = df.loc[(df["Python"] >= 80) & (df["Python"] <= 90), "Name"]

AI_Dept = df.loc[[0,2,4], ["Name", "Python"]]

above_85_python_math = df[((df["Python"] > 85) | (df["Math"] > 85)) & (df["Attendance"] > 80)]

filtered_cse = df.loc[["Department" == "AI"]]

filtered_AI_CSE = df.loc[[0,2,4,1,3], ["Name", "Department", "Attendance"]]

"""data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan",
             "Olivia", "James", "Sophia"],
    "Department": ["AI", "CSE", "AI", "CSE", "ECE",
                   "AI", "ECE", "CSE"],
    "Python": [85, 92, 78, 96, 88, 65, 91, 74],
    "Math": [90, 81, 72, 95, 84, 89, 67, 92],
    "Attendance": [92, 76, 85, 98, 68, 88, 82, 95],
    "Fees_Paid": [True, False, True, True, False,
                  True, True, False]
}

Tasks
1. Display students who belong to AI or CSE and have attendance of at least 85.
2. Display students who do not belong to ECE and have not paid their fees.
3. Display only the Name, Python and Math columns of students who scored 
between 75 and 90 (inclusive) in both subjects.
4. Display students who scored above 90 in either subject, have attendance 
above 80, and have paid their fees.
5. Display only the Name, Department and Python columns of students who belong 
to AI or ECE and scored above 80 in Python. 
Sort the result by Python marks in descending order."""

data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan",
             "Olivia", "James", "Sophia"],
    "Department": ["AI", "CSE", "AI", "CSE", "ECE",
                   "AI", "ECE", "CSE"],
    "Python": [85, 92, 78, 96, 88, 65, 91, 74],
    "Math": [90, 81, 72, 95, 84, 89, 67, 92],
    "Attendance": [92, 76, 85, 98, 68, 88, 82, 95],
    "Fees_Paid": [True, False, True, True, False,
                  True, True, False]
}
df = pd.DataFrame(data = data)
df.sort_values(by="Department", inplace=True)

AI_CSE_Filtered_85 = df.loc[
    ((df["Department"] == "AI") |
     (df["Department"] == "CSE"))
    & (df["Attendance"] >= 85)
]

not_ece_fees_unpaid = df.loc[
    (df["Department"] != "ECE") &
    (df["Fees_Paid"] == False) 
]

python_math_above_average = df.loc[
    ((df["Python"] >= 75) & (df["Python"] <= 90)) &
    ((df["Math"] >= 75) & (df["Math"] <= 90)),
    ["Name", "Python", "Math"]
]

perfect_students = df.loc[
    (((df["Python"] > 90) | (df["Math"] > 90)) &
     ((df["Attendance"] > 80) & (df["Fees_Paid"] == True)))
]

AI_ECE_above80 = df.loc[
    (((df["Department"] == "AI") |
     (df["Department"] == "ECE")) &
     (df["Python"] > 80)), 
     ["Name", "Department", "Python"]
]
AI_ECE_above80.sort_values(by="Python", ascending=False, inplace = True)


"""data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan"],
    "Python": [85, 92, 78, 96, 88],
    "Math": [90, 81, 72, 95, 84],
    "Physics": [78, 88, 65, 91, 79],
    "Attendance": [92, 76, 85, 98, 68]
}
"""

data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan"],
    "Python": [85, 92, 78, 96, 88],
    "Math": [90, 81, 72, 95, 84],
    "Physics": [78, 88, 65, 91, 79],
    "Attendance": [92, 76, 85, 98, 68]
}

df = pd.DataFrame(data=data)

"""Create a new column Total containing the sum of all three subject marks."""
df["Total"] = df["Python"] + df["Math"] + df["Physics"]

"""Create a column Average containing the average marks of each student."""
df["Average"] = df["Total"]/3

"""Increase every student's Physics marks by 5."""
df["Physics"] = df["Physics"] + 5

"""Create a Boolean column Eligible indicating whether attendance 
is at least 75.
"""
df["Eligible"] = (df["Attendance"] > 75)

"""Drop the Total column permanently."""
df.drop("Total", axis = 1, inplace = True)

"""Rename the Average column to Average_Marks."""
df.rename(columns = {"Average" : "Average Marks"}, inplace =True)



"""data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia"],
    "Department": ["AI", "CSE", "AI", "CSE", "ECE", "AI"],
    "Python": [85, 92, 78, 96, 88, 65],
    "Math": [90, 81, 72, 95, 84, 89],
    "Attendance": [92, 76, 85, 98, 68, 88]
}

data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia"],
    "Department": ["AI", "CSE", "AI", "CSE", "ECE", "AI"],
    "Python": [85, 92, 78, 96, 88, 65],
    "Math": [90, 81, 72, 95, 84, 89],
    "Attendance": [92, 76, 85, 98, 68, 88]
}"""

df = pd.DataFrame(data)
df.sort_values(by="Department", inplace = True)
"""Set Name as the DataFrame index permanently."""
df.set_index("Name", inplace = True)


"""Change John's Python marks to 83 using .loc."""
df.loc["John", "Python"] = 83

"""Increase the attendance of all AI students by 5."""
df.loc[df["Department"] == "AI", "Attendance"] += 5

"""Permanently remove Ryan's row."""
df.drop("Ryan", axis = 0, inplace = True)

df.sort_values(by = "Python", ascending = False, inplace = True)

"""Reset the index permanently, retaining Name as a regular column."""
df.reset_index(inplace = True)

"""data = {
    "Department": ["AI", "AI", "AI", "CSE", "CSE", "ECE", "ECE"],
    "Name": ["Alex", "John", "Olivia", "Sam", "Emma", "Ryan", "James"],
    "Python": [85, 78, 65, 92, 96, 88, 91],
    "Math": [90, 72, 89, 81, 95, 84, 67],
    "Attendance": [92, 85, 88, 76, 98, 68, 82]
}
1. 2. 
3. 
4. 
5. 
6. 
7. 
"""
data = {
    "Department": ["AI", "AI", "AI", "CSE", "CSE", "ECE", "ECE"],
    "Name": ["Alex", "John", "Olivia", "Sam", "Emma", "Ryan", "James"],
    "Python": [85, 78, 65, 92, 96, 88, 91],
    "Math": [90, 72, 89, 81, 95, 84, 67],
    "Attendance": [92, 85, 88, 76, 98, 68, 82]
}

"""Create a MultiIndex with Department as the outer index and Name as the inner index.
"""
outside = data["Department"]
inside = data["Name"]

pairs = list(zip(outside, inside))

hier_index = pd.MultiIndex.from_tuples(
    pairs, names=["Department", "Name"]
)

df = pd.DataFrame(
    data={
        "Python": data["Python"],
        "Math": data["Math"],
        "Attendance": data["Attendance"]
    },
    index=hier_index
)

"""Display all students belonging to AI."""
df.loc["AI"]

"""Display Emma's complete details using both index levels."""
df.loc["CSE"].loc["Emma"]

"""Extract Ryan's Python marks as a single value."""
df.loc["ECE"].loc["Ryan"]["Python"]

"""Change John's Math marks to 80."""
df.loc["AI"].loc["John"]["Math"] = 80

"""Display only the Python and Math columns of all CSE students."""
df.loc["CSE"][["Python", "Math"]]

"""Reset both index levels, restoring the original column structure."""
df.reset_index(inplace = True)

"""import pandas as pd
import numpy as np

data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia"],
    "Python": [85, np.nan, 78, 96, np.nan, 82],
    "Math": [90, 81, np.nan, 95, 84, 89],
    "Attendance": [92, 76, 85, np.nan, 68, 88]
}

1. 
2. 
3. Calculate the total number of missing values in the entire DataFrame.
4. Create a separate DataFrame by dropping all rows containing missing values, without modifying the original.
5. Replace missing Python marks with the mean of the Python column.
6. Replace missing Math marks with the median of the Math column.
7. Replace missing Attendance values with 75.
8. Verify that no missing values remain"""

data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan", "Olivia"],
    "Python": [85, np.nan, 78, 96, np.nan, 82],
    "Math": [90, 81, np.nan, 95, 84, 89],
    "Attendance": [92, 76, 85, np.nan, 68, 88]
}
df_new = pd.DataFrame(data=data)

#Display a Boolean DataFrame indicating where missing values exist.
[df_new = None]

#Count the missing values in each column.
