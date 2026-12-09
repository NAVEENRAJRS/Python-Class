# for variable in sequence:
#     # Perform some operation with variable
#     print(variable)

# for i in range(1, 5): #range(n, n-1)
#     print(i)  # Output: 0, 1, 2, 3, 4

# for i in range(5,0,-1):
#     print(i)  # Output: 5, 4, 3, 2, 1

# Create a multiplication table using for  loop 

# for i in range(1, 11):
#     number = i *2
#     print(number)  # Output: 2, 4, 6, 8, 10, 12, 14, 16, 18, 20

# number = int(input("Enter a number: "))

# for i in range(1, 11):
#     result = number * i
#     print(f"{number} x {i} = {result}")


# fruits = ["apple", "banana", "cherry"]

# for fruit in fruits:
#     print(fruit)  # Output: apple, banana, cherry

# print(fruits)    


# Lopp using if condition

# number=[1,2,3,4,5,6,7,8,9,10]

# for number in number:
#     if number % 2 == 0:
#         print(f"{number} is even")
#     else:
#         print(f"{number} is odd")

# fruits = ("apple", "banana", "cherry")

# for fruit in fruits:
#     print(fruit) 

## loop using Dictionary

# student_info = {
#     "name": "Alice",
#     "age": 25,
#     "is_student": True,
#     "courses": {
#         "math": 90,
#         "science": 85
#     }   
# }

# print(student_info["courses"]["math"])

### while Loop 

    #while loop
    # Perform some operation
    # Update the condition to eventually break the loop

# print num,ber from 1 to 5 using while loop

# i = 1
# while i <= 5:
#     print(i)
#     i += 1  # Increment i by 1 to avoid infinite loop

## input validation using while loop

# Password = input("Enter your password: ")

# while Password != "secret":
#     print("Incorrect password. Please try again.")
#     Password = input(" Try again Enter your password: ")

# print("Access granted. Welcome!")


# The Break  and continue statements in for loop

# break statement   

    # for i in range(1, 11):
    #     if i == 5:
    #         break  # Exit the loop when i is 5
    #     print(i)  # Output: 1, 2, 3, 4

# continue statement

# for i in range(1, 11):
#     if i == 5:
#         continue  # Skip the rest of the loop when i is 5
#     print(i)  # Output: 1, 2, 3, 4, 6, 7, 8, 9, 10



## Break in while loop

# number = 1
# while number <= 10:
#     if number == 5:
#         break  # Exit the loop when number is 5
#     print(number)  # Output: 1, 2, 3, 4
#     number += 1


# WRP to denote the student has passed the exam nor not using while loop and break statement

# marks = int(input("Enter your marks: "))
# while marks < 0 or marks > 100:
#     print("Invalid marks. Please enter a value between 0 and 100.")
#     marks = int(input("Enter your marks: "))
    
# if marks >= 40:
#     print("Congratulations! You have passed the exam.")
    
# else:
#     print("Sorry, you have failed the exam.")
         

### Product values using  loop and continue statement

# products = ["apple", "banana", "cherry", "date", "elderberry"]

# prices = [400, 200, 300, 100, 500]

# for i in range(len(products)):
#     print("Product:", products[i])
#     print("Price:", prices[i])
#     print("--------------------")



#    ###Print only even number between two entered numbers from the users 
# start = int(input("Enter the first number: "))
# end = int(input("Enter the second number: "))

# while start <= end:
#     if start % 2 == 0:
#         print(start)

#     start += 1

# num1=int(input("Enter the first number: "))
# num2=int(input("Enter the second number: "))


# for i in range(num1, num2 + 1):
#     if i % 2 == 0:
#         print(i)