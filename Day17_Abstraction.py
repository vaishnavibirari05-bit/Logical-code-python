# # Python Abstraction

# ## 1. What is Abstraction?

# **Definition:**
# Abstraction is an OOP concept that hides unnecessary implementation details and shows only essential information to the user.

# **In simple words:**
# Abstraction means hiding internal working and showing only what is necessary.

# **Real-Life Example:**
# ATM Machine:
# - We insert our ATM card.
# - Enter our PIN.
# - Select the amount.
# - The ATM gives us money.

# We do not need to know the internal working of the ATM machine.

# This is called Abstraction.

# ## 2. Why do we use Abstraction?

# 1. To hide implementation details.
# 2. To provide security.
# 3. To reduce code complexity.
# 4. To make code easy to understand.
# 5. To improve code organization.

# ## 3. How to Achieve Abstraction in Python?

# In Python, we achieve abstraction using:

# - Abstract Class
# - Abstract Method

# We use the `abc` module to create abstract classes.

# `abc` stands for Abstract Base Class.

# ## 4. What is an Abstract Class?

# **Definition:**
# An abstract class is a class that contains one or more abstract methods.

# An abstract class cannot be used to create objects directly.

# **Syntax:**

# ```python
# from abc import ABC, abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass
# ```

# ## 5. What is an Abstract Method?

# **Definition:**
# An abstract method is a method that has only a declaration and does not contain its implementation in the abstract class.

# The child class provides its implementation.

# **Example:**

# ```python
# from abc import ABC, abstractmethod

# class Animal(ABC):

#     @abstractmethod
#     def sound(self):
#         pass


# class Dog(Animal):

#     def sound(self):
#         print("Dog is barking")


# a = Dog()
# a.sound()
# ```

# **Output:**
# ```text
# Dog is barking
# ```

# **Explanation:**
# 1. Animal is an abstract class.
# 2. sound() is an abstract method.
# 3. Dog inherits the Animal class.
# 4. Dog provides the implementation of sound().
# 5. We create an object of Dog and call the sound() method.

# ## 6. Important Rules of Abstract Class

# 1. An abstract class is created using ABC.
# 2. An abstract method is created using @abstractmethod.
# 3. We cannot create an object of an abstract class directly.
# 4. A child class must implement all inherited abstract methods to become a concrete class.
# 5. We can also define normal methods inside an abstract class.
# 6. Abstract classes can have constructors and variables.

# ## 7. Abstract Class with Normal Method

# ```python
# from abc import ABC, abstractmethod

# class Animal(ABC):

#     def eat(self):
#         print("Animal is eating")

#     @abstractmethod
#     def sound(self):
#         pass


# class Dog(Animal):

#     def sound(self):
#         print("Dog is barking")


# a = Dog()
# a.eat()
# a.sound()
# ```

# **Output:**
# ```text
# Animal is eating
# Dog is barking
# ```

# ## 8. Real-Life Example of Abstraction

# **Example: Vehicle**

# ```python
# from abc import ABC, abstractmethod

# class Vehicle(ABC):

#     @abstractmethod
#     def start(self):
#         pass


# class Car(Vehicle):

#     def start(self):
#         print("Car starts with a key")


# class Bike(Vehicle):

#     def start(self):
#         print("Bike starts with a button")


# c = Car()
# c.start()

# b = Bike()
# b.start()
# ```

# **Output:**
# ```text
# Car starts with a key
# Bike starts with a button
# ```

# ## 9. Difference Between Abstract Class and Abstract Method

# | Abstract Class | Abstract Method |
# |---|---|
# | It is a class. | It is a method. |
# | It is created using ABC. | It is created using @abstractmethod. |
# | It can contain abstract and normal methods. | It does not provide implementation in the abstract class. |
# | We cannot directly create its object. | It must be implemented by a concrete child class. |




