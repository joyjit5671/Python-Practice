"""
Tuple Quiz Practice
===================
Practice/revision file based on completed tuple quiz questions.

Topics:
- Empty tuples and length
- Tuple equality
- Tuple concatenation
- sum() with tuples
- Tuple unpacking in generator expressions
"""

# Question 1: Empty Tuple Length
init_tuple = ()
print("Question 1:", init_tuple.__len__())  # 0


# Question 2: Tuple Equality
init_tuple_a = "a", "b"
init_tuple_b = ("a", "b")
print("Question 2:", init_tuple_a == init_tuple_b)  # True


# Question 3: Tuple Concatenation
init_tuple_a = "1", "2"
init_tuple_b = ("3", "4")
print("Question 3:", init_tuple_a + init_tuple_b)
# ('1', '2', '3', '4')


# Question 4: Concatenation + sum()
init_tuple_a = 1, 2
init_tuple_b = (3, 4)

# Concatenation gives (1, 2, 3, 4).
# The list comprehension iterates over a list containing that tuple.
[print(sum(x)) for x in [init_tuple_a + init_tuple_b]]  # 10


# Question 5: Tuple Unpacking in a Generator Expression
init_tuple = [(0, 1), (1, 2), (2, 3)]

# Each pair is unpacked into (_, n).
# _ receives the first value; n receives the second.
result = sum(n for _, n in init_tuple)
print("Question 5:", result)  #6
