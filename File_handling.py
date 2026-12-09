## Type of file handling in python

# Text File Handling
#.txt
#.json
#.csv
#.py

# Binary File Handling
#.jpg
#.png
#.mp3
#.pdf

## Opening a file in python

# file = open("filename.txt", "mode") 

 # Open the file in read mode


# create a new file in write mode(if we do not have the file it will create a new file)
# file = open("newfile.txt", "w")
# file.write("This is a new file created in write mode.")
# file.write("\nThis is the second line in the file.")
# file.close()

# Read the contents of the file
# file = open("newfile.txt", "r")
# content = file.read()

# print(content)
# file.close()

# file1 = open("file.txt", "w")
# file1.write("This is a new file created in write mode.")
# file1.close()

## Appending to a file
# file = open("newfile.txt", "a")
# file.write("\nThis is an appended line.")
# file.close()

## mode.     Meaning.       Behavior
# r          Read          Opens a file for reading (default mode). The file pointer is placed at the beginning of the file. If the file does not exist, it raises a FileNotFoundError.
# w          Write         Opens a file for writing. If the file already exists, it truncates the file to zero length. If the file does not exist, it creates a new file.
# a          Append        Opens a file for appending. The file pointer is at the end of the file if the file exists. If the file does not exist, it creates a new file           
# x          Create        Creates a new file. If the file already exists, the operation fails with a FileExistsError.            
# r+         Read/Write    Opens a file for both reading and writing. The file pointer is placed at the beginning of the file. If the file does not exist, it raises a FileNotFoundError.
# W+         Write/Read    Opens a file for both writing and reading. If the file already exists, it truncates the file to zero length. If the file does not exist, it creates a new file.        
# a+         Append/Read   Opens a file for both appending and reading. The file pointer is at the end of the file if the file exists. If the file does not exist, it creates a new file.

## readline() method

# file = open("newfile.txt", "r")
# line1 = file.readlines()
# line2 = file.readline()
# print("Line 1:", line1)
# print("Line 2:", line2)
# file.close()

# Method      result

# read()      Reads the entire file and returns it as a string.
# readline()  Reads a single line from the file and returns it as a string.
# readlines() Reads all the lines in the file and returns them as a list of strings.

# Standerd way to open a file using the with statement

# with open("newfile.txt", "r") as file:
#     content = file.read()
#     print(content)


### Student Registration System

# from distro import name


# def register_student():
#     name = input("Enter student name: ")
#     age = input("Enter student age: ")
#     course = input("Enter student course: ")

#     with open("students.txt", "a") as file:
#         file.write(f"Name: {name}\n")
#         file.write(f"Age: {age}\n")
#         file.write(f"Course: {course}\n")
#         file.write("------------------------\n")

#     print("Student registered successfully!")
    

# print("Student registered successfully!")

# def view_registered_students():
#     with open("students.txt", "r") as file:
#         content = file.read()
#         print("Registered Students:")
#         print(content)

# register_student()
# register_student()
# view_registered_students()


# creat a new file and append the data to it and count the number of lines in the file and print the number of lines in the file

with open("data.txt", "a") as file:
    file.write("Hello, World1\n")
    file.write("Hello, World2\n")
 
with open("data.txt", "r") as file:
    print(file.readlines())
    count = len(file.readlines())
    print("Number of lines in the file:", count)

# Function to create a file and append data
# def create_file():
#     with open("data.txt", "a") as file:
#         file.write("Hello, World1\n")
#         file.write("Hello, python\n")

#     print("Data appended to the file successfully!")

# # Function to count the number of lines in the file
# def count_lines():
#     with open("data.txt", "r") as file:
#         lines = file.readlines()
#         count = len(lines)
#         print("Number of lines in the file:", count)

# create_file()
# count_lines()