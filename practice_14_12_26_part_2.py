import random as rd

"""Without writing a complete function, write just three lines of Python that:
1. Import random using the alias rd.
2. Generate a random integer between 10 and 50.
3. Print that integer"""

random_integer = rd.randint(10, 50)
print (random_integer)


"""Random Choice"""
fruits = ["Apple", "Mango", "Banana", "Orange"]
selected_fruit = rd.choice(fruits)

print (selected_fruit)

"""Shuffling randomly"""
numbers = [3, 1, 5, 2, 4]

rd.shuffle(numbers)

print (numbers)


"""write a short program that:
1. Imports random as rd.
2. Creates a list of 10 integers, from 1 to 100, generated randomly.
3. Prints the list.
4. Shuffles the list.
5. Prints the shuffled list.
6. Randomly selects one number from the shuffled list and prints it.
"""

first_list = []
for i in range (10):
    number = rd.randint(1, 100)
    first_list.append(number)
print (first_list)

rd.shuffle(first_list)
print(f"The shuffled list is {first_list}")

random_number = rd.choice(first_list)
print (random_number)

"""Write a program that:
1. Imports the datetime module.
2. Stores today's date in a variable called today.
3. Prints the date."""

import datetime as dt
today = dt.date.today()
print (today)


"""Write a program that:
1. Imports datetime.
2. Gets today's date.
3. Stores the year, month and day in three separate variables.
4. Prints all three variables."""

today_date = dt.date.today()
day = today_date.day
month = today_date.month
year = today_date.year

print (day)
print (month)
print (year)


"""Write a program that:
1. Imports datetime as dt.
2. Gets the current date and time.
3. Stores the hour, minute and second in separate variables.
4. Prints all three."""

current_date = dt.date.today()
current_time = dt.datetime.now()
hour = current_time.hour
minute = current_time.minute
sec = current_time.second
print(f"The current date and time are {current_date} and {current_time} respectively")

print(f"The time can be written as {hour} hours, {minute} minutes and {sec} seconds respectively")


"""Using dt.datetime.now(), create and print:
1. The date in DD-MM-YYYY format.
2. The time in 12-hour format, including AM/PM.
Use .strftime() for both.
"""

current_date = dt.date.today()
formatted_date = current_date.strftime("%d:%m:%Y")

current_time = dt.datetime.now()
formatted_time = current_time.strftime("%I:%M:%S %p")

print (formatted_date)
print (formatted_time)
print(f"Today's date is {formatted_date} and the current time is {current_time}")
