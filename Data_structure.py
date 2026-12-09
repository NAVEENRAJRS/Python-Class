# what is data structures in python

# Data structures are ways of organizing and storing data in a computer so that it can be accessed and modified efficiently. In Python, there are several built-in data structures:

# 1. List: An ordered collection of items that can be of different types. Lists are mutable, meaning you can change their content after creation.
# Example:
# my_list = [1, 2, 3, "hello", True]


# ## we will use [] to access the elements of the list

# my_list[0] = 10  # Modifying the first element
# print(my_list)  # Output: [10, 2, 3, 'hello

# list methods in python

# append() - Adds an element to the end of the list

#insert() - Inserts an element at a specified position

# remove() - Removes the first occurrence of a specified element


# pop() - Removes and returns the element at a specified index (default is the last element)


# clear() - Removes all elements from the list

#sort() - Sorts the list in ascending order (for numbers) or alphabetical order (for strings)


# Tuple: An ordered collection of items that can be of different types. Tuples are immutable, meaning their content cannot be changed after creation.
## () we will use to access the elements of the tuple
# my_tuple = (1, 2, 3, "hello", True)

# #   tuple methods in python

# # count() - Returns the number of occurrences of a specified element
# # index() - Returns the index of the first occurrence of a specified element


# ### sets in python {}

# # A set is an unordered collection of unique elements. Sets are mutable, meaning you can add or remove elements after creation.

# students = {"Alice", "Bob", "Charlie"}
# print(students) 

# #adding elements to the set
# students.add("David")
# print(students)  # Output: {'Alice', 'Bob', 'Charlie', 'David

# # removing elements from the set
# students.remove("Bob")
# print(students)  # Output: {'Alice', 'Charlie', 'David'}


# Dictionary: An unordered collection of key-value pairs. Dictionaries are mutable, meaning you can change their content after creation.
# student_info = {
#     "name": "Alice",
#     "age": 25,
#     "is_student": True
# }  

# print(student_info["age"])  # Output: {'name': 'Alice', 'age': 25, 'is_student': True}

# # Dictionary methods in python

# # keys() - Returns a view object that displays a list of all the keys in the dictionary
# # values() - Returns a view object that displays a list of all the values in the dictionary
# # items() - Returns a view object that displays a list of all the key-value pairs in the dictionary
# # get() - Returns the value for a specified key if the key is in the dictionary, otherwise returns None
# # pop() - Removes the specified key and returns the corresponding value 

# print(student_info.keys())  # Output: dict_keys(['name', 'age', 'is_student'])
# print(student_info.values())  # Output: dict_values(['Alice', 25, True])    
# print(student_info.items())  # Output: dict_items([('name', 'Alice'), ('age', 25), ('is_student', True)])



# Nesting Dictionaries: You can have dictionaries within dictionaries, allowing for more complex data structures.
# student_info = {
#     "name": "Alice",
#     "age": 25,
#     "is_student": True,
#     "courses": {
#         "math": 90,
#         "science": 85
#     }   
# }
# print(student_info["courses"]["science"])  # Output: 85