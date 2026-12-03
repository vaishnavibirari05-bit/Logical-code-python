
# 1. Prime Number

num = int(input("Enter a number: "))

if num > 1:
    for i in range(2, num):
        if num % i == 0:
            print("Not Prime")
            break
    else:
        print("Prime Number")
else:
    print("Not Prime")


# 2. Largest of Three Numbers

a = int(input("Enter first number: "))
b = int(input("Enter second number: "))
c = int(input("Enter third number: "))

if a >= b and a >= c:
    print("Largest:", a)
elif b >= a and b >= c:
    print("Largest:", b)
else:
    print("Largest:", c)


# 3. Palindrome Number

num = int(input("Enter a number: "))
temp = num
rev = 0

while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10

if temp == rev:
    print("Palindrome Number")
else:
    print("Not Palindrome")


# 4. Armstrong Number

num = int(input("Enter a number: "))
temp = num
total = 0
power = len(str(num))

while num > 0:
    rem = num % 10
    total = total + rem ** power
    num = num // 10

if temp == total:
    print("Armstrong Number")
else:
    print("Not Armstrong Number")


# 5. Fibonacci Series

n = int(input("Enter number of terms: "))

a = 0
b = 1

for i in range(n):
    print(a, end=" ")
    c = a + b
    a = b
    b = c


# 6. Find Largest Element

list1 = [10, 45, 20, 89, 32]

largest = list1[0]

for i in list1:
    if i > largest:
        largest = i

print("Largest Element:", largest)


# 7. Find Second Largest

list1 = [10, 45, 20, 89, 32]

largest = list1[0]
second = None

for i in list1:
    if i > largest:
        second = largest
        largest = i
    elif i != largest and (second is None or i > second):
        second = i

print("Second Largest:", second)


# 8. Remove Duplicates

list1 = [10, 20, 10, 30, 20, 40]

list2 = []

for i in list1:
    if i not in list2:
        list2.append(i)

print("After Removing Duplicates:", list2)


# 9. Separate Even and Odd

list1 = [10, 15, 20, 25, 30, 35]

even = []
odd = []

for i in list1:
    if i % 2 == 0:
        even.append(i)
    else:
        odd.append(i)

print("Even Numbers:", even)
print("Odd Numbers:", odd)


# 10. Find Missing Number

list1 = [1, 2, 3, 5, 6]

n = 6

total = n * (n + 1) // 2
sum1 = 0

for i in list1:
    sum1 = sum1 + i

missing = total - sum1

print("Missing Number:", missing)


# 11. Find Largest and Smallest in Tuple

t = (45, 12, 89, 23, 5, 67)

largest = t[0]
smallest = t[0]

for i in t:
    if i > largest:
        largest = i

    if i < smallest:
        smallest = i

print("Largest:", largest)
print("Smallest:", smallest)


# 12. Count Element Occurrences

t = (10, 20, 10, 30, 10, 40)

search = int(input("Enter element to search: "))

count = 0

for i in t:
    if i == search:
        count = count + 1

print("Occurrences:", count)


# 13. Find Common Elements

list1 = [10, 20, 30, 40]
list2 = [30, 40, 50, 60]

set1 = set(list1)
set2 = set(list2)

common = set1.intersection(set2)

print("Common Elements:", common)
