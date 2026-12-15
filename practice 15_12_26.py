import random as rd
import datetime as dt


"""Random Number Analyzer 🎲
Write a program that:
1. Creates an empty list called numbers.
2. Generates 10 random integers between 1 and 50 and stores them in the list.
3. Prints the generated list.
4. Randomly selects one number from the list and stores it in selected_number.
5. Determine whether selected_number is even or odd."""


numbers = []
for i in range (10):
    random_integers = rd.randint(1, 50)
    numbers.append(random_integers)
print (numbers)

selected_number = rd.choice(numbers)
print (f"The selected number is {selected_number}")

if selected_number % 2 == 0:
    print (f"The selected number {selected_number} is even")
else:
    print (f"The selected number {selected_number} is odd")


"""Generate 15 random integers between 1 and 100 and store them in a list.

Then, without using max() or min(), find:
1. The largest number in the list.
2. The smallest number in the list.
3. How many numbers are even.
4. How many numbers are odd."""

def maximum_integer(user_input):
    max_integer = user_input[0]
    for number in user_input:
        if number > max_integer:
            max_integer = number
    return max_integer

def minimum_integer(user_input):
    min_integer = user_input[0]
    for number in user_input:
        if number < min_integer:
            min_integer = number
    return min_integer

def count_even_odd(user_input):
    count_even = 0
    count_odd = 0
    odd_even = []

    for number in user_input:
        if number % 2 == 0:
            count_even += 1
            odd_even.append(count_even)
        else:
            count_odd += 1
            odd_even.append(count_odd)
    return count_even, count_odd
            


random_integers = []
for i in range (15):
    random_integer = rd.randint(1, 100)
    random_integers.append(random_integer)
print (f"The selected set of numbers is {random_integers}")

highest = maximum_integer(user_input = random_integers)
lowest = minimum_integer(user_input = random_integers)

count_of_even_odd = count_even_odd(user_input = random_integers)
print (f"The number of even and odd numbers in the selected set of numbers is {count_of_even_odd}")


