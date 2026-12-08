"""Write a function get_student_info(user_input, key) that:
1. Uses the dictionary's .get() method to retrieve the value.
2. If the key doesn't exist, returns "Not available" instead of None.
student = {
    "name": "Alex",
    "age": 20,
    "marks": 85
}"""

def student_info(user_input, key):
    return user_input.get(key, "Not available")


student = {
    "name": "Alex",
    "age": 20,
    "marks": 85
}

print(student_info(student, "name"))
print(student_info(student, "grade"))


"""Write a function remove_key(user_input, key) that:
1. Removes the specified key from the dictionary.
2. Returns the value that was removed.
3. If the key doesn't exist, returns "Key not found".
Use .pop()
student = {
    "name": "Alex",
    "age": 20,
    "marks": 85,
    "city": "Kolkata"
}"""
def remove_key(user_input, key):
    return user_input.pop(key, "Key not Found")


student = {
    "name": "Alex",
    "age": 20,
    "marks": 85,
    "city": "Kolkata"
}

result = remove_key(user_input = student, key = "grade")
print(result)


"""Write a function update_student(user_input) that:
1. Changes "age" to 21.
2. Changes "marks" to 90.
3. Adds a new key "city" with value "Kolkata".
4. Uses the .update() method.
5. Returns the modified dictionary.
student = {
    "name": "Alex",
    "age": 20,
    "marks": 85
}"""

def update_student(user_input):
    user_input["age"] = 21
    user_input["marks"] = 90
    user_input["city"] = "Kolkata"
    return user_input

student = {
    "name": "Alex",
    "age": 20,
    "marks": 85
}

result = update_student(user_input = student)

print (result)

"""Create student2 as a copy of student1.

Then:
1. Change student2["marks"] to 95.
2. Print both dictionaries.
3. Observe whether changing student2 also changes student1.
student1 = {
    "name": "Alex",
    "age": 20,
    "marks": 85
}"""

def duplicate(user_input):
    student_2 = user_input.copy()

    student_2["marks"] = 95

    return user_input, student_2

student1 = {
"name": "Alex",
"age": 20,
"marks": 85
}
result = duplicate(user_input = student1)
print(result)

"""Write a function get_marks(user_input, student) that:
1. Accepts the students dictionary.
2. Accepts a student key ("student1" or "student2").
3. Returns that student's marks.
students = {
    "student1": {
        "name": "Alex",
        "age": 20,
        "marks": 85
    },
    "student2": {
        "name": "Sam",
        "age": 21,
        "marks": 92
    }
}"""

def get_marks(user_input, key):
    get_marks(user_input, key)
    return user_input[student]["marks"]

students = {
    "student1": {
        "name": "Alex",
        "age": 20,
        "marks": 85
    },
    "student2": {
        "name": "Sam",
        "age": 21,
        "marks": 92
    }
}

result = get_marks(user_input = students, key = "student1")

print(result)

"""Using the same students dictionary, write a function that:
1. Accepts a student key.
2. Updates that student's marks to 100.
3. Returns the modified students dictionary."""

def update_marks(user_input, key):
    get_marks(user_input, key)
    user_input[key]["marks"] = 100

    return user_input

students = {
    "student1": {
        "name": "Alex",
        "age": 20,
        "marks": 85
    },
    "student2": {
        "name": "Sam",
        "age": 21,
        "marks": 92
    }
}
result = update_marks(user_input = students, key = "student2")

print (result)

"""Using the same students dictionary, write a function add_grade(user_input, key) that:
1. Accepts a student key.
2. Adds a "grade" key to that student's nested dictionary.
3. Assigns "A" as the grade.
4. Returns the modified dictionary.
Test it with "student1".
students = {
    "student1": {
        "name": "Alex",
        "age": 20,
        "marks": 85
    },
    "student2": {
        "name": "Sam",
        "age": 21,
        "marks": 92
    }
}
"""

def add_grade(user_input, key):
    if key in user_input:
        user_input[key]["grade"] = "A"
        return user_input
students = {
    "student1": {
        "name": "Alex",
        "age": 20,
        "marks": 85
    },
    "student2": {
        "name": "Sam",
        "age": 21,
        "marks": 92
    }
}

result = add_grade(user_input = students, key = "student1")
print(result)


"""Using the same students dictionary, write a function remove_grade(user_input, key) that:
1. Accepts a student key.
2. Removes that student's "grade" entry.
3. Returns the modified dictionary.
4. If that student doesn't have a "grade" entry, handle it without crashing.
students = {
    "student1": {
        "name": "Alex",
        "age": 20,
        "marks": 85
    },
    "student2": {
        "name": "Sam",
        "age": 21,
        "marks": 92
    }
}
Use .pop() for the nested dictionary"""

def remove_grade(user_input, key):
    if key in user_input and "grade" in user_input[key]:
        del user_input[key]["grade"]
        return user_input
    else:
        return "Key does not exist"

students = {
    "student1": {
        "name": "Alex",
        "age": 20,
        "marks": 85
    },
    "student2": {
        "name": "Sam",
        "age": 21,
        "marks": 92
    }
}
result = remove_grade(user_input = students, key = "student1")
print(result)


"""students = {
    "student1": {
        "name": "Alex",
        "age": 20,
        "marks": 85
    },
    "student2": {
        "name": "Sam",
        "age": 21,
        "marks": 92
    },
    "student3": {
        "name": "John",
        "age": 19,
        "marks": 78
    }
}
Write a loop which prints - 
Alex scored 85
Sam scored 92
John scored 78
"""

students = {
    "student1": {
        "name": "Alex",
        "age": 20,
        "marks": 85
    },
    "student2": {
        "name": "Sam",
        "age": 21,
        "marks": 92
    },
    "student3": {
        "name": "John",
        "age": 19,
        "marks": 78
    }
}
for key, value in students.items():
    print(f"{value['name']} scored {value['marks']}")
