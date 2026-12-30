import pandas as pd

"""Question 1 — Series creation and indexing
Student	Marks
Alex	85
Sam	    92
John	78
Emma	96
Ryan	88
Tasks:
1. Import Pandas.
2. Create a Series named student_marks using student names as custom index labels.
3. Print the entire Series.
4. Retrieve Sam's marks using label-based indexing.
5. Retrieve John's marks using positional indexing.
6. Print all the index labels."""
#2 & 3
series = pd.Series(data = [85, 92, 78, 96, 88], index = ["Alex", "Sam", "John", "Emma", "Ryan"])
print (series)

#4
series["Sam"]

#5
series.iloc[2]

#6
print (series.index)

"""Create a DataFrame named students using this data:
Name	Python	Math	Physics
Alex	 85	    90	       78
Sam	     92	    81	       88
John	 78	    72	       65
Emma	 96	    95	       91
Ryan	 88	    84	       79
Tasks:
1. Create the DataFrame using a dictionary.
2. Print the entire DataFrame.
3. Print its shape.
4. Print its column names.
5. Print its index labels.
6. Print the data type of each column.

Question 3 — Selecting rows and columns
Continue using the same DataFrame, df.

Tasks:
7. Retrieve the entire Python column.
8. Retrieve the Name and Physics columns together.
9. Retrieve John's entire row using .loc.
10. Retrieve Emma's entire row using .iloc.
11. Retrieve Sam's Math marks using .loc.
12. Retrieve Ryan's Physics marks using .iloc."""

data = {
    "Name": ["Alex", "Sam", "John", "Emma", "Ryan"],
    "Python": [85, 92, 78, 96, 88],
    "Math": [90, 81, 72, 95, 84],
    "Physics": [78, 88, 65, 91, 79]
}

#1
df = pd.DataFrame(data)
#2
print (df)
#3
print (df.shape)
#4
print (df.columns)
#5
print (df.index)
#6
print (df.dtypes)

#7
df["Python"]
#8
df[["Name", "Python"]]
#9
df.loc[2]
#10
df.iloc[3]
#11
df.loc[[1, "Math"]]
#12
df.iloc[[4], [3]]

"""Continue using the same df.

Tasks:
1. Retrieve all students who scored more than 85 in Python.
2. Retrieve all students who scored less than 80 in Physics.
3. Retrieve only the names of students who scored more than 85 in Math.
4. Retrieve students who scored more than 80 in both Python and Physics.
5. Retrieve students who scored more than 90 in either Python or Math."""

df_Python = df["Python"]