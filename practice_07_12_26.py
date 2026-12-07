"""Create a new list containing only numbers divisible by 10, using a single list comprehension.
numbers = [10, 15, 20, 25, 30, 35, 40]"""

def list_modifier_10(user_input):
    new_list = []
    for number in user_input:
        if number % 10 == 0:
            new_list.append(number)
    return new_list

numbers = [10, 15, 20, 25, 30, 35, 40]

result = list_modifier_10(user_input = numbers)

print(result)


"""Using a single list comprehension, create a new list that:
1. Includes only even numbers.
2. Squares each selected number.
numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]

new_list = [number for number in numbers if number % 2 == 0]

result = [number ** 2 for number in new_list]

print (result)


"""Create a list comprehension that:
- Doubles numbers greater than 4.
- Ignores numbers less than or equal to 4.
numbers = [1, 2, 3, 4, 5, 6, 7, 8]"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

list_above_4 = [number * 2 for number in numbers if number > 4]

print(list_above_4)



"""Create a list comprehension that:
- Doubles numbers greater than 4.
- Replaces all other numbers with 0.
- Keeps the original list length unchanged.
numbers = [1, 2, 3, 4, 5, 6, 7, 8]"""

numbers = [1, 2, 3, 4, 5, 6, 7, 8]

result = [number * 2 if number > 4 else 0 for number in numbers]

print(result)


"""Create a new flattened list containing all the elements in row order.
matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]"""

matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

result = [element for row in matrix for element in row]

print(result)


"""Write a function filter_products(products) that:
1. Creates an empty list.
2. Traverses the nested list.
3. Selects products whose price is greater than ₹2,000.
4. Creates a new list containing only their names.
5. Returns that list.
products = [
    ["Laptop", 55000, 5],
    ["Mouse", 800, 12],
    ["Keyboard", 1500, 8],
    ["Monitor", 12000, 3],
    ["Headphones", 2500, 10]
]"""

def filter_products(user_input):
    empty_list = []
    for product in user_input:
        if product[1] > 2000:
            empty_list.append(product[0])
    return empty_list

products = [
    ["Laptop", 55000, 5],
    ["Mouse", 800, 12],
    ["Keyboard", 1500, 8],
    ["Monitor", 12000, 3],
    ["Headphones", 2500, 10]
]

products_above_2k = filter_products(user_input = products)

print(f"The list of products above 2000 is {products_above_2k}")


"""Write code to:
1. Print the student's name.
2. Print their course.
3. Print their marks.
4. Print their age using .get().
student = {
    "name": "Alex",
    "age": 19,
    "course": "AI & DS",
    "marks": 87,
    "city": "Kolkata"
}"""

student = {
    "name": "Alex",
    "age": 19,
    "course": "AI & DS",
    "marks": 87,
    "city": "Kolkata"
}
print(student.get("name"))
print(student.get("age"))
print(student.get("course"))
print(student.get("marks"))
print(student.get("city"))

"""Write code to:
1. Add a new key "city" with value "Kolkata".
2. Update "marks" from 87 to 92.
3. Add a new key "grade" with value "A+".
4. Print the updated dictionary."""

student["city"] = "Kolkata"
student["marks"] = 92
student["grade"] = "A+"

print(student.get("name"))
print(student.get("age"))
print(student.get("course"))
print(student.get("marks"))
print(student.get("city"))
print(student.get("grade"))


"""Write code to:
1. Remove "age" using pop().
2. Remove "city" using del.
3. Store the value returned by pop() in a variable called removed_age.
4. Print removed_age and the updated dictionary."""

removed_age = student.pop("age")
del student ["city"]

print(removed_age)
print(student)

"""Check whether "marks" exists in the dictionary.
Check whether "grade" exists.
Print "Marks found" if marks exists.
Print "Grade not found" if grade doesn't exist.
student = {
    "name": "Alex",
    "age": 19,
    "course": "AI & DS",
    "marks": 87
}"""

student = {
    "name": "Alex",
    "age": 19,
    "course": "AI & DS",
    "marks": 87
}

if "marks" in student:
    print("Marks Found")

else:
    print("Marks not found")

if "grade" in student:
    print("Grade Found")

else:
    print("Grade not found")



"""Write code to:
1. Loop through the dictionary and print all its keys.
2. Loop through the dictionary and print all its values.
3. Loop through the dictionary and print both keys and values.
student = {
    "name": "Alex",
    "age": 19,
    "course": "AI & DS",
    "marks": 87,
    "city": "Kolkata"
}"""
student = {
    "name": "Alex",
    "age": 19,
    "course": "AI & DS",
    "marks": 87,
    "city": "Kolkata"
}

#Printing all keys
print(student.keys())

#Printing all Values
print(student.values())

#Printing all Items
print(student.items())



"""Write a function expensive_products(products) that:
1. Creates an empty list.
2. Traverses the dictionary.
3. Finds products whose price is greater than ₹2,000.
4. Adds only their names to the list.
5. Returns the list.
products = {
    "Laptop": 55000,
    "Mouse": 800,
    "Keyboard": 1500,
    "Monitor": 12000,
    "Headphones": 2500
}"""


def product_finder(user_input):
    above_2k = []
    for key, value in user_input():
        if value > 2000:
            above_2k.append(key)
    return above_2k

products = {
    "Laptop": 55000,
    "Mouse": 800,
    "Keyboard": 1500,
    "Monitor": 12000,
    "Headphones": 2500
}

above_2k = product_finder(user_input = products)

print(above_2k)



"""Write a function apply_discount(prices) that:
1. Traverses the dictionary.
2. Applies a 10% discount to every product.
3. Updates the original dictionary.
4. Returns the updated dictionary.
prices = {
    "Laptop": 55000,
    "Mouse": 800,
    "Keyboard": 1500,
    "Monitor": 12000
}"""



def discount_prices(user_input):
    for product, price in user_input.items():
        discount = price * 0.1
        user_input[product] = price - discount
    return user_input

prices = {
    "Laptop": 55000,
    "Mouse": 800,
    "Keyboard": 1500,
    "Monitor": 12000
}

result = discount_prices(user_input = prices)

print(result)



"""Write a function called check_key(user_input, key) that:
- Checks whether key exists in the dictionary.
- Returns True if it exists.
- Returns False otherwise.
student = {
    "name": "Alex",
    "age": 20,
    "marks": 85,
    "city": "Kolkata"
}"""

def check_key(user_input, key):
    for index in user_input.keys():
        if index == key:
            return True
    else:
        return False
    
student = {
    "name": "Alex",
    "age": 20,
    "marks": 85,
    "city": "Kolkata"
}

result = check_key(user_input = student, key = "marks")
print(result)

"""Write a function get_value(user_input, key) that:
1. Checks whether the key exists in the dictionary.
2. If it exists, returns its corresponding value.
3. If it doesn't exist, returns "Key not found".
student = {
    "name": "Alex",
    "age": 20,
    "marks": 85,
    "city": "Kolkata"
}"""

def get_value(user_input, key):
    if key in user_input:
            return user_input[key]
    else:
        return "key not found"

student = {
    "name": "Alex",
    "age": 20,
    "marks": 85,
    "city": "Kolkata"
}

result = get_value(user_input = student, key = "grade")
print (result)
