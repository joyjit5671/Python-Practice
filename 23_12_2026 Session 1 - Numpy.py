import numpy as np
import pandas as pd
"""Q1 — Array creation + reshaping
Using NumPy, create a 1D array containing the integers
 from 1 to 24.

Then:
1. Reshape it into a 4 × 6 2D array.
2. Print the resulting array.
3. Print its shape.
4. Print its number of dimensions.
Expected shape: (4, 6)"""


array = np.arange(1, 25, 1)
array = array.reshape(4, 6)
print (array)

shape = array.shape
print (shape)

print (array.ndim)

"""Q2 — Indexing & slicing
Using this array:
array = np.arange(1, 26).reshape(5, 5)

Without manually typing the values, extract:
1. The third row.
2. The second column.
3. The bottom-right 2 × 2 block.
Print all three results."""

array = np.arange(1, 26).reshape(5, 5)
array
#Sliced the 3rd Row
slice_1 = array[2]
print (slice_1)
#Slicing the second column
slice2 = array[:, 1]
print (slice2)
#Slicing the bottom right 2x2 Block

slice3 = array[3:, 3:] 
print (slice3)

"""Create:
array = np.arange(10, 51, 2)

Then, using NumPy filtering rather than a Python loop:
1. Extract all numbers greater than 30.
2. From the original array, extract all numbers that are 
divisible by 4.
3. From the original array, extract numbers that are 
both greater than 20 AND less than 40.
Print all three resulting arrays."""

array = np.arange(10, 51, 2)
#Extracting all numbers greater than 30
greater_30 = array[array>30]
print (greater_30)

#Extracting all numbers divisible by 4
div_by_4 = array[array % 4 == 0]
print (div_by_4)

#Extracting numbers greater than 20 but less than 40
greater_than_20 = array[array > 20]
greater_than_20
greater_than_40 = greater_than_20[greater_than_20 < 40]
print (greater_than_40)

"""Create:
array = np.arange(1, 13).reshape(3, 4)

Then:
1. Multiply every element by 5.
2. Add 10 to every element.
3. Square every element.
4. Find the sum of all elements in the original array.
Store each result separately and print them.

No loops. 👀"""

array = np.arange(1, 13).reshape(3,4)
#every element by 5 multiplied

multiplied_by_5 = array*5
print (multiplied_by_5)

#adding 10 to each element

plus_10 = multiplied_by_5 + 10
print (plus_10)

#Squarring each Element

squarred = plus_10 ** 2
print (squarred)

#sum of all elements in the og array
sum_array = np.sum(array)
print (sum_array)

"""Q5 — Aggregations
Using:
array = np.array([    [12, 7, 19, 4],    [8, 25, 3, 16],    [14, 6, 21, 10]])

Find and print:
1. Maximum value
2. Minimum value
3. Index of the maximum value
4. Index of the minimum value
5. Mean of all values
Use NumPy functions/methods."""


array = np.array([
        [12, 7, 19, 4],    
        [8, 25, 3, 16],    
        [14, 6, 21, 10]])
#Max Value
max_value = array.max()

#Min Value
min_value = array.min()

#Index of Max Value
index_max = array.argmax()

#Index of Min Value
index_min = array.argmin()

#Mean of all Values
mean = array.mean()


"""Random Arrays
Using NumPy:
1. Create a 3 × 4 array of random integers from 1 to 50.
2. Print the array.
3. Find its maximum and minimum.
4. Find its mean.
5. Create a second array containing only the values greater than the mean of the original array.
Go for it"""

matrix = np.random.randint(1, 51, 12).reshape(3, 4)
print (matrix)

#Finding max and min and mean
max_element = matrix.max()
min_element = matrix.min()
mean_elements = matrix.mean()

#Second array of values greater than the mean of the OG array
Greater_mean = matrix[matrix>mean]
Greater_mean
print (Greater_mean)

"""Copy vs View
Create:
array = np.arange(1, 11)
Then:
1. Create slice1 containing the first 5 elements 
using slicing.
2. Change the first element of slice1 to 100.
3. Print both slice1 and the original array.
Before running it, predict what you think will happen 
to the original array. 👀"""

array = np.arange(1,11)
print (array)

#Creating Slice 1
slice_1 = array[0:5]
slice_1
#Changing first element to 100
slice_1[0] = 100
print (slice_1)
print (array)

"""
Q8 — Copy
Now do almost the same thing:
1. Create array = np.arange(1, 11).
2. Take the first 5 elements, 
but this time create an independent copy.
3. Change the first element of that copy to 100.
4. Print the copy and original array.
This time the original should remain unchanged. 👀"""

array = np.arange(1, 11)

duplicated_array = array.copy()
slice_1 = array[0:5]
slice_1[0] = 100
print (duplicated_array)
print (array)

"""Q9 — 2D Array + Filtering
Create:
array = np.arange(1, 21).reshape(4, 5)

Then:
1. Extract the middle 2 rows.
2. From those rows, extract only the last 3 columns.
3. From that resulting block, extract only values greater 
than 10.
4. Print all three results.
No loops. 👀"""

array = np.arange(1, 21).reshape(4,5)
#Extracting the 2 middle rows
extracted = array[1:3]
print (extracted)

greater_than_10 = extracted[extracted > 10]
greater_than_10

print (greater_than_10)
print (array)

"""Q10 — linspace + operations
Using NumPy:
1. Create an array of 11 evenly spaced numbers from 0 to 100, including both endpoints.
2. Print it.
3. Divide every value by 10.
4. Find the mean of the original array.
5. Extract all original values that are greater than the mean.
"""

array = np.linspace(0, 100, 11)
print (array)

array_by_10 = array / 10
print (array_by_10)

mean = array.mean()
print (mean)

above_avg = array[array > mean]
above_avg

"""11 — zeros, ones, and modification
Using NumPy:
1. Create a 4 × 4 array of zeros.
2. Change the entire second row to 5.
3. Change the entire last column to 10.
4. Print the final array.
5. Create a separate 2 × 3 array of ones, then multiply every element by 7.
No loops."""
zero_matrix = np.zeros((4, 4))
zero_matrix

zero_matrix[2] = zero_matrix[2] + 5
zero_matrix[:, 3] = (zero_matrix[:, 3]*0) + 10
print (zero_matrix)

matrix_ones = np.ones((2, 3))
updated_matrix_ones = matrix_ones*7


"""Q12 — eye() + diagonal operations
1. Create a 5 × 5 identity matrix using NumPy.
2. Multiply the entire matrix by 8.
3. Change the middle element of the matrix to 20.
4. Print the final matrix.
5. Find its sum."""


identity_matrix = np.eye(5)
updated_identity_matrix = identity_matrix * 8
updated_identity_matrix[2, 2] = 20
print (updated_identity_matrix)
sum_matrix = updated_identity_matrix.sum()

"""Q13 — Mixed challenge
Create:
array = np.arange(1, 31).reshape(5, 6)

Then:
1. Extract the last 3 rows.
2. From those rows, extract the first 4 columns.
3. Multiply that resulting block by 3.
4. From the multiplied block, extract only values divisible by 6.
5. Find the mean of those filtered values."""

array = np.arange(1, 31).reshape(5, 6)
array
slice_last_3 = array[2:]
updated_slice_last_3 = slice_last_3*3
div_by_6 = updated_slice_last_3[updated_slice_last_3 % 6 == 0]
div_by_6
mean_matrix = div_by_6.mean()

"""Q14 — Random + Mixed Operations
Create a 4 × 5 matrix containing random integers from 10 to 99.

Then:
1. Print the matrix.
2. Find its mean.
3. Extract all values below the mean.
4. From those extracted values, keep only the ones that are even.
5. Find the maximum value among those final values."""

matrix = np.random.randint(10, 99, 20).reshape(4, 5)
mean = matrix.mean()
below_mean = matrix[matrix < mean]
below_mean
even_matrix = below_mean[below_mean % 2 == 0]
even_matrix
max_value = even_matrix.max()
max_value

"""Q15 — Reshape + targeted modification
Create:
array = np.arange(1, 25).reshape(4, 6)
Then:
1. Extract the first and third rows into a new array.
2. From that result, extract the middle 4 columns.
3. Multiply those values by 2.
4. Find all values in the resulting array that are greater than 20.
5. Find their sum.
This one has a small indexing twist in step 1."""

array = np.arange(1, 25).reshape(4, 6)
array_1 = array[0]
array_2 = array[2]

new_array = np.array([array_1, array_2])
sliced_new_array = new_array[:, 1:5]
by_2_sliced_new_array = sliced_new_array*2
greater_20 = by_2_sliced_new_array[by_2_sliced_new_array > 20]
greater_20
sum_greater_20 = greater_20.sum()
sum_greater_20

"""Q16 — Broadcasting
Create:
matrix = np.arange(1, 13).reshape(3, 4)

And:
values = np.array([10, 20, 30, 40])

Then:
1. Add values to matrix directly.
2. Print the result.
3. Look at the output and tell me what NumPy appears to have 
done with values when adding the two arrays."""


matrix = np.arange(1, 13).reshape(3, 4)
values = np.array([10, 20, 30, 40])

new_matrix = matrix + values
print (new_matrix)

"""Q17 — Final NumPy Challenge 🫡
Create:
matrix = np.arange(1, 25).reshape(4, 6)
Then:
1. Extract the middle 2 rows.
2. From those rows, take the last 4 columns.
3. Multiply the resulting block by 3.
4. Keep only values that are greater than the mean of that multiplied block.
5. Find the minimum and maximum of those filtered values.
6. Create an independent copy of the multiplied block.
7. Change the first element of the copy to 999.
8. Verify that the original multiplied block didn't change.
No loops.

Finish this and we're officially moving to Pandas practice. 🐼"""


matrix = np.arange(1, 25).reshape(4, 6)
matrix
extracted = matrix[1:3]
extracted
by_3 = extracted * 3
mean = by_3.mean()

filtered = by_3[by_3 > mean]
filtered
min_value = filtered.min()
max_value = filtered.max()
multiplied_copy = by_3.copy()
multiplied_copy[0, 0] = 999

