"""students = {
    "student1": {"name": "Alex", "marks": 85},
    "student2": {"name": "Sam", "marks": 92},
    "student3": {"name": "John", "marks": 65},
    "student4": {"name": "Emma", "marks": 78}
}
Write a loop that prints only the names of students who scored more than 80."""


students = {
    "student1": {"name": "Alex", "marks": 85},
    "student2": {"name": "Sam", "marks": 92},
    "student3": {"name": "John", "marks": 65},
    "student4": {"name": "Emma", "marks": 78}
}
for key, value in students.items():
    if value["marks"] > 80:
        print(value["name"])


"""students = {
    "student1": {"name": "Alex", "marks": 85},
    "student2": {"name": "Sam", "marks": 92},
    "student3": {"name": "John", "marks": 65},
    "student4": {"name": "Emma", "marks": 78}
}
Using the same students dictionary, create a function filter_students(user_input) that:
1. Creates an empty dictionary.
2. Traverses the students using .items().
3. Adds students who scored more than 80 to the new dictionary.
4. Uses their original student IDs as keys.
5. Returns the new dictionary."""

def filter_students(user_input):
    toppers = {}
    for key, value in user_input.items():
        if value["marks"] > 80:
            toppers[key] = user_input[key]
    return toppers

students = {
    "student1": {"name": "Alex", "marks": 85},
    "student2": {"name": "Sam", "marks": 92},
    "student3": {"name": "John", "marks": 65},
    "student4": {"name": "Emma", "marks": 78}
}
result = filter_students(user_input = students)
print(result)



"""students = {
    "student1": {"name": "Alex", "marks": 85},
    "student2": {"name": "Sam", "marks": 92},
    "student3": {"name": "John", "marks": 65},
    "student4": {"name": "Emma", "marks": 78}
}
Write a function average_marks(user_input) that:
1. Traverses the dictionary using .items().
2. Adds all students' marks together.
3. Counts the number of students.
4. Returns the average marks."""

def average_marks(user_input):
    for key, value in user_input.items():
        sum_marks = 0
        count = 0
        sum_marks = sum_marks + value["marks"]
        count = count + 1
    average = sum_marks / count
    return average

students = {
    "student1": {"name": "Alex", "marks": 85},
    "student2": {"name": "Sam", "marks": 92},
    "student3": {"name": "John", "marks": 65},
    "student4": {"name": "Emma", "marks": 78}
}

average_marks_students = average_marks(user_input = students)
print (average_marks_students)


"""students = {
    "student1": {"name": "Alex", "marks": 85},
    "student2": {"name": "Sam", "marks": 92},
    "student3": {"name": "John", "marks": 65},
    "student4": {"name": "Emma", "marks": 78}
}
Return the name of the student with the highest marks."""

def top_scorer(user_input):
    highest = 0
    for key, value in user_input.items():
        if value["marks"] > highest:
            highest = value["marks"]
            name = key
    return name

students = {
    "student1": {"name": "Alex", "marks": 85},
    "student2": {"name": "Sam", "marks": 92},
    "student3": {"name": "John", "marks": 65},
    "student4": {"name": "Emma", "marks": 78}
}

result = top_scorer(user_input = students)
print(result)

"""Using the same students dictionary, write a function above_average(user_input) that:
1. Calculates the average marks.
2. Finds students whose marks are strictly greater than that average.
3. Returns a list of their names."""

def above_average(user_input):
    sum_marks = 0
    count = 0
    for key, value in user_input.items():
        sum_marks = sum_marks + value["marks"]
        count += 1
    average = sum_marks / count
    candidates = []
    for key, value in user_input.items():
        if value["marks"] > average:
            candidates.append(value["name"])

    return candidates


students = {
    "student1": {"name": "Alex", "marks": 85},
    "student2": {"name": "Sam", "marks": 92},
    "student3": {"name": "John", "marks": 65},
    "student4": {"name": "Emma", "marks": 78}
}

result = above_average(user_input = students)
print(result)



"""students = [
    {"name": "Alex", "marks": 85},
    {"name": "Sam", "marks": 92},
    {"name": "John", "marks": 45},
    {"name": "Emma", "marks": 78},
    {"name": "Chris", "marks": 35}
]
Write a function passed_students(user_input) that:
1. Traverses the list.
2. Checks whether each student's marks are at least 40.
3. Adds the names of students who passed to a new list.
4. Returns that list."""

def pass_checker(user_input):
    passed = []
    for value in user_input:
        if value["marks"] >= 40:
            passed.append(value["name"])
    return passed

students = [
    {"name": "Alex", "marks": 85},
    {"name": "Sam", "marks": 92},
    {"name": "John", "marks": 45},
    {"name": "Emma", "marks": 78},
    {"name": "Chris", "marks": 35}
]
result = pass_checker(user_input = students)
print (result)


"""inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 0},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 0}
]
Write a function available_products(user_input) that:
1. Traverses the inventory.
2. Finds products whose stock is greater than 0.
3. Adds their names to a new list.
4. Returns that list."""

def available_products(user_input):
    available_items = []
    for item in user_input:
        if item["stock"] > 0:
            available_items.append(item["name"])
    return available_items

inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 0},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 0}
]

result = available_products(user_input = inventory)
print (result)


"""inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]
Traverses the list.
Finds the product with the highest price.
Returns its name"""

def most_expensive(user_input):
    max_price = 0
    target_product = ""
    for product in user_input:
        if product["price"] > max_price:
            max_price = product["price"]
            target_product = product["name"]
    return target_product

inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]
result = most_expensive(user_input = inventory)

print(f"The most expensive product is {result}")


"""students = [
    {"name": "Alex", "marks": 85},
    {"name": "Sam", "marks": 92},
    {"name": "John", "marks": 45},
    {"name": "Emma", "marks": 78},
    {"name": "Chris", "marks": 35}
]
Write a function grade_students(user_input) that:
1. Traverses the list.
2. Considers only students who scored at least 40.
3. Creates a new dictionary where each student's name is the key and their marks are the value.
4. Returns that dictionary."""

def grade_students(student_data):
    above_40 = {}
    for student in student_data:
        if student["marks"] >= 40:
            above_40[student["name"]] = student["marks"]
    return above_40

students = [
    {"name": "Alex", "marks": 85},
    {"name": "Sam", "marks": 92},
    {"name": "John", "marks": 45},
    {"name": "Emma", "marks": 78},
    {"name": "Chris", "marks": 35}
]
result = grade_students(student_data=students)
print (result)


"""inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]
Write a function called total_inventory_value() that:
1. Takes the inventory list as an argument.
2. Calculates the total value of all products in stock.
3. Returns one number."""

def total_inventory_value (inventory_list):
    sum_price = 0
    for items in inventory_list:
        sum_price = sum_price + (items["price"] * items["stock"])
    return sum_price


inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]
result = total_inventory_value(inventory_list = inventory)
print(f"The total value of in stock products is {result}")


"""inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]
Write a function above_average_price(inventory_list) that:
1. Calculates the average price of all products.
2. Returns a list of product names whose price is strictly greater than that average.
"""

def above_average(inventory_list):
    sum_price = 0
    inventory_count = 0
    for product in inventory_list:
        sum_price = sum_price + product["price"]
        inventory_count += 1
    average_price = sum_price / inventory_count

    above_average = []
    for product in (inventory_list):
        if product["price"] > average_price:
            above_average.append(product["name"])
    return above_average


inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]

result = above_average(inventory_list = inventory)

print(f"The number of products having an above average price is {result}")



"""inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]
Write a function apply_discount(inventory_list, discount) that:
1. Goes through every product.
2. Reduces each product's price by the given discount percentage.
3. Updates the original inventory list.
4. Returns the updated inventory list."""

def apply_discount(user_input, discount):
    discount = discount / 100
    for product in user_input:
        discounted_amount = product["price"] * discount
        discounted_price = product["price"] - discounted_amount
        product["price"] = discounted_price
    return user_input

inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]
updated_prices = apply_discount(user_input = inventory, discount = 35)

print (updated_prices)


"""inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]
Write a function restock_product(inventory_list, product_name, quantity) that:
1. Searches for a product by name.
2. Adds quantity to its existing stock.
3. Updates the original inventory.
4. Returns the updated inventory.
5. If the product doesn't exist, returns the inventory unchanged."""

def restock_product(inventory_list, product_name, quantity):
    for product in inventory_list:
        if product_name == product["name"]:
            product["stock"] += quantity
    return inventory_list

    
inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]

result = restock_product(inventory_list = inventory, product_name = "Monitor", quantity = 10)
print (f"The updated inventory is {result}")

"""inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]
Search for the product by its exact name.
Remove the matching dictionary from the original list.
Return the updated inventory.
If the product doesn't exist, leave the inventory unchanged."""

def remove_product(inventory_list, key):
    for product in inventory_list:
        if product["name"] == key:
            inventory_list.remove(product)
    return inventory_list

inventory = [
    {"name": "Laptop", "price": 55000, "stock": 5},
    {"name": "Mouse", "price": 800, "stock": 12},
    {"name": "Keyboard", "price": 1500, "stock": 8},
    {"name": "Monitor", "price": 12000, "stock": 3},
    {"name": "Headphones", "price": 2500, "stock": 10}
]

result = remove_product(inventory_list = inventory, key = "Mouse")
print (result)


"""students = [
    {
        "name": "Alex",
        "subjects": {
            "Python": 85,
            "Math": 90,
            "Physics": 78
        }
    },
    {
        "name": "Sam",
        "subjects": {
            "Python": 92,
            "Math": 81,
            "Physics": 88
        }
    },
    {
        "name": "John",
        "subjects": {
            "Python": 35,
            "Math": 72,
            "Physics": 65
        }
    },
    {
        "name": "Emma",
        "subjects": {
            "Python": 78,
            "Math": 95,
            "Physics": 91
        }
    }
]
Write a function - def find_python_toppers(student_data):
It should:
1. Traverse the list of students.
2. Find students who scored 80 or above in Python.
3. Return a list containing their names."""



def find_python_toppers(student_data):
    python_toppers = []
    for student_details in student_data:
        if student_details["subjects"]["Python"] > 80:
            python_toppers.append(student_details["name"])
    return python_toppers
students = [
    {
        "name": "Alex",
        "subjects": {
            "Python": 85,
            "Math": 90,
            "Physics": 78
        }
    },
    {
        "name": "Sam",
        "subjects": {
            "Python": 92,
            "Math": 81,
            "Physics": 88
        }
    },
    {
        "name": "John",
        "subjects": {
            "Python": 35,
            "Math": 72,
            "Physics": 65
        }
    },
    {
        "name": "Emma",
        "subjects": {
            "Python": 78,
            "Math": 95,
            "Physics": 91
        }
    }
]

list_toppers = find_python_toppers(student_data = students)

print(list_toppers)


