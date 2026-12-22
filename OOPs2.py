# Types of OOPs in Python

# Encapsulation: Encapsulation is the practice of bundling data (attributes) and methods (functions) that operate on that data into a single unit, typically a class. It restricts direct access to some of the object's components, which can prevent the accidental modification of data. In Python, encapsulation is achieved using private and protected attributes.

# python naming convention

# Type.      naming.      Meaning
# Pubile     name       Accessible from anywhere
# procected  _name      Accessible within the class and its subclasses
# private    __name     Accessible only within the class



# public class

# class Student:
#     def __init__(self, name, age):
#         self.name = name  # public attribute
#         self.age = age    # public attribute

# s1 = Student("Alice", 20)
# print(s1.name)  # Accessible from outside the class
# print(s1.age)   # Accessible from outside the class


# # protected class

# class Employee:
#     def __init__(self):
#         self._salary = 50000  # protected attribute

# emp = Employee()
# print(emp._salary)

# private Class

# class Bankaccount():
#     def __init__(self, balance):
#         self.__balance = balance

# account = Bankaccount(1000)
# print(account.__balance)


# Encapsulation Implementation method

# getter
# Setter

# class Bankaccount():
#     def __init__(self, balance):
#         self.__balance = balance
#     # Getter method
#     def get_balance(self):
#         return self.__balance

#     #setter method
#     def set_balance(self,amount):
#         if amount>0:
#             self.__balance = amount
#         else:
#             print("invalid balance")

# account = Bankaccount(10000)

# print("current Balance",account.get_balance())
# account.set_balance(100)
# print("update Balance :", account.get_balance())
# account.set_balance(500)


### Inheritance
## Single inheritance
# class Employee:
#     def __init__(self,name, emp_id):
#         self.name = name
#         self.emp_id = emp_id

#     def display_employee(self):
#         print("Employee Name", self.name)
#         print("Employee ID", self.emp_id)

# class Developer(Employee):
#     def write_code(self):
#         print(self.name, "is writing python code")


# dev1 = Developer("Rahul", 101)
# dev1.display_employee()
# dev1.write_code()


## mutiple inheritance
## Multilevel 
# class Father:
#     def skill(self):
#         print("gardening")

# class Mother(Father):
#     def talent (self):
#         print("cooking")

# class child(Mother):
#     def hobby(self):
#         print("playing")

# c = child()
# c.skill()
# c.talent()
# c.hobby()

# hierarchical inheritance

# class Animal:
#     def eat(self):
#         print("Animal is eating")

# class Dog(Animal):
#     def bark(self):
#         print("Dog is barking")

# class Cat(Animal):
#     def meow(self):
#         print("cat is meowing")

# d = Dog()
# c = Cat()

# d.eat()
# d.bark()

# c.eat()
# c.meow()


#### Polymorphism 

# poly means many
# morph  means forms

# class Animal:
#     def sound(self):
#         print("Animals make sounds")

# class Dog(Animal):
#     def sound(self):
#         print("Dog barks")

# class Cat(Animal):
#     def Sound(self):
#         print("Cat meows")

# dog = Dog()
# cat = Cat()

# Dog.sound()
# Cat.sound()


#### Abstraction


from abc import ABC, abstractclassmethod

class Shape(ABC):
    @abstractclassmethod
    def area(self):
        pass

class Circle(Shape):
    def __init__(self, radius):
        self.radius = radius
    def area(self):
        return 3.14*self.radius * self.radius

class Rectangle(Shape):
    def __init__(self, length, breadth):
        self.length = length
        self.breadth = breadth

    def area(self):
        return self.length * self.breadth


c1 = Circle(5)
r1 = Rectangle(10,5)


print("Circle area", c1.area())
print("Rectangle area", r1.area())
        
    


    

