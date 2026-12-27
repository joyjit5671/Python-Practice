"""Question 1 — Classes, objects and attributes

Create a class called Student with three attributes:
- name
- roll_number
- marks
Use __init__() to initialize them.

Create two student objects with different values and print their respective attributes using dot notation."""


"""Creating methods
Extend your existing StudentDetails class by adding two methods:
- display_details() — prints the student's name, roll number and marks.
- update_marks(new_marks) — changes the student's marks to the new value.
Then:
1. Display Alex's details.
2. Update Alex's marks to 95.
3. Display Alex's details again.
4. Display Steve's details to verify that his marks remain unchanged.
The objective is to understand how methods interact with instance attributes and how self works."""

class StudentDetails:
    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def display_details(self):
        print (self.name, self.roll_number, self.marks)

    def update_marks(self, updated_marks):
        self.marks = updated_marks

student_1 = StudentDetails(name = "Alex", roll_number = 1, marks = 75)
student_2 = StudentDetails(name = "Steve", roll_number = 2, marks = 85)

print (student_1.__dict__)
print (student_2.__dict__)

student_1.display_details()

student_1.update_marks(95)

student_1.display_details()

student_2.display_details()

"""Default attribute values
Create a class called BankAccount.

Attributes:
- account_holder
- account_number
- balance — initialized to 0 by default.
Methods:
- deposit(amount) — increases the balance.
- withdraw(amount) — decreases the balance only if sufficient funds are available. Otherwise, print "Insufficient balance".
- display_balance() — displays the account holder's name and current balance.
Operations to perform:
1. Create two bank accounts.
2. Deposit ₹5,000 into the first account.
3. Withdraw ₹2,000 from the first account.
4. Attempt to withdraw another ₹4,000.
5. Display both account balances."""

class BankAccount:
    def __init__(self, account_holder, account_number, balance = 0):
        self.account_holder = account_holder
        self.account_number = account_number
        self.balance = balance

    def display_details(self):
        print (self.account_holder, self.account_number, self.balance)

    def money_deposit(self, amount_deposited):
        self.balance += amount_deposited

    def money_withdrawl(self, amount_withdrawn):
        if self.balance >= amount_withdrawn:
            self.balance -= amount_withdrawn
        else:
            print ("Insufficient Funds")

    def display_balance(self):
        print (self.balance)

holder_1 = BankAccount(account_holder="Joyjit", account_number = 123456)
holder_2 = BankAccount(account_holder= "Neel", account_number = 678910)

holder_1.money_deposit(5000)

holder_1.money_withdrawl(2000)

holder_1.money_withdrawl(4000)

holder_1.display_details()
holder_2.display_details()

"""Create a class called Employee.

Class attribute:

- company = "Google"

Instance attributes:
- name
- employee_id
- salary
Tasks:
1. Create three employee objects with different details.
2. Print the company name for all three employees.
3. Change the company name to "Microsoft" through the class itself.
4. Print the company name for all three employees again.
5. Change only the first employee's company to "Amazon" through the object.
6. Print all three company names again.
Also, print the first and second employees' __dict__."""

class Employee:
    company = "Google"
    
    def __init__(self, name, employee_id, salary):
        self.name = name
        self.employee_id = employee_id
        self.salary = salary
#1
employee_1 = Employee(name = "Dave", employee_id=12345, salary = 40000)
employee_2 = Employee(name = "Doe", employee_id = 45678, salary = 45000)
employee_3 = Employee(name = "Jake", employee_id=678910, salary = 50000)

#2
print (employee_1.company, employee_2.company, employee_3.company)

#3
Employee.company = "Microsoft"

#4
print (employee_1.company, employee_2.company, employee_3.company)

#5
employee_1.company = "Amazon"

#6
print (employee_1.company, employee_2.company, employee_3.company)

#7
print(employee_1.__dict__)
print(employee_2.__dict__)

"""Create a class called Product.

Class attributes:
- store_name = "Amazon"
- total_products = 0
Instance attributes:
- name
- price
- quantity
Requirements:
1. Every time a new product object is created, increase total_products by 1 automatically.
2. Create a method restock(amount) that increases the product's quantity.
3. Create a method sell(amount) that decreases its quantity if sufficient stock is available.
4. Create a method inventory_value() that returns the product's price multiplied by its quantity.
Create three product objects, test all the methods, and print the total number of product objects created."""

class Product:
    store_name = "Amazon"
    total_products = 0

    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity
        
        Product.total_products += 1
    
    def restock(self, amount):
        self.quantity = amount

    def sell(self, amount):
        if self.quantity >= amount:
            self.quantity -= amount
        else:
            print ("Out of Stock")

    def inventory_value(self):
        print(f"The inventory value of {self.name} is {self.price * self.quantity}")

"""Create a class called BankAccount.

Instance attributes:
- name
- balance
Methods:
- transfer(receiver, amount) — transfers money from the calling object's balance to another object's balance, provided sufficient funds are available.
- display_balance() — displays the account holder's name and balance.
Tasks:
1. Create Alex's account with ₹10,000.
2. Create Steve's account with ₹5,000.
3. Transfer ₹3,000 from Alex to Steve.
4. Attempt to transfer ₹8,000 from Alex to Steve.
5. Display both balances."""

class BankAccount:
    def __init__(self, name, balance):
        self.name = name
        self.balance = balance

    def money_transfer(self, receiver, amount):
        if self.balance >= amount:
            self.balance -= amount
            receiver.balance += amount
        else:
            print ("Insufficient Funds")

    def display_balance(self):
        print (self.balance)
#1
holder_1 = BankAccount(name = "Alex", balance = 10000)
holder_2 = BankAccount(name = "Steve", balance = 5000)

#2
holder_1.money_transfer(receiver = holder_2, amount = 3000)

#3
holder_2.money_transfer(receiver = holder_1, amount = 10000)

holder_1.display_balance
holder_2.display_balance


"""Create a class called Student.

Instance attributes:
- name
- roll_number
- marks — a dictionary containing subject names and marks.
Methods:
- calculate_average() — returns the student's average marks.
- highest_subject() — returns the subject in which the student scored the highest.
- update_marks(subject, new_marks) — updates marks for a particular subject.
Tasks:
1. Create three student objects, each having marks in Python, Math and Physics.
2. Store all three objects inside a list.
3. Traverse the list and print each student's name, average marks and highest-scoring subject.
4. Find the student with the highest average.
5. Update one student's marks and recalculate their average."""

class Student:

    def __init__(self, name, roll_number, marks):
        self.name = name
        self.roll_number = roll_number
        self.marks = marks

    def calculate_average(self):
        sum_marks = 0
        for subject in self.marks:
            sum_marks += self.marks[subject]
        average = sum_marks / len(self.marks)
        return average
    
    def highest_subject(self):
        highest = -1
        for subject in self.marks:
            if self.marks[subject] > highest:
                highest = self.marks[subject]
                highest_subject = subject
                return highest_subject

    def update_marks(self, subject, new_marks):
        self.marks[subject] = new_marks

student_1 = Student(name = "Alex", roll_number= 1, marks = {
    "Python": 85,
    "Math": 90,
    "Physics": 78
})

student_2 = Student(name = "Steve", roll_number= 2, marks = {
    "Python": 88,
    "Math": 79,
    "Physics": 85
})


student_3 = Student(name = "Notch", roll_number= 3, marks = {
    "Python": 95,
    "Math": 90,
    "Physics": 88
})

student_list = [student_1, student_2, student_3]

#Printing Student credentials
for students in student_list:
    average = students.calculate_average()
    highest_subject = students.highest_subject()
    print (students[1], average, highest_subject)

