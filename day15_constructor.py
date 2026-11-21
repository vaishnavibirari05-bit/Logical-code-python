# 1. Student Management System

# Create a Student class with the following attributes:
# - Student name
# - Roll number
# - Course
# Create a method display_details() to display all student information. Create three student objects.

# class Student:
#     c_name = "python"
#     def __init__(self, name, roll_no):
#         self.name = name
#         self.roll_no = roll_no
     

#     def display(self):
#         print("Name:", self.name)
#         print("Roll No:", self.roll_no)
#         print(Student.c_name)


# s1 = Student("Vaishnavi", 101)
# s1.display()

# s2 = Student("mansi", 12)
# s2.display()

# s3 = Student("Sunita",45)
# s3.display()


# 2. Employee Salary Details

# Create an Employee class with:
# - Employee name
# - Employee ID
# - Basic salary
# Create a method calculate_salary() that calculates and displays the annual salary.

# class Employee:
#     def __init__(self, name, emp_id, salary):
#         self.name = name
#         self.emp_id = emp_id
#         self.salary = salary

#     def salary(self):
#         print("Name:", self.name)
#         print("Employee ID:", self.emp_id)
#         print("Salary:", self.salary * 12)


# e1 = Employee("Pravin Bhau", 101, 25000)
# e1.salary()

# 3. Mobile Phone Details
# Create a Mobile class with brand, model and price.
# Create the following methods:
# - display_details()
# - apply_discount(discount)
#    Pass the discount amount as an argument and display the final price.

# class Mobile:
#     def __init__(self, brand, model, price):
#         self.brand = brand
#         self.model = model
#         self.price = price

#     def display(self):
#         print("Brand:", self.brand)
#         print("Model:", self.model)
#         print("Price:", self.price)


# m1 = Mobile("Samsung", "S24", 50000)
# m1.display()


# 4. Bank Account

# Create a BankAccount class with account holder name and balance.

# Create methods:
# - deposit(amount)
# - withdraw(amount)
# - display_balance()
#    Perform deposit and withdrawal operations

# class BankAccount:
#     def __init__(self, name, acc_no, balance):
#         self.name = name
#         self.acc_no = acc_no
#         self.balance = balance

#     def deposit(self, amount):
#         self.balance += amount
#         print("Deposited:", amount)

#     def withdraw(self, amount):
#         if amount <= self.balance:
#             self.balance -= amount
#             print("Withdrawn:", amount)
#         else:
#             print("Insufficient Balance")

#     def display(self):
#         print("Name:", self.name)
#         print("Account No:", self.acc_no)
#         print("Balance:", self.balance)


# b1 = BankAccount("Vaishnavi", 166563598865, 100200)

# b1.deposit(2000)
# b1.withdraw(3000)
# b1.display()

# b2 = BankAccount("Ashvini", 6456984526952,15000)
# b2.withdraw(98565)
# b2.deposit(98546)
# b2.display()

# 5. Car Rental System
# Create a Car class with car name, rent per day and number of rental days.
# Create a method calculate_rent() that accepts the number of days and calculates the total rental amount.

# class Car:
#     def __init__(self, car_name, rent_per_day):
#         self.car_name = car_name
#         self.rent_per_day = rent_per_day

#     def calculate_rent(self, days):
#         total = self.rent_per_day * days

#         print("Car Rental Details")
#         print("Car Name", self.car_name)
#         print("Rent Per Day", self.rent_per_day)
#         print("Rental Days", days)
#         print("Total Rent", total)


# name = input("Enter car name: ")
# rent = int(input("Enter rent per day: "))
# days = int(input("Enter rental days: "))

# c1 = Car(name, rent)
# c1.calculate_rent(days)



# Create a Laptop class with a no-argument constructor.

# Initialize the following values inside the constructor:
# - Brand = Dell
# - RAM = 16GB
# - Price = 55000
#    Create a method to display laptop details.

# class Laptop:
#     def __init__(self):
#         self.brand = "Dell"
#         self.ram = "16GB"
#         self.price = 55000

#     def display(self):
#         print("Laptop Details")
#         print("Brand",self.brand)
#         print("RAM",self.ram)
#         print("Price",self.price)


# l1 = Laptop()
# l1.display()