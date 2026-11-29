# # Python Knowledge with Code

# ## 1. Swap Two Numbers

# **Definition:** Swapping means exchanging the values of two variables.

# ```python
# a = 10
# b = 20

# a, b = b, a

# print("a =", a)
# print("b =", b)
# ```

# **Output:**
# ```text
# a = 20
# b = 10
# ```

# ## 2. Even or Odd Number

# **Definition:** A number divisible by 2 is an even number. Otherwise, it is odd.

# ```python
# num = 12

# if num % 2 == 0:
#     print("Even Number")
# else:
#     print("Odd Number")
# ```

# **Output:**
# ```text
# Even Number
# ```

# ## 3. Reverse a String

# **Definition:** String slicing `[::-1]` reverses a string.

# ```python
# name = "Python"

# reverse = name[::-1]

# print(reverse)
# ```

# **Output:**
# ```text
# nohtyP
# ```

# ## 4. Find the Largest Number

# **Definition:** The `max()` function returns the largest value from an iterable.

# ```python
# numbers = [10, 25, 5, 40, 15]

# largest = max(numbers)

# print("Largest:", largest)
# ```

# **Output:**
# ```text
# Largest: 40
# ```

# ## 5. Count Vowels in a String

# **Definition:** Vowels are a, e, i, o, u. We can use a loop to count them.

# ```python
# text = "Python Programming"

# count = 0

# for char in text.lower():
#     if char in "aeiou":
#         count += 1

# print("Vowels:", count)
# ```

# **Output:**
# ```text
# Vowels: 4
# ```

# ## 6. Important Python Built-in Functions

# | Function | Use |
# |---|---|
# | len() | Returns length |
# | type() | Checks data type |
# | id() | Returns object identity |
# | max() | Finds maximum value |
# | min() | Finds minimum value |
# | sum() | Adds numbers |
# | sorted() | Sorts elements |
# | range() | Generates a number sequence |
# | input() | Takes user input |
# | print() | Displays output |
# | abs() | Returns absolute value |
# | round() | Rounds a number |

# ## 7. Difference Between is and ==

# **== Operator:** Checks whether two values are equal.

# **is Operator:** Checks whether two variables refer to the same object.

# ```python
# a = [10, 20]
# b = [10, 20]

# print(a == b)
# print(a is b)
# ```

# **Output:**
# ```text
# True
# False
# ```

# ## 8. Mutable vs Immutable

# **Mutable:** Objects whose values can be changed after creation.

# Examples
