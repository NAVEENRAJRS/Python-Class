## OOPs (Object Oriented Programming) in Python

# Class is a blueprint for creating objects. It defines the properties (attributes) and behaviors (methods) that the objects created from the class will have.
# student1 =  "naveen" 
# Student_age =  20
# Student_course =  "python"


# usinf function 
# def display_student_info(name, age, course):
#     print("Student Name:", name)
#     print("Student Age:", age)
#     print("Student Course:", course)

# display_student_info("rahul", 22, "java")

#using OOps

# class Student:
#     def __init__(self, name, age, course):
#         self.name = name
#         self.age = age
#         self.course = course

#     def display_info(self):
#         print("Student Name:", self.name)
#         print("Student Age:", self.age)
#         print("Student Course:", self.course)

# # student1 = Student("rahul", 22, "java")
# # student1.display_info()

# s1 = Student("naveen", 20, "python")
# s2 = Student("rahul", 22, "java")   


## Bank account class
# class BankAccount:
#     def __init__(self, account_number, account_holder, balance=0):
#         self.account_number = account_number
#         self.account_holder = account_holder
#         self.balance = balance

#     def deposit(self, amount):
#         if amount > 0:
#             self.balance += amount
#             print(f"Deposited: {amount}. New Balance: {self.balance}")
#         else:
#             print("Deposit amount must be positive.")

#     def withdraw(self, amount):
#         if 0 < amount <= self.balance:
#             self.balance -= amount
#             print(f"Withdrew: {amount}. New Balance: {self.balance}")
#         else:
#             print("Invalid withdrawal amount.")

#     def display_balance(self):
#         print(f"Account Number: {self.account_number}, Account Holder: {self.account_holder}, Balance: {self.balance}")


# # Creating a bank account object
# account1 = BankAccount("123456789", "John Doe", 1000)
# # Performing operations on the bank account
# account1.display_balance()
# account1.deposit(500)
# account1.withdraw(200)


