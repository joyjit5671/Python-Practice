
from practice_05_12_26 import Student_Details


def total_marks(marks_list):
    sum_of_marks = 0
    for marks in marks_list:
        sum_of_marks = sum_of_marks + marks
    return sum_of_marks

def average_marks(marks_list, sum_of_marks):
    average = sum_of_marks/len(marks_list)
    return average

def max_min(marks_list):
    max_marks = 0
    min_marks = marks_list[0]

    for marks in marks_list:
        if max_marks < marks:
            max_marks = marks


    for marks in marks_list:
        if min_marks > marks:
            min_marks = marks

    return max_marks, min_marks

def pass_verification(marks_list):
    fail_count = 0
    for marks in marks_list:
        if marks < 40:
            fail_count = fail_count + 1

    return fail_count

marks = [78, 45, 92, 34, 88, 56, 73, 29, 95, 61]

sum_marks = total_marks (marks_list = marks)
print(f"The total marks is {sum_marks}")

avg_marks = average_marks (marks_list = marks, sum_of_marks = sum_marks)
print(f"The average of the marks obtained is {avg_marks}")

highest_lowest = max_min(marks_list = marks)
print(f"The highest marks and lowest marks is {highest_lowest} respectively")

pass_count = len(marks) - pass_verification(marks)
print(f"The number of students Passing the class is {pass_count}")



#Question - 2


def count_words(words):
    word_count = {}

    for word in words:
        if word in word_count:
            word_count[word] = word_count[word] + 1
        else:
            word_count[word] = 1

    return word_count


words = ["apple", "banana", "apple", "orange", "banana",
         "apple", "grape", "orange", "banana", "apple"]

result = count_words(words)

print("Word frequencies:", result)
print("Unique words:", len(result))



#Question 3
def marks_average(students_list):
    average_marks_of_student = {}
    for student in students_list:
        total = 0
        total_subjects = len(students_list[student])
        for marks in students_list[student]:
            total = total + marks
        average_marks_of_student[student] = total / total_subjects
    return average_marks_of_student

def passed_students(average_list):
    pass_count = 0
    for student in average_list:
        if average_list[student] > 40:
            pass_count += 1
    return pass_count

def topper_finder(average_list):
    highest = 0
    for student in average_list:
        if average_list[student] > highest:
            highest = average_list[student]
            topper_name = student
    return topper_name, highest


def unique_marks(students_list):
    unique_set = set ()
    for student in students_list:
        for marks in students_list[student]:
            unique_set.add(marks)
    return unique_set



students = {
    "Alex": [78, 85, 92],
    "Ben": [45, 56, 39],
    "Charlie": [90, 95, 88],
    "David": [32, 40, 35],
    "Emma": [67, 72, 81]
}

average_list = marks_average(students_list = students)
print(f"The average of all the marks obtained by each student is {average_list}")

pass_count = passed_students(average_list = average_list)
print(f"The number of students of passed is {pass_count}")

topper = topper_finder(average_list = average_list)
print(f"The topper is {topper}")

fascinating_numbers = unique_marks(students_list = students)
print(fascinating_numbers)




"""Question 1 - Write a function called list_analyzer(numbers) that:
1. Creates a new empty list.
2. Traverses the original list.
3. Adds only numbers greater than 30 to the new list.
4. Returns the new list.
numbers = [12, 45, 23, 67, 34, 89, 10, 56] """

def list_analyzer(user_input):
    modified_list = []
    for number in user_input:
        if number > 30:
            modified_list.append(number)
    return modified_list

numbers = [12, 45, 23, 67, 34, 89, 10, 56]

result = list_analyzer(user_input = numbers)

print(f"The modified list is {result}")


"""Question 2 - Filtering with a condition
Write a function even_numbers(numbers) that:
1. Creates an empty list.
2. Loops through numbers.
3. Adds only the even numbers to the new list using .append().
4. Returns the new list.
numbers = [12, 45, 23, 67, 34, 89, 10, 56]"""

def even_checker(user_input):
    even_list = []
    for number in user_input:
        if number % 2 == 0:
            even_list.append(number)
    return even_list

numbers = [12, 45, 23, 67, 34, 89, 10, 56]

result = even_checker(user_input = numbers)
print(f"The list of even numbers in the user's input data is {result}")



"""Question 3 - Modifying a list
Write a function modify_numbers(numbers) that:
1. Creates an empty list called new_list.
2. Loops through the original list.
3. If a number is greater than 25, multiply it by 2 and append it to new_list.
4. Otherwise, append the original number unchanged.
5. Return new_list.
numbers = [10, 20, 30, 40, 50]
"""
def modify_numbers(user_input):
    new_list = []
    for number in user_input:
        if number > 25:
            new_number = number * 2
            new_list.append(new_number)
        else:
            new_list.append(number)
    return new_list

numbers = [10, 20, 30, 40, 50]
result = modify_numbers(user_input = numbers)
print(f"The new list is {result}")



"""Question 4 - Finding large numbers
Write a function find_large_numbers(numbers) that:
1. Creates an empty list.
2. Loops through the original list.
3. Adds numbers that are greater than 30 and less than 70 to the new list.
4. Returns the new list.
numbers = [15, 42, 8, 63, 27, 90, 34]"""

def find_large_numbers(user_input):
    null_list = []
    for number in user_input:
        if number > 30 and number < 70:
            null_list.append(number)
    return null_list

numbers = [15, 42, 8, 63, 27, 90, 34]
result = find_large_numbers(user_input = numbers)
print(f"The new list is {result}")


"""Question 5 - Index Traversal
Write a function analyze_positions(numbers) that:
1. Creates an empty list called result.
2. Loops through the list using range(len(numbers)).
3. Checks whether the element at the current index is greater than 40.
4. If it is, append that element multiplied by 2 to result.
5. Returns result.
numbers = [14, 27, 35, 48, 52, 69, 73, 86]"""

def analyze_positions(user_input):

    result = []
    for i in range (0, len(user_input)):
        if user_input[i] > 40:
            new_number = user_input[i] * 2
            result.append(new_number)
    return result


numbers = [14, 27, 35, 48, 52, 69, 73, 86]
answer = analyze_positions(user_input = numbers)
print(f"The modified result is {answer}")  



"""Question 6 - List of even Indexes - Write extract_positions(numbers) that:
1. Creates an empty list called result.
2. Traverses the list using range(len(numbers)).
3. Selects elements at even indexes (0, 2, 4, 6...).
4. Appends those elements to result.
5. Returns result.
numbers = [11, 24, 37, 42, 55, 68, 73, 86]"""

def even_indexes(user_input):
    new_list = []
    for i in range (0, len(user_input)):
        if i % 2 == 0:
            new_list.append(user_input[i])
    return new_list

numbers = [11, 24, 37, 42, 55, 68, 73, 86]
result = even_indexes(user_input = numbers)
print(f"The new list is {result}")

"""Question 7 - Write a function extract_middle(numbers) that:
1. Creates a new list containing elements from index 2 up to (but not including) index 6.
2. Returns that new list.
numbers = [10, 20, 30, 40, 50, 60, 70, 80]
Dont use Loops"""

def extract_middle(user_input):
    new_list = [(user_input[2:6])]
    return new_list

numbers = [10, 20, 30, 40, 50, 60, 70, 80]
result = extract_middle(user_input = numbers)
print(f"The new list is {result}")


"""Question 8 - Write a function reverse_list(numbers) that:
1. Creates a reversed copy of the list.
2. Returns the reversed list.
3. Does not modify the original list.
Use Python's built-in functionality. No need to reinvent the wheel!
numbers = [10, 20, 30, 40, 50, 60]"""

def reverse_digits(user_input):
    copied_list = user_input.copy()
    copied_list.reverse()
    return copied_list

numbers = [10, 20, 30, 40, 50, 60]
result = reverse_digits(user_input = numbers)
print(f"The reversed sequence is {result}")



"""Write these operations:
1. Insert 30 at index 2.
2. Insert 5 at the beginning.
3. Insert 60 at the end.
Use .insert() for all three.
numbers = [10, 20, 40, 50]"""

numbers = [10, 20, 40, 50]
numbers.insert(2, 30)
numbers.insert(0, 5)
numbers.append(60)
print(numbers)


"""Write code to:
1. Remove the element at index 2 using pop().
2. Remove the value 30 using remove().
3. Store the element returned by pop() in a variable called removed.
4. Print both removed and numbers.
numbers = [10, 20, 30, 40, 50, 30]"""

numbers = [10, 20, 30, 40, 50, 30]
removed = numbers.pop(2)
del numbers[2]
print(removed)
print(numbers)

"""1. Find the index of the first occurrence of 20.
2. Count how many times 20 appears.
3. Find the index of 50.
Use .index() and .count().
numbers = [10, 20, 30, 40, 20, 50, 20, 60]"""

numbers = [10, 20, 30, 40, 20, 50, 20, 60]
num_count = numbers.count(20)
num_index = numbers.index(50)

print(f"The number of times 20 occurs is {num_count} and the index of 50 is {numbers.index}")



"""Your tasks:
Given the same students list, write a function which should return a new list containing the total marks of each student, in order.
students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]"""

def sum_of_marks(user_input):
    new_list = []
    for student in students:
        total = 0
        for i in range (1, 4):
            total = total + student[i]
        new_list.append(total)
    return new_list

students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]
result = sum_of_marks(user_input = students)
print(result)



"""Write a function highest_marks(students) that:
1. Creates an empty list called result.
2. Traverses each student's list.
3. Finds the highest mark for that student.
4. Appends that highest mark to result.
5. Returns result.
students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]"""

def highest_marks(user_input):
    result = []
    for student in user_input:
        highest = 0
        for i in range (1, 4):
            if highest < student[i]:
                highest = student[i]
        result.append(highest)

    return result


students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]

answer = highest_marks(user_input = students)
print(answer)







"""Requirements:
1. Create an empty result list.
2. Traverse each student's inner list.
3. Calculate the sum of their marks.
4. Calculate their average (3 subjects).
5. Append the average to result.
6. Return result.
students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]"""
def average_stud(user_input):
    result = []
    for student in user_input:
        total = 0
        for i in range (1, 4):
            total = total + student[i]
        average = total / 3
        result.append(average)
    return result

students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]

answer = average_stud(user_input = students)

print(answer)


"""Write a function update_marks(students) that:
1. Finds Ben's record.
2. Changes Ben's first mark from 72 to 80.
3. Changes Charlie's third mark from 89 to 95.
4. Returns the updated students list.
students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]"""

def update_marks(user_input):
    for student in user_input:
        if student[0] == "Ben":
            student[1] = 80
        if student[0] == "Charlie":
            student[3] = 95

    return user_input

students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]

result = update_marks(user_input = students)
print(result)



"""The function should:
1. Traverse the list of students.
2. Check whether the student's name matches name.
3. If found, return that student's entire record.
4. If no student is found, return None.
students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]"""


def name_search(user_input, name):
    sum_marks = 0
    for student in user_input:
        if name == student[0]:
            for i in range (1, 4):
                sum_marks = sum_marks + student[i]
            average = sum_marks / 3
            return average
        
    return None

students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]

print(name_search(students, "Alex"))


"""Using the same student data write the list of students 
whose average is atleast 80
students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]"""

def filter_toppers(user_input):
    new_list = []
    for student in user_input:
        total = 0
        for i in range (1, 4):
            total = total + student[i]
        average = total / 3
        if average >= 80:
            new_list.append(student[0])
    return new_list

students = [
    ["Alex", 85, 90, 78],
    ["Ben", 72, 88, 91],
    ["Charlie", 95, 92, 89],
    ["David", 60, 75, 80]
]

result = filter_toppers(user_input = students)

print(f"The names of the students having more than 80 as their average is:", result)








    
        
