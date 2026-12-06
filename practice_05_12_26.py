
from typing import Final


First_Name = "Alice"
Last_Name = "Smith"
Age = 25
College_Name = "Netaji Subhash Engineering College"
Current_Semester = 1

#Concatenating strings to create a full name
Full_Name = First_Name + " " + Last_Name

#Using f-string to format the output
print(f"Hello my name is {Full_Name}, and I am {Age} years old.")

#Making String Modifications
Full_Name = Full_Name.upper()
College_Name = College_Name.title()
Age = Age + 5
Name_Length = len(Full_Name)






a = 47
b = 6

addition = a + b
substraction = a - b
Multiplication = a * b
Division = a / b
Floor_Division = a // b
Modulus = a % b
Exponentiation = a ** b


Required_Solution = addition * substraction
print(f"The required solution is: {Required_Solution}")





x = 25
y = 12.5
z = "Python"
a = True

print(f"x is of type: {type(x)}")
print(f"y is of type: {type(y)}")
print(f"z is of type: {type(z)}")
print(f"a is of type: {type(a)}")

x = 25.00
y = 13
x = "25.00"
print(f"{x}, {z}")

print(f"x is equal to {x}")










product = "Wireless Mouse"
price = 799.50
quantity = 3
discount = 0.10 #Since discount is 10%, we represent it as 0.10

Total_Price_Before_Discount = price * quantity
Discounted_Amount = Total_Price_Before_Discount * discount
Final_Price = Total_Price_Before_Discount - Discounted_Amount
Average_Price_Per_Item = Final_Price / quantity

print(f"Product: {product}")
print(f"Original Total: ₹{Total_Price_Before_Discount:.2f}")
print(f"Discount: ₹{Discounted_Amount:.2f}")
print(f"Final Price: ₹{Final_Price:.2f}")
print(f"Average Price: ₹{Average_Price_Per_Item:.2f}")










marks = 75
if marks >= 90:
    print("Grade A")
elif marks >= 80 and marks < 90:
    print("Grade B")
elif marks >= 70 and marks < 80:
    print("Grade C")
elif marks >= 60 and marks < 70:
    print("Grade D")
else:
    print("Grade F")









for i in range (2, 21):
    if i % 2 == 0:
        print(f"{i} is an even number")







sum = 0
i = 1
while i <= 10:
    sum = sum + i
    i = i + 1

print(f"The sum of all the numbers from 1 to 10 is {sum}")




programming_languages = ["Python", "Java", "C++", "JavaScript", "Rust", "C", "R", "SQL"]
for language in programming_languages:
    print(language)


print(programming_languages[0])
print(programming_languages[2])
print(programming_languages[-1])








numbers = [12, 25, 8, 34, 19, 42, 7, 56, 31, 15]
for i in range(5):
    print(numbers[i])

print(numbers[2:7])

print(numbers[7:10])

numbers_copy = numbers.copy()
numbers_copy.reverse()
print(f"Reversed List: {numbers_copy}")





shopping_list = ["Milk", "Bread", "Eggs", "Butter"]

shopping_list.append("Cheese")
shopping_list.insert(1, "Apples")
shopping_list.remove("Bread")
shopping_list.pop()







numbers = [4, 7, 2, 7, 9, 4, 1, 7, 3]
numbers.sort()
count_of_7 = numbers.count(7)
index_of_4 = numbers.index(4)
numbers_copy = numbers.copy()
numbers_copy.reverse() 

print(f""" Sorted List: {numbers}
Count of 7: {count_of_7}
Index of 4: {index_of_4}
Reversed Copy: {numbers_copy}""")









numbers = [15, 28, 34, 47, 52, 63, 71, 86, 92, 105]
for i in range(4):
    print(numbers[i])

for i in range (6, 10):
    print(numbers[i])

for i in range(1, 9):
    print(numbers[i])

numbers.reverse()
print(f"The reversed list is: {numbers}")

print(numbers[2])
print(numbers[6])









fruits = ["Apple", "Banana", "Mango", "Orange", "Grapes"]

fruits.append("Pineapple")
fruits.insert(2,"Watermelon")
fruits.remove("Banana")
fruits.pop()

print("The number of fruits in the list is:", len(fruits))
print("The fruits in the list are:", fruits)









numbers = [12, 5, 8, 12, 3, 9, 5, 15, 12]

number_count = numbers.count(12)
index = numbers.index(5)

print("The number 12 appears", number_count, "times in the list and the index of the first occurence of 5 is", index)

numbers.sort()
numbers.append(100)

print("The sorted and reversed list is:", numbers)








Student_Details = {
    "Name": "Samantha Wheeler",
    "Age": 28,
    "College": "Netaji Subhash Engineering College",
    "Branch": "Artificial Intelligence and Data Science",
}

print(Student_Details["Name"])
print(Student_Details["Age"])
print(Student_Details["College"])
print(Student_Details["Branch"])









product = {
    "name": "Wireless Mouse",
    "price": 799,
    "stock": 25
}

product["brand"] = "Logitech"
product["price"] = 899
product["stock"] = 20
product.pop("stock")

print(product["brand"])
print(product["price"])