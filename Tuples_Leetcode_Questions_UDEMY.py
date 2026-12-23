"""Sum and Product
Write a function that calculates the sum and product
 of all elements in a tuple of numbers.

Example

input_tuple = (1, 2, 3, 4)
sum_result, product_result = sum_product(input_tuple)
print(sum_result, product_result)  # Expected output: 10, 24
"""
def sum_product(input_tuple):
    sum_tuple = 0
    product_tuple = 1
    for number in input_tuple:
        sum_tuple += number
        product_tuple = product_tuple*number
    result = (sum_tuple, product_tuple)
    return result
    
input_tuple = (1, 2, 3, 4)
answer = sum_product(input_tuple = input_tuple)
print (answer)

"""Create a function that takes two tuples and returns 
a tuple containing the element-wise sum of the input tuples.

Example

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
output_tuple = tuple_elementwise_sum(tuple1, tuple2)
print(output_tuple)  # Expected output: (5, 7, 9)"""

def tuple_elementwise_sum(tuple1, tuple2):
    sum_tuple = ()
    sum_list = []
    for i in range (0, len(tuple1)):
        sum_element = tuple1[i] + tuple2[i]
        sum_list.append(sum_element)
        sum_element = 0
    sum_tuple = tuple(sum_list)
    return sum_tuple
    

tuple1 = (1, 2, 3)
tuple2 = (4, 5, 6)
tuple_elementwise_sum(tuple1 = tuple1, tuple2 = tuple2)


"""Write a function that takes a tuple and a value,
 and returns a new tuple with the value inserted at the
beginning of the original tuple.

Example

input_tuple = (2, 3, 4)
value_to_insert = 1
output_tuple = insert_value_front(input_tuple, value_to_insert)
print(output_tuple)  # Expected output: (1, 2, 3, 4)"""

def insert_value_front(input_tuple, value_to_insert):
    input_list = list(input_tuple)
    input_list.insert(0, value_to_insert)
    resulting_tuple = tuple(input_list)
    return resulting_tuple

input_tuple = (2, 3, 4)
output_tuple = insert_value_front(input_tuple= input_tuple, value_to_insert = 1)
print (output_tuple)

"""Write a function that takes a tuple of strings and 
concatenates them, separating each string with a space.

Example

input_tuple = ('Hello', 'World', 'from', 'Python')
output_string = concatenate_strings(input_tuple)
print(output_string)  # Expected output: 'Hello World from Python'
"""

def concatenate_strings(words):
  return " ".join(words)

input_tuple = ('Hello', 'World', 'from', 'Python')
concatenate_strings(input_tuple=input_tuple)


"""Diagonal
Create a function that takes a tuple of tuples and returns
 a tuple containing the diagonal elements of the input.

Example

input_tuple = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)
output_tuple = get_diagonal(input_tuple)
print(output_tuple)  # Expected output: (1, 5, 9)"""

def get_diagonal(tup):
    diagonal_list = []

    for i in range(len(tup)):
        diagonal_list.append(tup[i][i])

    out_tup = tuple(diagonal_list)
    return out_tup

input_tuple = (
    (1, 2, 3),
    (4, 5, 6),
    (7, 8, 9)
)
output_tuple = get_diagonal(tup = input_tuple)
print (output_tuple)

"""Write a function that takes two tuples and
 returns a tuple containing the common elements of the 
 input tuples.

Example

tuple1 = (1, 2, 3, 4, 5)
tuple2 = (4, 5, 6, 7, 8)
output_tuple = common_elements(tuple1, tuple2)
print(output_tuple)  # Expected output: (4, 5)"""

def common_elements(tuple1, tuple2):
    common_list = []
    for number in tuple1:
        for element in tuple2:
            if number == element:
                common_list.append(number)
    output_tuple = tuple(common_list)
    return output_tuple

tuple1 = (1, 2, 3, 4, 5)
tuple2 = (4, 5, 6, 7, 8)
output_tuple = common_elements(tuple1, tuple2)
print(output_tuple)  

#Better Solution -->
def common_elements(tuple1, tuple2):
    return tuple(set(tuple1) & set(tuple2))

